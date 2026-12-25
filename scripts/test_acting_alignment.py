"""Geometry and alpha tests with temporary, non-character pixel markers."""
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase, main
from unittest.mock import patch
from PIL import Image
import character_library as lib


class ActingAlignment(TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        root = Path(tmp.name)
        self.root = root
        replace_root = patch.object(lib, "ROOT", root)
        replace_root.start()
        self.addCleanup(replace_root.stop)
        self.tile = Image.new("RGBA", (12, 10))
        for x, y, alpha in [(2, 2, 255), (9, 4, 230), (3, 7, 255), (4, 7, 65), (6, 8, 125)]:
            self.tile.putpixel((x, y), (31, 27, 23, alpha))
        self.tile.save(root/"input.png")
        self.cell = dict(id="check", crop=[0, 0, 12, 10], anchor=[5, 6], span=6)
        self.spec = dict(source="input.png", output="out", canvas=[36, 30],
                         anchor=[15, 16], target_span=6, contact_sheet="preview.png",
                         cells=[self.cell])

    def test_preserve_offsets_and_alpha(self):
        for scale in (1, 2):
            with self.subTest(scale=scale):
                self.spec.update(target_span=6*scale, output=str(scale))
                lib.align(self.spec)
                expected = Image.new("RGBA", (36, 30))
                src = self.tile if scale == 1 else self.tile.resize((24, 20), Image.Resampling.LANCZOS)
                expected.alpha_composite(src, (15-5*scale, 16-6*scale))
                with Image.open(self.root/str(scale)/"check.png") as result:
                    self.assertEqual(expected.tobytes(), result.tobytes())

    def test_disallow_feature_correction(self):
        for level in (self.spec, self.cell):
            for option in ("mirror", "flip", "symmetrize", "normalize_face",
                           "level_eyes", "smooth_contours", "warp", "cleanup"):
                with self.subTest(option=option), patch.dict(level, {option: True}):
                    with self.assertRaisesRegex(ValueError, "asymmetry"):
                        lib.align(self.spec)
        self.assertFalse((self.root/"out").exists())


if __name__ == "__main__":
    main()
