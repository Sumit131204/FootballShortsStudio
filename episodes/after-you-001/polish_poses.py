"""Precision pose cleanup: remove mini goal + burst ticks, crisp upright #9 on flipped Joao Pedro poses, and test applaud_open."""
import pathlib
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parents[2]
EP = ROOT / "episodes" / "after-you-001"
SHEETS = EP / "sheets"


def get_font(size):
    for p in ("C:/Windows/Fonts/arialbd.ttf", "C:/Windows/Fonts/impact.ttf", "C:/Windows/Fonts/segoeuib.ttf"):
        if pathlib.Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def keep_strict_largest(rgba_arr, extra_keep_area=320):
    """Strict 8-connected largest component ONLY (removes burst ticks, motion lines, and detached goals)."""
    a = (rgba_arr[..., 3] > 32).astype(np.uint8)
    num, labels, stats, _ = cv2.connectedComponentsWithStats(a, connectivity=8)
    if num <= 1:
        return rgba_arr
    areas = stats[1:, cv2.CC_STAT_AREA]
    best = 1 + int(np.argmax(areas))
    out = rgba_arr.copy()
    out[labels != best, 3] = 0
    return out


def cutout_strict(crop_img, thresh=232, is_pose=True):
    arr = np.array(crop_img.convert("RGBA"))
    rgb = arr[..., :3].astype(np.int16)
    spread = rgb.max(axis=2) - rgb.min(axis=2)
    lum = (rgb[..., 0] + rgb[..., 1] + rgb[..., 2]) // 3
    # Include very pale low-sat grey/green goal tint inside white flood? No, flood white first, then strip tiny low-sat regions
    white = (lum >= thresh) & (spread <= 30)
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
        h, w = lum.shape
        for lid in range(1, num):
            if lid in border:
                continue
            area = int(stats[lid, cv2.CC_STAT_AREA])
            x, y, bw, bh = [int(stats[lid, k]) for k in range(4)]
            if area > 110 and y > h * 0.42:
                region = (labels == lid)
                if lum[region].mean() > 243 and spread[region].mean() < 12:
                    if not (y < h * 0.56 and w * 0.30 < x + bw / 2 < w * 0.70):
                        arr[region, 3] = 0

    # Strict edge defringe
    dil = cv2.dilate((arr[..., 3] == 0).astype(np.uint8), np.ones((3, 3), np.uint8), iterations=1).astype(bool)
    edge = dil & (arr[..., 3] > 0) & (lum >= 198) & (spread <= 36)
    arr[edge, 3] = np.clip((255 - lum[edge]) * 4, 0, 215).astype(np.uint8)

    arr = keep_strict_largest(arr)
    return Image.fromarray(arr, "RGBA")


