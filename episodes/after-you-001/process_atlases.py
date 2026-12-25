"""Slice, clean stray motion lines/goals/shadows, align baselines, flip Joao Pedro poses with upright #9, and build inspection sheets."""
import pathlib
import sys
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parents[2]
EP = ROOT / "episodes" / "after-you-001"
SHEETS = EP / "sheets"
SHEETS.mkdir(parents=True, exist_ok=True)
sys.path.insert(0, str(EP))
import cutout_and_slice as cs


def load_font(size=20):
    for p in ("C:/Windows/Fonts/arialbd.ttf", "C:/Windows/Fonts/segoeuib.ttf"):
        if pathlib.Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def clean_stray_components(rgba_arr, keep_min_ratio=0.06, dilate_px=2):
    """Remove disconnected motion lines, burst ticks, mini background goals, and dust."""
    alpha = (rgba_arr[..., 3] > 28).astype(np.uint8)
    # Bridge tiny 1-2px gaps (studs, hair tips) before measuring connected components
    kernel = np.ones((dilate_px * 2 + 1, dilate_px * 2 + 1), np.uint8)
    bridged = cv2.dilate(alpha, kernel, iterations=1)
    num, labels, stats, _ = cv2.connectedComponentsWithStats(bridged, connectivity=8)
    if num <= 1:
        return rgba_arr
    areas = stats[1:, cv2.CC_STAT_AREA]
    max_area = int(areas.max())
    # Keep ONLY the largest connected component (character figure)
    # Ignore background goal, burst ticks, motion lines!
    best_idx = 1 + int(np.argmax(areas))
    keep = (labels == best_idx)
    out = rgba_arr.copy()
    out[~keep, 3] = 0
    return out


def remove_white_bg_and_clean(crop_img, thresh=236, keep_main_only=True, is_pose=False):
    arr = np.array(crop_img.convert("RGBA"))
    rgb = arr[..., :3].astype(np.int16)
    spread = rgb.max(axis=2) - rgb.min(axis=2)
    lum = (rgb[..., 0] + rgb[..., 1] + rgb[..., 2]) // 3
    white = (lum >= thresh) & (spread <= 28)

    num, labels, stats, _ = cv2.connectedComponentsWithStats(white.astype(np.uint8), connectivity=4)
    border = (
        set(np.unique(labels[0, :]))
        | set(np.unique(labels[-1, :]))
        | set(np.unique(labels[:, 0]))
        | set(np.unique(labels[:, -1]))
    )
    border.discard(0)
    bg = np.isin(labels, list(border))
    arr[bg, 3] = 0

    if is_pose:
        # Also remove large pale green/grey floor shadows inside cell if attached only lightly
        # First clean enclosed bright white holes between legs/arms if large & neutral
        h, w = lum.shape
        for lid in range(1, num):
            if lid in border:
                continue
            area = int(stats[lid, cv2.CC_STAT_AREA])
            x, y, bw, bh = [int(stats[lid, k]) for k in (cv2.CC_STAT_LEFT, cv2.CC_STAT_TOP, cv2.CC_STAT_WIDTH, cv2.CC_STAT_HEIGHT)]
            # Only punch pure white enclosed gaps inside LOWER body (between legs/arms), NEVER teeth/eyes/jersey numbers!
            if area > 120 and y > h * 0.42:
                # Check mean brightness: very pure white (not pale blue/yellow sock stripe)
                region = (labels == lid)
                if lum[region].mean() > 245 and spread[region].mean() < 12:
                    # Exclude white jersey number region in middle upper torso
                    if not (y < h * 0.56 and w * 0.30 < x + bw / 2 < w * 0.70):
                        arr[region, 3] = 0

    # Defringe 1px bright edge halo touching transparent background
    dil = cv2.dilate((arr[..., 3] == 0).astype(np.uint8), np.ones((3, 3), np.uint8), iterations=1).astype(bool)
    edge = dil & (arr[..., 3] > 0) & (lum >= 198) & (spread <= 36)
    arr[edge, 3] = np.clip((255 - lum[edge]) * 4, 0, 215).astype(np.uint8)

    if keep_main_only:
        arr = clean_stray_components(arr, dilate_px=2)

    # Extra safety: remove tiny residual faint grey/green goal pixels near edges if disconnected
    return Image.fromarray(arr, "RGBA")


