"""Fix gesture_after_you upright #9 and create clean local applaud_open pose from applaud_clap."""
import sys
import numpy as np
import cv2
from PIL import Image, ImageDraw

sys.path.insert(0, "episodes/after-you-001")
import polish_poses as pp


def fix_gesture_9():
    p = pp.ROOT / "assets/characters/joao_pedro/poses/gesture_after_you.png"
    im = Image.open(p).convert("RGBA")
    # Detected mirrored '9' at x=400..455, y=364..411
    fixed = pp.paint_clean_9(im, cx=427, cy=388, h_px=52, angle=24, stretch_x=0.88, wipe_box=(394, 358, 460, 417))
    fixed.save(p)
    fixed.crop((340, 310, 510, 470)).save(pp.SHEETS / "gesture_9_check.png")
    print("Fixed gesture_after_you upright #9!")


def build_applaud_open():
    """Create a genuinely clean applaud_open pose from applaud_clap by rotating the rear (viewer-left) raised palm open."""
    src_p = pp.ROOT / "assets/characters/joao_pedro/poses/applaud_clap.png"
    im = Image.open(src_p).convert("RGBA")
    arr = np.array(im)

    # First let's clean the slight dark blue border rim left around #9 in applaud_clap (cosmetic upgrade)
    # In joao_clap_zoom.png, crop offset was (110, 220), and #9 bbox was (280, 357, 30x35)
    # Rear (viewer-left) palm+wrist in full 640x800 coords sits around x=145..222, y=288..400
    # Let's build a precise polygon mask around the rear raised hand ONLY (leaves chin, front fingers, blue torso untouched!)
    h, w = arr.shape[:2]
    hand_poly = np.array([
        [142, 285], [220, 285], [225, 326], [234, 360],
        [226, 398], [202, 412], [182, 392], [142, 342]
    ], dtype=np.int32)

    hand_mask = np.zeros((h, w), dtype=np.uint8)
    cv2.fillPoly(hand_mask, [hand_poly], 255)
    # Keep only opaque pixels inside polygon that are skin/black outline (exclude any tiny blue sleeve/background)
    rgb = arr[..., :3].astype(np.int16)
    is_blue_jersey = (rgb[..., 2] > 115) & (rgb[..., 2] - rgb[..., 0] > 45)
    hand_mask[(arr[..., 3] < 40) | is_blue_jersey] = 0

    # Extract isolated rear hand RGBA
    hand_arr = np.zeros_like(arr)
    hand_arr[hand_mask > 0] = arr[hand_mask > 0]
    hand_img = Image.fromarray(hand_arr, "RGBA")

    # Erase original rear hand from base canvas (only pixels belonging strictly to hand_mask)
    base_arr = arr.copy()
    base_arr[hand_mask > 0, 3] = 0
    # Smoothly patch tiny dark wrist edge left on front arm if exposed? Inspect first!
    base_img = Image.fromarray(base_arr, "RGBA")

    # Rotate rear hand OUTWARD (counter-clockwise = positive degrees in PIL!) around wrist pivot (212, 395)
    pivot = (212, 395)
    # Shift hand to center at pivot for rotation
    pad = 80
    shifted = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    shifted.alpha_composite(hand_img)
    # Rotate around wrist using affine warp so pivot stays anchored!
    M = cv2.getRotationMatrix2D((float(pivot[0]), float(pivot[1])), 26.0, 1.0)
    # Slight leftward separation so palms are unmistakably wide open for clapping!
    M[0, 2] -= 16.0
    M[1, 2] += 4.0
    rot_arr = cv2.warpAffine(hand_arr, M, (w, h), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    rot_hand = Image.fromarray(rot_arr, "RGBA")

    # Composite: rear opened hand BEHIND front hand/arm (or cleanly over transparent area)
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    out.alpha_composite(rot_hand)
    out.alpha_composite(base_img)

    # Tiny bridge check: ensure wrist connects cleanly into forearm (no floating hand!)
    # Save out and build side-by-side zoomed check!
    out_p = pp.ROOT / "assets/characters/joao_pedro/poses/applaud_open.png"
    out.save(out_p)

    # Side-by-side comparison at 1x zoomed crop
    c1 = im.crop((110, 240, 440, 520))
    c2 = out.crop((110, 240, 440, 520))
    pair = Image.new("RGBA", (690, 320), (204, 224, 228, 255))
    pair.alpha_composite(c2, (10, 30))
    pair.alpha_composite(c1, (350, 30))
    d = ImageDraw.Draw(pair)
    f = pp.get_font(18)
    d.text((16, 6), "applaud_open (local edit)", font=f, fill=(20, 24, 30, 255))
    d.text((356, 6), "applaud_clap (original)", font=f, fill=(20, 24, 30, 255))
    pair.save(pp.SHEETS / "clap_pair_check.png")
    print("Built applaud_open.png and clap_pair_check.png!")


if __name__ == "__main__":
    fix_gesture_9()
    build_applaud_open()
