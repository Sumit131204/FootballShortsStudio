"""Offline regression checks. No live selections, media creation or renders."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import story_assets as api
from production import bind  # Load the studio configuration before patching the fixture root.
from test_creative import fixture


class CollectorTests(unittest.TestCase):
    def test_package(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(api,"ROOT",Path(tmp)), patch.object(api.lib,"ROOT",Path(tmp)):
            root = Path(tmp)
            e = root/"episodes/example"
            base = root/"stories"
            save = api.save
            options = [{"title":str(i)} for i in range(5)]
            batch = dict(status="pending",stories=options)
            save(base/"batches/test.json",batch)
            history = [dict(title=str(i),status="proposed") for i in range(5)]
            save(base/"history.json",dict(batches={"test":history}))
            spec = dict(batch="test",choice=2,sources=["fiction"],assets=[],reviews={},
                        audio=[dict(id="silence",scene="A",start=0,end=1)])
            def run():
                save(e/"collection.json",spec)
                return api.compile_assets("example")
            with self.assertRaises(FileNotFoundError):
                run()
            self.assertFalse((e/"generation_queue.json").exists())
            batch.update(choice=2,status="selected")
            save(base/"batches/test.json",batch)
            save(base/"selected/test.json",dict(batch="test",choice=2,concept=options[1]))
            for i,h in enumerate(history):
                h["status"] = "selected" if i==1 else "rejected"
            save(base/"history.json",dict(batches={"test":history}))
            with self.assertRaises(ValueError):
                api.selection("test",3)
            selected = api.selection("test",2)
            draft = fixture(selected)
            script = "\n".join(r["action"] for r in draft["scenes"])
            (e/"story.md").write_text(script)
            shots = [dict(scene_id=i,start_sec=a,end_sec=b,interaction="",props=[],camera="wide",characters=[])
                     for i,a,b in api.creative.timeline(draft["scenes"])]
            for shot in shots:
                shot.update(duration_frames=round((shot["end_sec"]-shot["start_sec"])*30),
                            direction=dict.fromkeys(api.creative.SHOT.split(),"fixture"))
            spec["audio"] = [dict(id="silence",scene=i,start=a,end=b)
                             for i,a,b in api.creative.timeline(shots)]
            save(e/"storyboard.json",dict(title="1",scenes=shots))
            save(e/"asset_plan.json",dict(fps=30,scenes=shots))
            with self.assertRaises(FileNotFoundError):
                run()
            save(e/"creative.json",draft)
            with self.assertRaises(FileNotFoundError):
                run()
            api.creative.review(e,selected,True)
            (e/"story.md").write_text("Changed")
            with self.assertRaisesRegex(ValueError,"Stale"):
                run()
            (e/"story.md").write_text(script)
            save(e/"storyboard.json",dict(title="1",scenes=[dict(shots[0],end_sec=2),*shots[1:]]))
            with self.assertRaisesRegex(ValueError,"clock mismatch"):
                run()
            save(e/"storyboard.json",dict(title="1",scenes=shots))
            job = dict(id="sky",category="background",scenes=["A","B","C"],component="sky",path="fixture.py")
            spec["assets"].append(job)
            self.assertFalse(run()["ready"])
            q = e/"generation_queue.json"
            rows = api.read(q)
            rows[0].update(retries=1,notes="resume",status="waiting")
            save(q,rows)
            run()
            self.assertEqual(api.read(q),rows)
            job["dependencies"]=["sky"]
            with self.assertRaises(ValueError):
                run()
            job.pop("dependencies")
            source = root/"fixture.py"
            source.write_text("def sky(): pass")
            spec["coverage_review"]=run()["context"]
            self.assertFalse(run()["ready"])
            spec["reviews"]["sky"]=dict(sha256=api.digest(source),approved=True,reviewer="fixture",
                evidence="episodes/example/story.md",author="test",license="fixture",source="test",
                attribution="test",rights_checked=True)
            self.assertTrue(run()["ready"])
            # Resolve the same selected fixture through the live Phase B gate, without rendering.
            from direction import solve
            plan=dict(fps=30,frames=900,performance=[],contacts=[],effects=[],captions=[],
                      beats={"C":dict(pause=[780,810],reaction=810,mute=True)},
                      tracks=[dict(id=i,scene=i,keys=[[0,0,0,1,0]],frame_events=[[0,"sky"]])
                              for i in "ABC"],
                      camera=[dict(start=a,end=b,shot="wide",cut="hard",why="read pose",
                                   keys=[[a,270,480,1,0]],continuity={"axis":"front"})
                              for a,b in [(0,810),(810,900)]])
            assets,_,_=bind(e,plan)
            self.assertEqual(assets["sky"],"fixture.py")
            self.assertIn([780,810],plan["silence"])
            self.assertEqual(solve(plan)[1]["cuts"][0]["frame"],810)
            source.write_text("def sky(): return None")
            self.assertFalse(run()["ready"])
            with self.assertRaisesRegex(ValueError,"collector queue"):
                bind(e,plan)

    def test_christmas_inventory(self):
        folder = api.ROOT/"episodes/bruno-christmas-nightmare-001"
        result = api.read(folder/"asset_readiness.json")
        self.assertTrue(result["dry_run"])
        self.assertFalse(result["ready"])
        records = api.read(folder/"asset_manifest.json")
        self.assertEqual(len(records["scenes"]),6)
        for category,count in (("expression",9),("pose",3)):
            self.assertEqual(sum(r["category"]==category and r["character"]=="Bruno Fernandes"
                                 and r["reuse_candidate"] for r in records["assets"]),count)
        queue = {j["id"]:j for j in api.read(folder/"generation_queue.json")}
        self.assertEqual(queue["ronaldo_source"]["route"],"USER_INPUT_REQUIRED")
        for uid in ("bruno_fernandes_look_up_right","bruno_fernandes_screen_right","bruno_fernandes_look_right",
                    "bruno_fernandes_hold_card","bruno_fernandes_receive","bruno_fernandes_raise_lid",
                    "santa_claus_offer_box","santa_claus_sheepish","gift_handoff",
                    "ladder_hand_grip","ladder_foot_contact"):
            self.assertIn(uid,queue)
            self.assertTrue(queue[uid]["prompt"] and queue[uid]["expected_path"])


class PhaseInputTests(unittest.TestCase):
    def test_reject_broken_inputs(self):
        import json
        import shutil
        src=api.ROOT/"episodes/ronaldo-pele-never-ending-race"
        with tempfile.TemporaryDirectory() as tmp:
            folder=Path(tmp)/src.name
            folder.mkdir()
            for name in api.PHASE_INPUTS:
                shutil.copyfile(src/name,folder/name)
            verify=lambda:api.verify_handoff(folder)
            self.assertEqual(verify()["frames"],1200)
            for name in api.PHASE_INPUTS:
                with self.subTest(missing=name):
                    path=folder/name
                    raw=path.read_bytes()
                    path.unlink()
                    with self.assertRaises(FileNotFoundError):
                        verify()
                    path.write_text("  ")
                    with self.assertRaises(ValueError):
                        verify()
                    if name.endswith(".json"):
                        path.write_text("{")
                        with self.assertRaises(ValueError):
                            verify()
                    path.write_bytes(raw)
            for name,mutate in [
                ("storyboard",lambda d:d["scenes"][1].update(start_sec=1.1)),
                ("asset_plan",lambda d:d["scenes"][1].update(props=["invalid"])),
                ("emotional_acting_plan",lambda d:d["scenes"][0].update(acting_beats=[])),
                ("audio_cue_sheet",lambda d:d["cues"][0].update(path="missing.wav")),
                ("audio_cue_sheet",lambda d:d["cues"][0].update(missing=True)),
                ("handoff",lambda d:d.update(owner=""))]:
                with self.subTest(broken=name):
                    path=folder/(name+".json")
                    raw=path.read_bytes()
                    obj=json.loads(raw)
                    mutate(obj)
                    api.save(path,obj)
                    with self.assertRaises(ValueError):
                        verify()
                    path.write_bytes(raw)
            path=folder/"audio_cue_sheet.json"
            obj=api.read(path)
            cue=obj["cues"][0]
            cue.update(missing=True)
            cue.pop("path")
            api.save(path,obj)
            (folder/"MISSING_AUDIO.md").write_text("[missing:"+cue["id"]+"] waiting for clearance")
            self.assertEqual(verify()["shots"],19)




if __name__=="__main__":
    unittest.main()