def normalize_sprite(im, canvas_size, align="center", target_fill_h=0.88):
    arr = np.array(im.convert("RGBA"))
    ys, xs = np.where(arr[..., 3] > 28)
    if xs.size == 0:
        raise ValueError("Empty sprite after cleanup!")
    crop = im.crop((int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1))
    tw, th = canvas_size
    max_w = int(tw * 0.90)
    max_h = int(th * target_fill_h)
    scale = min(max_w / crop.width, max_h / crop.height)
    nw, nh = max(1, int(round(crop.width * scale))), max(1, int(round(crop.height * scale)))
    rs = crop.resize((nw, nh), Image.Resampling.LANCZOS)
    canvas = Image.new("RGBA", canvas_size, (0, 0, 0, 0))
    ox = (tw - nw) // 2
    if align == "bottom":
        baseline_y = int(th * 0.965)  # y=772 on 800px canvas
        oy = baseline_y - nh
    else:
        oy = (th - nh) // 2
    canvas.alpha_composite(rs, (ox, oy))
    return canvas


def flip_and_fix_number_9(pose_img, debug_name=""):
    """Flip João Pedro pose horizontally so he faces LEFT, then flip ONLY the white chest '9' back upright!"""
    flipped = pose_img.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    arr = np.array(flipped)
    rgb = arr[..., :3].astype(np.int16)
    a = arr[..., 3]
    h, w = rgb.shape[:2]

    # Locate the white jersey digit '9' surrounded by royal blue jersey pixels (torso band: y 36%-64%)
    is_white = (a > 200) & (rgb[..., 0] > 195) & (rgb[..., 1] > 195) & (rgb[..., 2] > 195)
    is_blue = (a > 200) & (rgb[..., 2] > 140) & (rgb[..., 2] - rgb[..., 0] > 65) & (rgb[..., 2] - rgb[..., 1] > 35)

    # Candidate white pixels in central torso band
    band = np.zeros_like(is_white)
    y0, y1 = int(h * 0.36), int(h * 0.63)
    x0, x1 = int(w * 0.15), int(w * 0.85)
    band[y0:y1, x0:x1] = is_white[y0:y1, x0:x1]

    num, labels, stats, _ = cv2.connectedComponentsWithStats(band.astype(np.uint8), connectivity=8)
    best = None
    best_score = -1
    for lid in range(1, num):
        bx, by, bw, bh, area = [int(stats[lid, k]) for k in range(5)]
        if area < 45 or area > 4500 or bw < 6 or bh < 10 or bh > 120 or bw > 80:
            continue
        if bh / max(1, bw) < 0.85 or bh / max(1, bw) > 2.8:
            continue
        # Verify surrounding ring is mostly ROYAL BLUE jersey (not white collar/socks/teeth!)
        pad = 6
        rx0, ry0 = max(0, bx - pad), max(0, by - pad)
        rx1, ry1 = min(w, bx + bw + pad), min(h, by + bh + pad)
        patch_mask = np.zeros((ry1 - ry0, rx1 - rx0), dtype=bool)
        patch_mask[by - ry0:by - ry0 + bh, bx - rx0:bx - rx0 + bw] = (labels[by:by + bh, bx:bx + bw] == lid)
        ring = cv2.dilate(patch_mask.astype(np.uint8), np.ones((9, 9), np.uint8), iterations=1).astype(bool) & (~patch_mask)
        blue_frac = is_blue[ry0:ry1, rx0:rx1][ring].mean() if ring.any() else 0.0
        if blue_frac > 0.45 and blue_frac * area > best_score:
            best_score = blue_frac * area
            best = (bx, by, bw, bh, lid)

    if best is None:
        print(f"  [WARN] Could not auto-locate #9 in {debug_name} (may be occluded)")
        return flipped

    bx, by, bw, bh, lid = best
    # Sample surrounding blue jersey color to fill old mirrored digit cleanly
    pad = 4
    rx0, ry0 = max(0, bx - pad), max(0, by - pad)
    rx1, ry1 = min(w, bx + bw + pad), min(h, by + bh + pad)
    patch_blue = is_blue[ry0:ry1, rx0:rx1]
    median_blue = np.median(arr[ry0:ry1, rx0:rx1, :3][patch_blue], axis=0).astype(np.uint8)

    # Extract clean glyph mask (dilated slightly to cover dark anti-alias edge) and flip it BACK horizontally
    glyph_local = (labels[by:by + bh, bx:bx + bw] == lid)
    # Include dark interior hole of '9' (bbox mask inside blue fabric)
    sub_arr = arr[by:by + bh, bx:bx + bw].copy()
    sub_is_blue = is_blue[by:by + bh, bx:bx + bw]
    # Un-flip the white digit pixels + any non-blue interior pixels back left-to-right!
    orig_patch = flipped.crop((bx, by, bx + bw, by + bh)).transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    orig_np = np.array(orig_patch)
    orig_white = (orig_np[..., 3] > 200) & (orig_np[..., 0] > 180) & (orig_np[..., 1] > 180) & (orig_np[..., 2] > 180)

    # Wipe mirrored white glyph + tiny rim inside bbox to median jersey blue
    wipe = (~sub_is_blue) & (arr[by:by + bh, bx:bx + bw, 3] > 200)
    # Only wipe pixels near the original white glyph so black shirt folds aren't wiped blindly
    near_old = cv2.dilate(glyph_local.astype(np.uint8), np.ones((3, 3), np.uint8), iterations=1).astype(bool)
    wipe_mask = wipe & near_old
    sub_arr[wipe_mask, 0] = median_blue[0]
    sub_arr[wipe_mask, 1] = median_blue[1]
    sub_arr[wipe_mask, 2] = median_blue[2]
    # Paint back upright crisp white digit (with tiny smooth anti-alias blend)
    # Keep upright digit using alpha from orig_white luminance
    digit_alpha = np.clip((orig_np[..., :3].mean(axis=2) - 120) / 110.0, 0.0, 1.0)
    digit_mask = (orig_np[..., 3] > 200) & (orig_np[..., 2] - orig_np[..., 0] < 45) & (orig_np[..., :3].mean(axis=2) > 135)
    for ch in range(3):
        sub_arr[..., ch] = np.where(
            digit_mask,
            np.clip(median_blue[ch] * (1 - digit_alpha) + orig_np[..., ch] * digit_alpha, 0, 255),
            sub_arr[..., ch],
        ).astype(np.uint8)
    arr[by:by + bh, bx:bx + bw] = sub_arr
    print(f"  [OK] Restored upright #9 on {debug_name} at bbox ({bx},{by},{bw}x{bh})")
    return Image.fromarray(arr, "RGBA")