def normalize_pose(im, canvas_size=(640, 800), fill_h=0.90):
    arr = np.array(im.convert("RGBA"))
    ys, xs = np.where(arr[..., 3] > 28)
    crop = im.crop((int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1))
    tw, th = canvas_size
    scale = min(int(tw * 0.90) / crop.width, int(th * fill_h) / crop.height)
    nw, nh = max(1, int(round(crop.width * scale))), max(1, int(round(crop.height * scale)))
    rs = crop.resize((nw, nh), Image.Resampling.LANCZOS)
    canvas = Image.new("RGBA", canvas_size, (0, 0, 0, 0))
    canvas.alpha_composite(rs, ((tw - nw) // 2, int(th * 0.965) - nh))
    return canvas


def paint_clean_9(img, cx, cy, h_px, angle=0, stretch_x=0.82, wipe_box=None):
    """Wipe old mirrored white '9' cleanly with local royal blue jersey median and stamp crisp upright bold white '9'."""
    arr = np.array(img.convert("RGBA"))
    rgb = arr[..., :3].astype(np.int16)
    a = arr[..., 3]
    h, w = arr.shape[:2]

    if wipe_box is None:
        hw, hh = int(h_px * 0.65), int(h_px * 0.68)
        x0, y0, x1, y1 = max(0, cx - hw), max(0, cy - hh), min(w, cx + hw), min(h, cy + hh)
    else:
        x0, y0, x1, y1 = wipe_box

    roi = arr[y0:y1, x0:x1]
    rr = roi[..., :3].astype(np.int16)
    ra = roi[..., 3]
    is_blue = (ra > 200) & (rr[..., 2] > 125) & (rr[..., 2] - rr[..., 0] > 60) & (rr[..., 2] - rr[..., 1] > 30)
    if is_blue.any():
        med_blue = np.median(roi[..., :3][is_blue], axis=0).astype(np.uint8)
    else:
        med_blue = np.array([10, 88, 210], dtype=np.uint8)

    # Wipe ONLY bright neutral white/grey digit pixels inside box (leaves hands/arms/black outlines intact!)
    lum = rr.mean(axis=2)
    spread = rr.max(axis=2) - rr.min(axis=2)
    wipe = (ra > 180) & (lum > 140) & (spread < 70)
    # Also wipe tiny blue-tinted anti-alias rim directly touching white digit
    wipe = cv2.dilate(wipe.astype(np.uint8), np.ones((3, 3), np.uint8), iterations=1).astype(bool) & (ra > 180) & (rr[..., 2] - rr[..., 0] < 165) & (lum > 90)
    roi[wipe, 0] = med_blue[0]
    roi[wipe, 1] = med_blue[1]
    roi[wipe, 2] = med_blue[2]
    arr[y0:y1, x0:x1] = roi

    base = Image.fromarray(arr, "RGBA")
    if h_px <= 0:
        return base

    # Draw crisp bold athletic white '9' matching the exact style of Danny's '18'
    g_size = max(16, int(h_px * 1.4))
    glyph = Image.new("RGBA", (g_size * 2, g_size * 2), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glyph)
    f = get_font(g_size)
    bbox = gd.textbbox((0, 0), "9", font=f)
    gw, gh = bbox[2] - bbox[0], bbox[3] - bbox[1]
    gd.text((g_size - bbox[0] - gw / 2, g_size - bbox[1] - gh / 2), "9", font=f, fill=(248, 250, 254, 255), stroke_width=max(1, g_size // 26), stroke_fill=(12, 42, 108, 210))
    # Resize horizontally to match slightly condensed athletic jersey numeral
    ngw = max(1, int(round(glyph.width * stretch_x)))
    glyph = glyph.resize((ngw, glyph.height), Image.Resampling.LANCZOS)
    if angle:
        glyph = glyph.rotate(angle, resample=Image.Resampling.BICUBIC, expand=True)
    # Trim glyph
    garr = np.array(glyph)
    ys, xs = np.where(garr[..., 3] > 20)
    if xs.size:
        glyph = glyph.crop((int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1))
        base.alpha_composite(glyph, (cx - glyph.width // 2, cy - glyph.height // 2))
    return base


def detect_white_9_center(img):
    """Find bbox center & height of existing white digit '9' surrounded by royal blue jersey."""
    arr = np.array(img.convert("RGBA"))
    rgb = arr[..., :3].astype(np.int16)
    a = arr[..., 3]
    h, w = arr.shape[:2]
    is_white = (a > 200) & (rgb[..., 0] > 180) & (rgb[..., 1] > 180) & (rgb[..., 2] > 180)
    is_blue = (a > 200) & (rgb[..., 2] > 125) & (rgb[..., 2] - rgb[..., 0] > 60)
    band = np.zeros_like(is_white)
    band[int(h * 0.34):int(h * 0.65), int(w * 0.16):int(w * 0.84)] = is_white[int(h * 0.34):int(h * 0.65), int(w * 0.16):int(w * 0.84)]
    num, labels, stats, _ = cv2.connectedComponentsWithStats(band.astype(np.uint8), connectivity=8)
    best = None
    best_score = -1
    for lid in range(1, num):
        bx, by, bw, bh, area = [int(stats[lid, k]) for k in range(5)]
        if area < 40 or area > 8000 or bw < 8 or bh < 14 or bh > 140:
            continue
        pad = 8
        rx0, ry0, rx1, ry1 = max(0, bx - pad), max(0, by - pad), min(w, bx + bw + pad), min(h, by + bh + pad)
        pm = np.zeros((ry1 - ry0, rx1 - rx0), dtype=bool)
        pm[by - ry0:by - ry0 + bh, bx - rx0:bx - rx0 + bw] = (labels[by:by + bh, bx:bx + bw] == lid)
        ring = cv2.dilate(pm.astype(np.uint8), np.ones((11, 11), np.uint8), iterations=1).astype(bool) & (~pm)
        bf = is_blue[ry0:ry1, rx0:rx1][ring].mean() if ring.any() else 0.0
        if bf > 0.35 and bf * area > best_score:
            best_score = bf * area
            best = (bx, by, bw, bh)
    return best


def save_sheet(items, out_path, cols=4, cell=(280, 350), title="Sheet", show_baseline=True):
    rows = (len(items) + cols - 1) // cols
    pad, hdr = 14, 52
    sheet = Image.new("RGBA", (cols * cell[0] + (cols + 1) * pad, hdr + rows * (cell[1] + 34) + (rows + 1) * pad), (186, 212, 218, 255))
    d = ImageDraw.Draw(sheet)
    d.rectangle([0, 0, sheet.width, hdr], fill=(20, 28, 42, 255))
    d.text((pad, 14), title, font=get_font(22), fill=(255, 248, 223, 255))
    f = get_font(17)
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


def main():
    # 1. Re-clean Danny Welbeck point_goal strictly (removes stray burst tick near finger!)
    dw_im = Image.open(ROOT / "assets/characters/danny_welbeck/originals/poses_atlas.jpg").convert("RGBA")
    W, H = dw_im.size
    cw, ch = W / 3, H / 2
    dw_names = ["step_back_a", "step_back_b", "gesture_after_you", "hesitate_freeze", "turn_to_goal", "point_goal"]
    dw_items = []
    for idx, name in enumerate(dw_names):
        c, r = idx % 3, idx // 3
        crop = dw_im.crop((int(c * cw), int(r * ch), int((c + 1) * cw), int((r + 1) * ch)))
        cleaned = cutout_strict(crop, thresh=232, is_pose=True)
        norm = normalize_pose(cleaned)
        out = ROOT / "assets/characters/danny_welbeck/poses" / f"{name}.png"
        norm.save(out)
        dw_items.append((name, out))
    save_sheet(dw_items, SHEETS / "danny_welbeck_poses.png", cols=3, cell=(280, 350), title="Danny Welbeck (#18) — 6 Clean Grounded Poses")

    # 2. Re-clean Joao Pedro poses strictly (remove mini goal in turn_to_goal + ALL ticks), flip LEFT, paint crisp upright #9!
    jp_im = Image.open(ROOT / "assets/characters/joao_pedro/originals/poses_atlas.jpg").convert("RGBA")
    W, H = jp_im.size
    cw, ch = W / 4, H / 2
    jp_names = ["step_back_a", "step_back_b", "gesture_after_you", "hesitate_freeze", "turn_to_goal", "point_goal", "applaud_clap", "shrug_smirk"]
    # Explicit angle tilts for dynamic torso lean matching pose direction
    angles = {
        "step_back_a": -16,
        "step_back_b": -14,
        "gesture_after_you": 10,
        "hesitate_freeze": 0,
        "turn_to_goal": 0,
        "point_goal": -5,
        "applaud_clap": 6,
        "shrug_smirk": 0,
    }
    jp_items = []
    for idx, name in enumerate(jp_names):
        c, r = idx % 4, idx // 4
        crop = jp_im.crop((int(c * cw), int(r * ch), int((c + 1) * cw), int((r + 1) * ch)))
        if name == "turn_to_goal":
            # Mask out the mini background goal cleanly on the RIGHT side of raw cell BEFORE flipping!
            ca = np.array(crop)
            # Goal sits far right (x > 58% of raw cell width, below y > 35%)
            # Wait: check João's right side — in raw cell he stands left-half, goal sits right-half!
            ca[:, int(ca.shape[1] * 0.60):, 3] = 0
            crop = Image.fromarray(ca, "RGBA")
        cleaned = cutout_strict(crop, thresh=230, is_pose=True)
        flipped = cleaned.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
        norm = normalize_pose(flipped)
        box = detect_white_9_center(norm)
        if box:
            bx, by, bw, bh = box
            cx, cy = bx + bw // 2, by + bh // 2
            print(f"  {name}: detected #9 at ({bx},{by},{bw}x{bh}) -> painting crisp upright #9")
            # For applaud_clap, don't erase hands if slightly overlapping — wipe tightly inside digit box!
            wipe_b = (max(0, bx - 4), max(0, by - 4), bx + bw + 4, by + bh + 4)
            norm = paint_clean_9(norm, cx, cy, int(bh * 1.04), angle=angles[name], stretch_x=0.80, wipe_box=wipe_b)
        else:
            print(f"  {name}: #9 not auto-detected!")
        out = ROOT / "assets/characters/joao_pedro/poses" / f"{name}.png"
        norm.save(out)
        jp_items.append((name, out))
    save_sheet(jp_items, SHEETS / "joao_pedro_poses.png", cols=4, cell=(256, 320), title="Joao Pedro (#9) — 8 Clean Flipped-LEFT Poses (crisp upright #9)")

    # 3. Build zoomed crop of applaud_clap torso+hands to inspect local applaud_open feasibility
    clap = Image.open(ROOT / "assets/characters/joao_pedro/poses/applaud_clap.png").convert("RGBA")
    clap_zoom = clap.crop((110, 220, 490, 560))
    clap_zoom.save(SHEETS / "joao_clap_zoom.png")
    print("Saved polished sheets and joao_clap_zoom.png")


if __name__ == "__main__":
    main()
