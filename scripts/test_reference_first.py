"""Offline selection checks. No art generation, registration writes or episode work."""
import unittest
from unittest.mock import patch
import character_library as lib


class ReferenceFirstTests(unittest.TestCase):
    def test_selection(self):
        for entry in lib.read(lib.INDEX)["characters"]:
            if entry.get("status") == "legacy":
                self.assertFalse(lib.eligible(entry))
        self.assertFalse(lib.eligible({"status": "approved"}))
        self.assertFalse(lib.eligible({"status": "candidate", "design_standard": "reference-first"}))
        self.assertTrue(lib.eligible({"status": "approved", "design_standard": "reference-first"}))

    def test_archive(self):
        data = lib.read(lib.INDEX)
        self.assertNotIn("style_reference", data)
        for player in ("cristiano_ronaldo", "kylian_mbappe"):
            self.assertIn("assets/characters/incoming/v2-validation/"+player+".png", data["legacy_art_sha256"])
        for ident in ("bruno_fernandes", "danny_welbeck"):
            self.assertEqual(lib.lookup(ident), [])

    def test_research_and_reuse(self):
        actor = dict(name="Cristiano Ronaldo", period="2018", action_sequence=[[0,"stand"]],
                     expression_sequence=[[0,"look"]], reusable_assets=[], generation_prompts=[])
        plan = dict(scenes=[dict(start_sec=0, end_sec=1, characters=[actor], scene_id="test")], fps=30)
        with patch.object(lib,"lookup",return_value=[]):
            self.assertIn("2018", lib.requirements(plan)["cast"][actor["name"]]["research"][0])
            actor["reusable_assets"] = ["assets/characters/incoming/v2-validation/cristiano_ronaldo.png"]
            with self.assertRaisesRegex(ValueError, "Unapproved"):
                lib.requirements(plan)

    def test_registration_gate(self):
        for frames in ([], ["B2"], ["A17","B999"]):
            with self.assertRaisesRegex(ValueError, "recording"):
                lib.register(dict(status="approved", design_standard="reference-first", recording_frames=frames))
        spec = lib.read(lib.ROOT/"templates/characters/identity.json")
        spec.update(character_id="test_archive_copy",status="approved",recording_frames=["V3-A90","V3-B300"],
                    master="references/reset/ronaldo.png")
        for k,v in spec.items():
            if v == "":
                spec[k] = "test"
        fingerprint = next(iter(lib.read(lib.INDEX)["legacy_art_sha256"].values()))
        with patch.object(lib,"describe",return_value=dict(mode="RGBA",sha256=fingerprint)), patch.object(lib,"save",side_effect=AssertionError):
            with self.assertRaisesRegex(ValueError, "Legacy artwork"):
                lib.register(spec)


if __name__ == "__main__":
    unittest.main()