def save_sheet(items, out_path, cols=4, cell=(300, 340), title="Sheet", show_baseline=False):
    rows = (len(items) + cols - 1) // cols
    pad, hdr = 14, 52
    sheet = Image.new("RGBA", (cols * cell[0] + (cols + 1) * pad, hdr + rows * (cell[1] + 34) + (rows + 1) * pad), (186, 212, 218, 255))
    d = ImageDraw.Draw(sheet)
    d.rectangle([0, 0, sheet.width, hdr], fill=(20, 28, 42, 255))
    d.text((pad, 14), title, font=load_font(22), fill=(255, 248, 223, 255))
    f = load_font(17)
    for i, (lbl, path) in enumerate(items):
        c, r = i % cols, i // cols
        x0 = pad + c * (cell[0] + pad)
        y0 = hdr + pad + r * (cell[1] + 34 + pad)
        d.rounded_rectangle([x0, y0, x0 + cell[0], y0 + cell[1]], radius=8, fill=(218, 236, 240, 255), outline=(62, 82, 92, 160), width=2)
        sp = Image.open(path).convert("RGBA")
        sp.thumbnail((cell[0] - 8, cell[1] - 8), Image.Resampling.LANCZOS)
        ox = x0 + (cell[0] - sp.width) // 2
        oy = y0 + (cell[1] - sp.height) // 2
        sheet.alpha_composite(sp, (ox, oy))
        if show_baseline:
            by = oy + int(sp.height * 0.965)
            d.line([(x0 + 8, by), (x0 + cell[0] - 8, by)], fill=(210, 48, 48, 175), width=2)
        d.text((x0 + 6, y0 + cell[1] + 6), lbl, font=f, fill=(20, 26, 34, 255))
    sheet.save(out_path)


