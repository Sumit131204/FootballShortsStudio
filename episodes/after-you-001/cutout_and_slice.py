"""Clean flood-fill cutout, halo defringe, atlas slicing, and contact-sheet builder for after-you-001."""
import pathlib
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont


def load_font(size=20):
    for p in ("C:/Windows/Fonts/arialbd.ttf", "C:/Windows/Fonts/segoeuib.ttf"):
        if pathlib.Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def cutout_white_bg(src_path, dst_path, thresh=236, close_interior=True):
    arr = np.array(Image.open(src_path).convert("RGBA"))
    rgb = arr[..., :3].astype(np.int16)
    h, w = rgb.shape[:2]
    # Near-white and very low saturation
    spread = rgb.max(axis=2) - rgb.min(axis=2)
    lum = (rgb[..., 0] + rgb[..., 1] + rgb[..., 2]) // 3
    white = (lum >= thresh) & (spread <= 26)
    num, labels = cv2.connectedComponents(white.astype(np.uint8), connectivity=4)
    border = set(np.unique(labels[0, :])) | set(np.unique(labels[-1, :])) | set(np.unique(labels[:, 0])) | set(np.unique(labels[:, -1]))
    border.discard(0)
    bg = np.isin(labels, list(border))
    arr[bg, 3] = 0
    # Optional: remove enclosed pure-white gaps BETWEEN thin legs/arms? Keep OFF for heads so eyes/teeth stay 100% solid!
    if close_interior:
        # Clean 1-pixel bright anti-alias fringe touching transparent bg
        dil = cv2.dilate(bg.astype(np.uint8), np.ones((3, 3), np.uint8), iterations=1).astype(bool)
        edge = dil & (~bg) & (lum >= 205) & (spread <= 34)
        arr[edge, 3] = np.clip((255 - lum[edge]) * 4, 0, 220).astype(np.uint8)
    pathlib.Path(dst_path).parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(arr, "RGBA").save(dst_path)
    return w, h, round(float(bg.mean() * 100), 1)


def cutout_body_with_gaps(src_path, dst_path, thresh=236):
    """Also remove large interior bright gaps (like space between arms/legs) while keeping tiny eyes/teeth/numbers safe."""
    arr = np.array(Image.open(src_path).convert("RGBA"))
    rgb = arr[..., :3].astype(np.int16)
    spread = rgb.max(axis=2) - rgb.min(axis=2)
    lum = (rgb[..., 0] + rgb[..., 1] + rgb[..., 2]) // 3
    white = (lum >= thresh) & (spread <= 24)
    num, labels, stats, _ = cv2.connectedComponentsWithStats(white.astype(np.uint8), connectivity=4)
    border = set(np.unique(labels[0, :])) | set(np.unique(labels[-1, :])) | set(np.unique(labels[:, 0])) | set(np.unique(labels[:, -1]))
    border.discard(0)
    bg = np.isin(labels, list(border))
    arr[bg, 3] = 0
    # Remove light edge fringe
    dil = cv2.dilate(bg.astype(np.uint8), np.ones((3, 3), np.uint8), iterations=1).astype(bool)
    edge = dil & (~bg) & (lum >= 205) & (spread <= 34)
    arr[edge, 3] = np.clip((255 - lum[edge]) * 4, 0, 220).astype(np.uint8)
    pathlib.Path(dst_path).parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(arr, "RGBA").save(dst_path)
    return arr.shape[1], arr.shape[0], round(float(bg.mean() * 100), 1)


def slice_grid(sheet_path, out_dir, names, cols, rows, canvas_size=(512, 512), align_mode="center"):
    """Cut a white-background atlas into aligned transparent PNG sprites."""
    out_dir = pathlib.Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    im = Image.open(sheet_path).convert("RGBA")
    W, H = im.size
    cw, ch = W // cols, H // rows
    saved = []
    for idx, name in enumerate(names):
        c, r = idx % cols, idx // rows if False else idx // cols
        crop = im.crop((c * cw, r * ch, (c + 1) * cw, (r + 1) * ch))
        tmp = out_dir / f"_tmp_{name}.png"
        crop.save(tmp)
        cutout_white_bg(tmp, tmp, thresh=234, close_interior=True)
        cut = Image.open(tmp).convert("RGBA")
        # Trim tiny empty margins around the sprite
        arr = np.array(cut)
        ys, xs = np.where(arr[..., 3] > 20)
        if xs.size == 0 or ys.size == 0:
            tmp.unlink(missing_ok=True)
            raise ValueError(f"Empty cell {name} at grid ({c},{r})")
        bbox = (int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1)
        sprite = cut.crop(bbox)
        # Fit nicely inside target canvas preserving aspect ratio
        tw, th = canvas_size
        margin_x, margin_top, margin_bot = int(tw * 0.06), int(th * 0.05), int(th * 0.04)
        max_w, max_h = tw - 2 * margin_x, th - margin_top - margin_bot
        scale = min(max_w / sprite.width, max_h / sprite.height)
        nw, nh = max(1, int(round(sprite.width * scale))), max(1, int(round(sprite.height * scale)))
        sprite_rs = sprite.resize((nw, nh), Image.Resampling.LANCZOS)
        canvas = Image.new("RGBA", canvas_size, (0, 0, 0, 0))
        ox = (tw - nw) // 2
        if align_mode == "bottom":
            oy = th - margin_bot - nh
        else:
            oy = margin_top + (max_h - nh) // 2
        canvas.alpha_composite(sprite_rs, (ox, oy))
        out_path = out_dir / f"{name}.png"
        canvas.save(out_path)
        tmp.unlink(missing_ok=True)
        saved.append(out_path)
    return saved


def build_contact_sheet(paths, labels, out_path, cols=4, cell=(320, 320), title="Preview"):
    rows = (len(paths) + cols - 1) // cols
    pad = 16
    hdr = 52
    sheet = Image.new("RGBA", (cols * cell[0] + (cols + 1) * pad, hdr + rows * (cell[1] + 34) + (rows + 1) * pad), (188, 212, 216, 255))
    d = ImageDraw.Draw(sheet)
    d.rectangle([0, 0, sheet.width, hdr], fill=(24, 32, 46, 255))
    d.text((pad, 14), title, font=load_font(22), fill=(255, 248, 223, 255))
    f = load_font(18)
    for i, (p, lbl) in enumerate(zip(paths, labels)):
        c, r = i % cols, i // cols
        x0 = pad + c * (cell[0] + pad)
        y0 = hdr + pad + r * (cell[1] + 34 + pad)
        d.rounded_rectangle([x0, y0, x0 + cell[0], y0 + cell[1]], radius=10, fill=(214, 232, 236, 255), outline=(62, 80, 92, 160), width=2)
        sp = Image.open(p).convert("RGBA")
        sp.thumbnail((cell[0] - 12, cell[1] - 12), Image.Resampling.LANCZOS)
        sheet.alpha_composite(sp, (x0 + (cell[0] - sp.width) // 2, y0 + (cell[1] - sp.height) // 2))
        d.text((x0 + 6, y0 + cell[1] + 6), lbl, font=f, fill=(24, 28, 34, 255))
    pathlib.Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    sheet.save(out_path)


if __name__ == "__main__":
    print("Helper loaded successfully.")