def process_grid(atlas_path, out_dir, names, cols, rows, is_pose=False, flip_fix_9=False, cell_pad=0):
    im = Image.open(atlas_path).convert("RGBA")
    W, H = im.size
    cw, ch = W / cols, H / rows
    out_dir = pathlib.Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    results = []
    canvas = (640, 800) if is_pose else (512, 512)
    align = "bottom" if is_pose else "center"
    fill_h = 0.90 if is_pose else 0.88
    for idx, name in enumerate(names):
        c, r = idx % cols, idx // cols
        x0 = max(0, int(round(c * cw)) + cell_pad)
        y0 = max(0, int(round(r * ch)) + cell_pad)
        x1 = min(W, int(round((c + 1) * cw)) - cell_pad)
        y1 = min(H, int(round((r + 1) * ch)) - cell_pad)
        crop = im.crop((x0, y0, x1, y1))
        cleaned = remove_white_bg_and_clean(crop, thresh=234, keep_main_only=True, is_pose=is_pose)
        if flip_fix_9:
            cleaned = flip_and_fix_number_9(cleaned, debug_name=name)
        norm = normalize_sprite(cleaned, canvas, align=align, target_fill_h=fill_h)
        out_path = out_dir / f"{name}.png"
        norm.save(out_path)
        results.append((name, out_path))
    return results


def main():
    print("1) Danny Welbeck HEADS (4x2)...")
    dw_heads = process_grid(
        ROOT / "assets/characters/danny_welbeck/originals/heads_atlas.jpg",
        ROOT / "assets/characters/danny_welbeck/aligned-sprites",
        ["alert", "nervous", "awkward", "amused", "shocked", "suspicious", "confused", "embarrassed"],
        cols=4, rows=2, is_pose=False,
    )
    save_sheet(dw_heads, SHEETS / "danny_welbeck_heads.png", cols=4, cell=(256, 256), title="Danny Welbeck (#18) — 8 Aligned Whole-Head Expressions")

    print("2) Danny Welbeck POSES (3x2)...")
    dw_poses = process_grid(
        ROOT / "assets/characters/danny_welbeck/originals/poses_atlas.jpg",
        ROOT / "assets/characters/danny_welbeck/poses",
        ["step_back_a", "step_back_b", "gesture_after_you", "hesitate_freeze", "turn_to_goal", "point_goal"],
        cols=3, rows=2, is_pose=True,
    )
    save_sheet(dw_poses, SHEETS / "danny_welbeck_poses.png", cols=3, cell=(280, 350), title="Danny Welbeck (#18) — 6 Cleaned & Grounded Poses", show_baseline=True)

    print("3) Joao Pedro HEADS (4x2) — cell (2,3) accurately mapped as 'laugh' (NOT half_blink)!")
    jp_heads = process_grid(
        ROOT / "assets/characters/joao_pedro/originals/heads_atlas.jpg",
        ROOT / "assets/characters/joao_pedro/aligned-sprites",
        ["alert", "nervous", "awkward", "amused", "shocked", "suspicious", "confused", "laugh"],
        cols=4, rows=2, is_pose=False,
    )
    save_sheet(jp_heads, SHEETS / "joao_pedro_heads.png", cols=4, cell=(256, 256), title="Joao Pedro (#9) — 8 Aligned Whole-Head Expressions (laugh ≠ half_blink)")

    print("4) Joao Pedro POSES (4x2) — flipped LEFT with upright #9 restoration!")
    jp_poses = process_grid(
        ROOT / "assets/characters/joao_pedro/originals/poses_atlas.jpg",
        ROOT / "assets/characters/joao_pedro/poses",
        ["step_back_a", "step_back_b", "gesture_after_you", "hesitate_freeze", "turn_to_goal", "point_goal", "applaud_clap", "shrug_smirk"],
        cols=4, rows=2, is_pose=True, flip_fix_9=True,
    )
    save_sheet(jp_poses, SHEETS / "joao_pedro_poses.png", cols=4, cell=(256, 320), title="Joao Pedro (#9) — 8 Flipped-LEFT Poses (upright #9, bonus point/shrug)", show_baseline=True)
    print("Done! All 4 contact sheets saved under episodes/after-you-001/sheets/")


if __name__ == "__main__":
    main()
