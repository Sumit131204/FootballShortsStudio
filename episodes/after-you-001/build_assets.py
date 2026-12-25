"""Build procedural non-public-figure assets, storyboard sheet, and original audio stems for after-you-001."""
import math
import wave
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
EP = ROOT / "episodes" / "after-you-001"
BG_DIR = ROOT / "assets" / "backgrounds"
PROP_DIR = ROOT / "assets" / "props"
AUDIO_DIR = EP / "audio"
for d in (BG_DIR, PROP_DIR, AUDIO_DIR):
    d.mkdir(parents=True, exist_ok=True)

INK = (24, 20, 18, 255)
INK_RGB = (24, 20, 18)
CREAM = (255, 248, 223, 255)


def load_font(size, bold=True):
    candidates = [
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
        "C:/Windows/Fonts/segoeuib.ttf" if bold else "C:/Windows/Fonts/segoeui.ttf",
        "C:/Windows/Fonts/calibrib.ttf",
    ]
    for p in candidates:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def draw_sky_and_trees(draw, w, h, horizon_y):
    for y in range(horizon_y):
        t = y / max(1, horizon_y)
        r = int(105 + 100 * t)
        g = int(176 + 60 * t)
        b = int(242 + 12 * t)
        draw.line([(0, y), (w, y)], fill=(r, g, b, 255))

    # Crisp 2-tone cel clouds
    clouds = [(140, 220, 160, 48), (640, 180, 210, 56), (920, 310, 140, 42), (310, 380, 120, 36)]
    for cx, cy, cw, ch in clouds:
        draw.rounded_rectangle([cx - cw, cy - ch // 2, cx + cw, cy + ch], radius=ch, fill=(238, 248, 255, 255), outline=(192, 222, 244, 255), width=3)
        draw.ellipse([cx - cw * 0.55, cy - ch * 1.15, cx + cw * 0.15, cy + ch * 0.3], fill=(255, 255, 255, 255))
        draw.ellipse([cx - cw * 0.05, cy - ch * 1.35, cx + cw * 0.65, cy + ch * 0.2], fill=(255, 255, 255, 255))

    # Distant rolling training-ground hedge / treeline
    rng = np.random.default_rng(18)
    for i in range(-1, 14):
        tx = i * 96 + int(rng.integers(-15, 15))
        rad = int(rng.integers(58, 92))
        ty = horizon_y - int(rad * 0.45)
        draw.ellipse([tx - rad, ty - rad, tx + rad, ty + rad], fill=(28, 86, 46, 255), outline=INK, width=3)
        draw.ellipse([tx - rad + 10, ty - rad + 8, tx + rad - 16, ty + rad - 22], fill=(45, 118, 60, 255))

    # Low wooden/metal perimeter fence along horizon
    fence_y = horizon_y - 42
    draw.rectangle([0, fence_y, w, horizon_y], fill=(50, 72, 62, 255), outline=INK, width=3)
    for x in range(0, w + 60, 90):
        draw.line([(x, fence_y - 12), (x, horizon_y)], fill=INK, width=5)
    draw.line([(0, fence_y + 14), (w, fence_y + 14)], fill=(96, 122, 108, 255), width=3)

    # Low distant training building roof peak on left
    draw.rectangle([30, horizon_y - 110, 290, horizon_y - 36], fill=(224, 232, 240, 255), outline=INK, width=3)
    draw.rectangle([20, horizon_y - 124, 300, horizon_y - 106], fill=(28, 72, 158, 255), outline=INK, width=3)
    for wx in range(60, 260, 56):
        draw.rectangle([wx, horizon_y - 90, wx + 36, horizon_y - 58], fill=(138, 186, 224, 255), outline=INK, width=2)


def make_training_pitch_day():
    w, h = 1080, 1920
    img = Image.new("RGBA", (w, h), (0, 0, 0, 255))
    draw = ImageDraw.Draw(img)
    horizon_y = 660
    draw_sky_and_trees(draw, w, h, horizon_y)

    # Striped mowed daylight turf in perspective
    draw.rectangle([0, horizon_y, w, h], fill=(0, 149, 43, 255))
    stripes = 12
    for i in range(stripes):
        t0 = i / stripes
        t1 = (i + 1) / stripes
        y0 = int(horizon_y + (h - horizon_y) * (t0 ** 1.35))
        y1 = int(horizon_y + (h - horizon_y) * (t1 ** 1.35))
        color = (14, 158, 52, 255) if i % 2 == 0 else (8, 134, 42, 255)
        draw.rectangle([0, y0, w, y1], fill=color)

    # Horizon turf contact shadow strip
    draw.rectangle([0, horizon_y, w, horizon_y + 18], fill=(11, 66, 24, 180))
    draw.line([(0, horizon_y), (w, horizon_y)], fill=INK, width=4)

    # Subtle side perspective touchlines & center-box markings
    draw.line([(90, horizon_y + 10), (-140, h)], fill=(242, 248, 236, 175), width=7)
    draw.line([(w - 90, horizon_y + 10), (w + 140, h)], fill=(242, 248, 236, 175), width=7)

    # Soft radial corner sunlight wash (smooth gradient, zero hard ring edge)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    dist = np.sqrt(((xx - 140.0) / 560.0) ** 2 + ((yy - 120.0) / 560.0) ** 2)
    alpha = np.clip((1.0 - dist), 0.0, 1.0) ** 2.0 * 64.0
    glow_arr = np.zeros((h, w, 4), dtype=np.uint8)
    glow_arr[..., 0] = 255
    glow_arr[..., 1] = 246
    glow_arr[..., 2] = 200
    glow_arr[..., 3] = alpha.astype(np.uint8)
    img = Image.alpha_composite(img, Image.fromarray(glow_arr, mode="RGBA"))
    img.save(BG_DIR / "training_pitch_day.png")


def make_training_pitch_goal():
    w, h = 1080, 1920
    img = Image.new("RGBA", (w, h), (0, 0, 0, 255))
    draw = ImageDraw.Draw(img)
    horizon_y = 740
    draw_sky_and_trees(draw, w, h, horizon_y)

    # Striped pitch approaching penalty box
    draw.rectangle([0, horizon_y, w, h], fill=(0, 149, 43, 255))
    for i in range(10):
        t0, t1 = i / 10, (i + 1) / 10
        y0 = int(horizon_y + (h - horizon_y) * (t0 ** 1.3))
        y1 = int(horizon_y + (h - horizon_y) * (t1 ** 1.3))
        color = (16, 160, 54, 255) if i % 2 == 0 else (9, 132, 42, 255)
        draw.rectangle([0, y0, w, y1], fill=color)
    draw.line([(0, horizon_y), (w, horizon_y)], fill=INK, width=4)

    # Penalty box painted lines on turf
    draw.polygon([(140, 1020), (940, 1020), (1120, 1440), (-40, 1440)], outline=(248, 250, 244, 225), width=12)
    draw.ellipse([524, 1275, 556, 1297], fill=(248, 250, 244, 235))
    img.save(BG_DIR / "training_pitch_goal.png")


def make_flashback_blue_wash():
    w, h = 1080, 1920
    img = Image.new("RGBA", (w, h), (16, 30, 62, 255))
    draw = ImageDraw.Draw(img)
    for y in range(h):
        t = y / h
        r = int(12 + 24 * (1 - abs(t - 0.45)))
        g = int(28 + 54 * (1 - abs(t - 0.45)))
        b = int(72 + 108 * (1 - abs(t - 0.45)))
        draw.line([(0, y), (w, y)], fill=(r, g, b, 255))

    # Diagonal stadium floodlight shafts
    rays = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    rd = ImageDraw.Draw(rays)
    rd.polygon([(0, 0), (360, 0), (880, h), (420, h)], fill=(120, 182, 255, 28))
    rd.polygon([(w, 0), (w - 300, 0), (240, h), (620, h)], fill=(255, 212, 128, 20))
    # Bokeh stadium lights
    for cx, cy, rad, col in [
        (160, 260, 90, (255, 246, 210, 38)),
        (910, 290, 110, (200, 230, 255, 36)),
        (240, 1520, 120, (120, 190, 255, 26)),
        (860, 1480, 100, (233, 177, 61, 24)),
    ]:
        rd.ellipse([cx - rad, cy - rad, cx + rad, cy + rad], fill=col)
    img = Image.alpha_composite(img, rays)

    # Subtle scanline texture (alpha-composited properly so background stays opaque)
    scan = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d2 = ImageDraw.Draw(scan)
    for y in range(0, h, 14):
        d2.line([(0, y), (w, y)], fill=(8, 16, 36, 48), width=2)
    img = Image.alpha_composite(img, scan)
    img.save(BG_DIR / "flashback_blue_wash.png")


def make_football():
    s = 260
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    cx, cy, r = s // 2, s // 2, 104
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(248, 248, 245, 255), outline=INK, width=8)
    # Cel shadow crescent bottom-right
    shadow = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    sd = ImageDraw.Draw(shadow)
    sd.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(208, 214, 224, 255))
    sd.ellipse([cx - r - 28, cy - r - 30, cx + r - 22, cy + r - 24], fill=(0, 0, 0, 0))
    mask = Image.new("L", (s, s), 0)
    ImageDraw.Draw(mask).ellipse([cx - r + 4, cy - r + 4, cx + r - 4, cy + r - 4], fill=255)
    img.paste(shadow, (0, 0), Image.composite(shadow.getchannel("A"), Image.new("L", (s, s), 0), mask))

    # Classic center pentagon + outer seam patches masked cleanly inside ball circle
    patch_layer = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    pd = ImageDraw.Draw(patch_layer)
    pts = [(cx + int(34 * math.cos(math.radians(a - 90))), cy + int(34 * math.sin(math.radians(a - 90)))) for a in range(0, 360, 72)]
    pd.polygon(pts, fill=INK)
    for a in range(0, 360, 72):
        rad = math.radians(a - 90)
        x1 = cx + int(34 * math.cos(rad))
        y1 = cy + int(34 * math.sin(rad))
        x2 = cx + int(84 * math.cos(rad))
        y2 = cy + int(84 * math.sin(rad))
        pd.line([(x1, y1), (x2, y2)], fill=INK, width=6)
        px = cx + int(102 * math.cos(rad))
        py = cy + int(102 * math.sin(rad))
        pd.ellipse([px - 26, py - 26, px + 26, py + 26], fill=INK)
    img.paste(patch_layer, (0, 0), Image.composite(patch_layer.getchannel("A"), Image.new("L", (s, s), 0), mask))
    # Re-stroke outer ring cleanly
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=INK, width=9)
    # Crisp highlight oval
    draw.ellipse([cx - 56, cy - 68, cx - 22, cy - 42], fill=(255, 255, 255, 235))
    img.save(PROP_DIR / "football.png")


def make_mannequin_row():
    w, h = 920, 420
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    for mx in (210, 460, 710):
        # Ground cast shadow
        draw.ellipse([mx - 62, 378, mx + 62, 408], fill=(10, 48, 20, 120))
        # Metal spikes
        draw.line([(mx - 22, 352), (mx - 22, 392)], fill=(90, 96, 108, 255), width=9)
        draw.line([(mx + 22, 352), (mx + 22, 392)], fill=(90, 96, 108, 255), width=9)
        # Yellow cel-shaded torso silhouette
        body = [
            (mx - 36, 352), (mx - 58, 178), (mx - 66, 128), (mx - 34, 108),
            (mx + 34, 108), (mx + 66, 128), (mx + 58, 178), (mx + 36, 352)
        ]
        draw.polygon(body, fill=(246, 208, 42, 255), outline=INK, width=7)
        # Right cel shadow band
        draw.polygon([(mx + 14, 112), (mx + 60, 130), (mx + 54, 176), (mx + 32, 348), (mx + 12, 348)], fill=(214, 168, 24, 255))
        draw.polygon(body, outline=INK, width=7)
        # Mannequin head
        draw.ellipse([mx - 34, 34, mx + 34, 108], fill=(246, 208, 42, 255), outline=INK, width=7)
        draw.pieslice([mx - 30, 38, mx + 30, 104], -60, 90, fill=(214, 168, 24, 255))
        draw.ellipse([mx - 34, 34, mx + 34, 108], outline=INK, width=7)
        # Chest highlight stripe
        draw.line([(mx - 38, 152), (mx - 22, 326)], fill=(255, 242, 146, 220), width=8)
    img.save(PROP_DIR / "mannequin_row.png")


def make_chalk_line():
    w, h = 1080, 72
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    draw.polygon([(20, 28), (1060, 28), (1076, 48), (4, 48)], fill=(248, 250, 244, 238))
    rng = np.random.default_rng(7)
    for _ in range(90):
        px = int(rng.integers(20, 1060))
        py = int(rng.integers(24, 52))
        draw.rectangle([px, py, px + 8, py + 4], fill=(255, 255, 255, 180))
    img.save(PROP_DIR / "chalk_line.png")


def make_practice_goal(ripple=False):
    w, h = 920, 560
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    # Back depth frame coordinates
    fl, ft, fr, fb = 80, 80, 840, 490
    bl, bt, br, bb = 165, 130, 755, 455

    # Ground shadow inside goal
    draw.polygon([(fl, fb), (fr, fb), (br, bb), (bl, bb)], fill=(8, 52, 22, 95))

    # Mesh netting (back + sides + roof)
    net_col = (232, 240, 248, 220)
    cols = 18
    rows = 9
    for i in range(cols + 1):
        t = i / cols
        x_top = bl + (br - bl) * t
        if ripple:
            bow = 28 * math.sin(math.pi * t)
            x_mid = x_top + bow * (t - 0.5) * 1.4
            draw.line([(x_top, bt), (x_mid, (bt + bb) / 2 - 14 * math.sin(math.pi * t)), (x_top, bb)], fill=net_col, width=3)
        else:
            draw.line([(x_top, bt), (x_top, bb)], fill=net_col, width=3)
        draw.line([(fl + (fr - fl) * t, ft), (x_top, bt)], fill=net_col, width=2)
    for j in range(rows + 1):
        t = j / rows
        y = bt + (bb - bt) * t
        if ripple:
            mid_y = y + 18 * math.sin(math.pi * t)
            draw.line([(bl, y), ((bl + br) / 2, mid_y), (br, y)], fill=net_col, width=3)
        else:
            draw.line([(bl, y), (br, y)], fill=net_col, width=3)
        draw.line([(fl, ft + (fb - ft) * t), (bl, y)], fill=net_col, width=2)
        draw.line([(fr, ft + (fb - ft) * t), (br, y)], fill=net_col, width=2)

    # Rear support tubes
    draw.line([(bl, bt), (br, bt)], fill=(176, 190, 204, 255), width=8)
    draw.line([(bl, bt), (bl, bb)], fill=(176, 190, 204, 255), width=8)
    draw.line([(br, bt), (br, bb)], fill=(176, 190, 204, 255), width=8)
    draw.line([(bl, bb), (br, bb)], fill=(160, 174, 188, 255), width=8)

    # Front white aluminum frame with clean joined corners & bold dark ink
    for seg in [((fl, ft), (fr, ft)), ((fl, ft), (fl, fb)), ((fr, ft), (fr, fb))]:
        draw.line([seg[0], seg[1]], fill=INK, width=26)
    for cx, cy in ((fl, ft), (fr, ft)):
        draw.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], fill=INK)
    for seg in [((fl, ft), (fr, ft)), ((fl, ft), (fl, fb)), ((fr, ft), (fr, fb))]:
        draw.line([seg[0], seg[1]], fill=(248, 250, 252, 255), width=16)
    for cx, cy in ((fl, ft), (fr, ft)):
        draw.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=(248, 250, 252, 255))

    # Side base bars
    draw.line([(fl, fb), (bl, bb)], fill=INK, width=14)
    draw.line([(fl, fb), (bl, bb)], fill=(232, 238, 244, 255), width=8)
    draw.line([(fr, fb), (br, bb)], fill=INK, width=14)
    draw.line([(fr, fb), (br, bb)], fill=(232, 238, 244, 255), width=8)

    out = "practice_goal_ripple.png" if ripple else "practice_goal.png"
    img.save(PROP_DIR / out)


def make_offside_card(name_text, minute_text, filename, tilt=-3.5, sil_flip=False):
    w, h = 860, 620
    card = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(card)
    # Rounded card drop shadow + crisp white border
    d.rounded_rectangle([38, 42, w - 26, h - 22], radius=34, fill=(6, 12, 28, 175))
    d.rounded_rectangle([24, 24, w - 40, h - 38], radius=34, fill=(18, 44, 108, 255), outline=(255, 250, 236, 255), width=10)
    # Subtle inner pitch stripe bottom
    d.rounded_rectangle([36, 360, w - 52, h - 50], radius=22, fill=(14, 118, 48, 255))

    # Dynamic generic footballer celebration silhouette (NOT a likeness)
    sx = 610 if not sil_flip else 235
    sil_col = (28, 72, 168, 255)
    d.ellipse([sx - 46, 118, sx + 46, 210], fill=sil_col, outline=(255, 248, 223, 210), width=5)
    d.polygon([(sx - 58, 214), (sx + 58, 214), (sx + 76, 376), (sx - 76, 376)], fill=sil_col, outline=(255, 248, 223, 210), width=5)
    # Raised arms
    d.line([(sx - 52, 238), (sx - 122, 152)], fill=sil_col, width=28)
    d.line([(sx + 52, 238), (sx + 122, 146)], fill=sil_col, width=28)
    # Red VAR laser offside line vertically cutting through silhouette!
    lx = sx + (54 if not sil_flip else -54)
    d.line([(lx, 56), (lx, h - 68)], fill=(255, 58, 52, 245), width=10)
    d.line([(lx - 18, 56), (lx - 18, h - 68)], fill=(80, 198, 255, 195), width=5)

    # Bold player name + minute
    f_name = load_font(62, bold=True)
    f_min = load_font(96, bold=True)
    f_sub = load_font(26, bold=True)
    tx = 72 if not sil_flip else 375
    d.text((tx, 76), "21 DEC 2026 · CHE 0–2 AVL", font=f_sub, fill=(233, 194, 72, 255))
    d.text((tx, 126), name_text, font=f_name, fill=(255, 250, 238, 255))
    d.text((tx, 198), minute_text, font=f_min, fill=(255, 214, 72, 255))

    # Horizontal red VAR check scanline bar
    d.rectangle([38, 304, w - 54, 316], fill=(255, 62, 54, 215))

    # Giant tilted rubber stamp: OFFSIDE!
    stamp = Image.new("RGBA", (620, 190), (0, 0, 0, 0))
    sd = ImageDraw.Draw(stamp)
    sd.rounded_rectangle([14, 14, 606, 176], radius=22, fill=(196, 18, 18, 242), outline=(255, 246, 236, 255), width=10)
    sd.text((54, 36), "OFFSIDE!", font=load_font(104, bold=True), fill=(255, 248, 238, 255))
    stamp = stamp.rotate(9.0 if not sil_flip else -8.0, resample=Image.BICUBIC, expand=True)
    card.alpha_composite(stamp, (92 if not sil_flip else 160, 342))

    rotated = card.rotate(tilt, resample=Image.BICUBIC, expand=True)
    rotated.save(PROP_DIR / filename)


def make_sweat_drop():
    s = 160
    img = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    # Clean smooth teardrop contour (zero internal double outlines)
    pts = []
    for k in range(48):
        a = 2 * math.pi * k / 48
        x = 80 + 38 * math.sin(a) * (1 - 0.52 * math.cos(a)) ** 0.85
        y = 86 - 58 * math.cos(a)
        if y < 86:
            y = 86 - (86 - y) * 1.15
        pts.append((x, y))
    d.polygon(pts, fill=(122, 216, 255, 255))
    d.line(pts + [pts[0]], fill=INK, width=7, joint="curve")
    d.ellipse([58, 86, 74, 114], fill=(255, 255, 255, 235))
    img.save(PROP_DIR / "sweat_drop.png")


def make_onside_badge():
    w, h = 440, 168
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([12, 12, w - 12, h - 12], radius=24, fill=(14, 158, 66, 248), outline=(255, 250, 238, 255), width=9)
    d.text((34, 30), "ONSIDE OK", font=load_font(62, bold=True), fill=(255, 250, 238, 255))
    d.text((132, 108), "(PARODY JOKE)", font=load_font(22, bold=True), fill=(224, 255, 226, 255))
    img.save(PROP_DIR / "onside_badge.png")


def make_storyboard_sheet():
    cw, ch = 360, 640
    cols, rows = 3, 2
    pad = 24
    header_h = 84
    sheet = Image.new("RGBA", (cols * cw + (cols + 1) * pad, header_h + rows * ch + (rows + 1) * pad), (18, 24, 36, 255))
    sd = ImageDraw.Draw(sheet)
    sd.text((pad, 26), "AFTER YOU (after-you-001) — STORYBOARD · 9:16 · 30 FPS · 29.0s · FICTIONAL PARODY", font=load_font(22, bold=True), fill=CREAM)

    panels = [
        ("S01 · 0–3s (f0–90)", "HOOK: The Retreat", "Both strikers step BACK\naway from rolling ball\nbehind yellow mannequins.", (22, 118, 48), "Ambience + turf scuffs"),
        ("S02 · 3–7s (f90–210)", "FLASHBACK: Twice Burned", "Card 1: WELBECK 48' OFFSIDE!\nCard 2: JOAO PEDRO 74' OFFSIDE!\n(21 Dec 2026 CHE 0–2 AVL)", (24, 48, 108), "VAR double-beep x2"),
        ("S03 · 7–13s (f210–390)", "ESCALATION 1: After You", "0.3s silence -> butler bow\n'After you.' / 'No, no — you!'\nBoth stay behind chalk line.", (18, 128, 52), "Cheeky bass enters"),
        ("S04 · 13–20s (f390–600)", "ESCALATION 2: Chicken Game", "Both lunge, brake nose-to-nose\n(sweat drop!), tiptoe backwards.\nBall slips past unchallenged.", (16, 112, 46), "Skid + music drop + tiptoe"),
        ("S05 · 20–25s (f600–750)", "PAYOFF: Empty Net", "Ball trickles into empty goal!\nWhip-cut: stunned double-take\n+ comic ONSIDE parody stamp.", (14, 134, 52), "Net swish + 0.45s silence"),
        ("S06 · 25–29s (f750–870)", "PUNCHLINE: Applause", "Danny points at motionless ball:\n'At least he's onside.'\nJoao gives 3 slow claps.", (18, 116, 48), "Dry sting + 3 claps"),
    ]
    f_lbl = load_font(20, bold=True)
    f_ttl = load_font(22, bold=True)
    f_body = load_font(17, bold=False)
    for idx, (ts, title, desc, bg_col, audio_txt) in enumerate(panels):
        c, r = idx % cols, idx // cols
        x0 = pad + c * (cw + pad)
        y0 = header_h + pad + r * (ch + pad)
        sd.rounded_rectangle([x0, y0, x0 + cw, y0 + ch], radius=16, fill=(*bg_col, 255), outline=(238, 242, 248, 255), width=4)
        # Safe zone dashed/thin guide rectangle
        sd.rectangle([x0 + 24, y0 + 60, x0 + cw - 56, y0 + ch - 154], outline=(255, 248, 223, 95), width=2)
        # Header bar
        sd.rounded_rectangle([x0 + 8, y0 + 8, x0 + cw - 8, y0 + 48], radius=8, fill=(10, 14, 22, 220))
        sd.text((x0 + 18, y0 + 16), ts, font=f_lbl, fill=(255, 214, 72, 255))
        # Sketch actors placeholder boxes (explicitly NOT final likenesses)
        if idx in (0, 2, 3, 4, 5):
            sd.ellipse([x0 + 68, y0 + 190, x0 + 138, y0 + 260], outline=(255, 248, 223, 210), width=3)
            sd.rectangle([x0 + 82, y0 + 262, x0 + 124, y0 + 340], fill=(28, 78, 188, 210), outline=(255, 248, 223, 210), width=2)
            sd.text((x0 + 82, y0 + 286), "#18", font=f_lbl, fill=CREAM)
            sd.ellipse([x0 + 198, y0 + 190, x0 + 268, y0 + 260], outline=(255, 248, 223, 210), width=3)
            sd.rectangle([x0 + 212, y0 + 262, x0 + 254, y0 + 340], fill=(28, 78, 188, 210), outline=(255, 248, 223, 210), width=2)
            sd.text((x0 + 220, y0 + 286), "#9", font=f_lbl, fill=CREAM)
            sd.ellipse([x0 + 150, y0 + 356, x0 + 186, y0 + 392], fill=(248, 248, 245, 255), outline=INK, width=3)
            if idx == 4:
                sd.rectangle([x0 + 96, y0 + 92, x0 + 264, y0 + 168], outline=(255, 250, 244, 240), width=4)
        else:
            sd.rounded_rectangle([x0 + 34, y0 + 140, x0 + 250, y0 + 270], radius=10, fill=(196, 28, 28, 220), outline=CREAM, width=3)
            sd.text((x0 + 54, y0 + 188), "OFFSIDE 48'", font=f_ttl, fill=CREAM)
            sd.rounded_rectangle([x0 + 84, y0 + 290, x0 + 300, y0 + 420], radius=10, fill=(196, 28, 28, 220), outline=CREAM, width=3)
            sd.text((x0 + 104, y0 + 338), "OFFSIDE 74'", font=f_ttl, fill=CREAM)

        # Bottom notes box
        sd.rounded_rectangle([x0 + 8, y0 + ch - 148, x0 + cw - 8, y0 + ch - 8], radius=10, fill=(10, 14, 22, 232))
        sd.text((x0 + 18, y0 + ch - 138), title, font=f_ttl, fill=CREAM)
        sd.multiline_text((x0 + 18, y0 + ch - 108), desc, font=f_body, fill=(214, 226, 240, 255), spacing=4)
        sd.text((x0 + 18, y0 + ch - 34), "SFX: " + audio_txt, font=load_font(15, bold=True), fill=(120, 232, 168, 255))

    sheet.save(EP / "storyboard_sheet.png")


def write_wav(path, mono_signal, sr=48000):
    sig = np.clip(mono_signal, -0.95, 0.95)
    pcm = (sig * 32767.0).astype(np.int16)
    stereo = np.column_stack((pcm, pcm))
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(stereo.tobytes())


def make_audio_stems():
    sr = 48000
    rng = np.random.default_rng(42)

    # 1. Daylight training ambience (29.0s)
    dur = 29.0
    t = np.linspace(0, dur, int(sr * dur), endpoint=False)
    wind = rng.normal(0, 1, t.size)
    wind = np.convolve(wind, np.ones(180) / 180, mode="same") * 0.08
    birds = np.zeros_like(t)
    for bt in (1.2, 4.4, 8.1, 11.7, 16.5, 21.0, 26.8):
        i0 = int(bt * sr)
        n = int(0.18 * sr)
        if i0 + n < birds.size:
            lt = np.linspace(0, 0.18, n, endpoint=False)
            freq = 2400 + 850 * np.sin(2 * math.pi * 12 * lt)
            env = np.sin(math.pi * lt / 0.18) ** 1.6
            birds[i0:i0 + n] += 0.025 * env * np.sin(2 * math.pi * np.cumsum(freq) / sr)
    write_wav(AUDIO_DIR / "ambience_daylight.wav", wind + birds, sr)

    # 2. Turf back-step scuffs + tiny squeak (3.0s)
    t = np.linspace(0, 3.0, int(sr * 3.0), endpoint=False)
    scuffs = np.zeros_like(t)
    for st in (0.18, 0.66, 1.15, 1.62, 2.08, 2.52):
        i0 = int(st * sr)
        n = int(0.11 * sr)
        lt = np.linspace(0, 0.11, n, endpoint=False)
        env = np.exp(-26 * lt) * (1 - np.exp(-180 * lt))
        burst = np.convolve(rng.normal(0, 1, n), np.ones(12) / 12, mode="same")
        scuffs[i0:i0 + n] += 0.24 * env * burst
    # Cute brake squeak at 2.65s
    i0, n = int(2.65 * sr), int(0.14 * sr)
    lt = np.linspace(0, 0.14, n, endpoint=False)
    f = np.linspace(1550, 920, n)
    scuffs[i0:i0 + n] += 0.10 * np.sin(math.pi * lt / 0.14) * np.sin(2 * math.pi * np.cumsum(f) / sr)
    write_wav(AUDIO_DIR / "sfx_backsteps.wav", scuffs, sr)

    # 3. VAR flashback cards (4.0s)
    t = np.linspace(0, 4.0, int(sr * 4.0), endpoint=False)
    var = np.zeros_like(t)
    for ct, base_f in ((0.95, 880.0), (2.95, 987.77)):
        # Double beep
        for dt in (0.0, 0.12):
            i0, n = int((ct + dt) * sr), int(0.085 * sr)
            lt = np.linspace(0, 0.085, n, endpoint=False)
            var[i0:i0 + n] += 0.22 * np.sin(math.pi * lt / 0.085) * np.sin(2 * math.pi * base_f * lt)
        # Stamp thud
        i0, n = int((ct + 0.28) * sr), int(0.24 * sr)
        lt = np.linspace(0, 0.24, n, endpoint=False)
        f = np.linspace(140, 46, n)
        var[i0:i0 + n] += 0.42 * np.exp(-16 * lt) * np.sin(2 * math.pi * np.cumsum(f) / sr)
    write_wav(AUDIO_DIR / "sfx_var_cards.wav", var, sr)

    # 4. Cheeky plucked bassline (13.0s covering S03-S04, silent gap at 7.9-8.6s for freeze!)
    t = np.linspace(0, 13.0, int(sr * 13.0), endpoint=False)
    bass = np.zeros_like(t)
    notes = [(0.3, 196.0), (0.8, 246.9), (1.3, 220.0), (1.8, 196.0), (2.3, 146.8), (2.8, 164.8),
             (3.4, 196.0), (3.9, 246.9), (4.4, 293.7), (4.9, 246.9), (5.4, 220.0), (5.9, 196.0),
             (6.4, 146.8), (6.9, 196.0), (7.4, 246.9),
             # Freeze gap ~7.9 to 8.6 (maps to 14.9-15.6s!)
             (9.0, 220.0), (9.45, 246.9), (9.9, 261.6), (10.35, 246.9), (10.8, 220.0), (11.25, 196.0),
             (11.7, 164.8), (12.15, 146.8)]
    for nt, nf in notes:
        i0, n = int(nt * sr), int(0.32 * sr)
        if i0 + n <= bass.size:
            lt = np.linspace(0, 0.32, n, endpoint=False)
            env = np.exp(-9.5 * lt) * (1 - np.exp(-220 * lt))
            tone = 0.65 * np.sin(2 * math.pi * nf * lt) + 0.25 * np.sin(4 * math.pi * nf * lt)
            bass[i0:i0 + n] += 0.20 * env * tone
    write_wav(AUDIO_DIR / "music_cheeky_bass.wav", bass, sr)

    # 5. Brake skid freeze (2.0s)
    t = np.linspace(0, 2.0, int(sr * 2.0), endpoint=False)
    skid = np.zeros_like(t)
    i0, n = int(0.08 * sr), int(0.28 * sr)
    lt = np.linspace(0, 0.28, n, endpoint=False)
    noise = np.convolve(rng.normal(0, 1, n), np.ones(8) / 8, mode="same")
    skid[i0:i0 + n] += 0.20 * np.exp(-9 * lt) * noise
    f = np.linspace(1240, 480, n)
    skid[i0:i0 + n] += 0.14 * np.exp(-10 * lt) * np.sin(2 * math.pi * np.cumsum(f) / sr)
    write_wav(AUDIO_DIR / "sfx_freeze_skid.wav", skid, sr)

    # 6. Net swish / soft goal plop (3.0s)
    t = np.linspace(0, 3.0, int(sr * 3.0), endpoint=False)
    net = np.zeros_like(t)
    i0, n = int(1.6 * sr), int(0.45 * sr)
    lt = np.linspace(0, 0.45, n, endpoint=False)
    swish = np.convolve(rng.normal(0, 1, n), np.ones(18) / 18, mode="same")
    net[i0:i0 + n] += 0.30 * np.exp(-7 * lt) * (1 - np.exp(-90 * lt)) * swish
    net[i0:i0 + n] += 0.18 * np.exp(-14 * lt) * np.sin(2 * math.pi * np.cumsum(np.linspace(120, 62, n)) / sr)
    write_wav(AUDIO_DIR / "sfx_net_swish.wav", net, sr)

    # 7. Polite ONSIDE ding (1.5s)
    t = np.linspace(0, 1.5, int(sr * 1.5), endpoint=False)
    ding = 0.22 * np.exp(-4.8 * t) * (np.sin(2 * math.pi * 1046.5 * t) + 0.45 * np.sin(2 * math.pi * 1568.0 * t))
    write_wav(AUDIO_DIR / "sfx_onside_ding.wav", ding, sr)

    # 8. Three slow hand claps + warm short chord tag (3.0s)
    t = np.linspace(0, 3.0, int(sr * 3.0), endpoint=False)
    claps = np.zeros_like(t)
    for ct in (0.3, 0.8, 1.3):
        i0, n = int(ct * sr), int(0.09 * sr)
        lt = np.linspace(0, 0.09, n, endpoint=False)
        env = np.exp(-48 * lt) * (1 - np.exp(-600 * lt))
        burst = np.convolve(rng.normal(0, 1, n), np.ones(5) / 5, mode="same")
        claps[i0:i0 + n] += 0.38 * env * burst
    # Warm tag chord (G major light pluck at 1.45s)
    i0 = int(1.45 * sr)
    n = claps.size - i0
    lt = np.linspace(0, n / sr, n, endpoint=False)
    chord = (np.sin(2 * math.pi * 196.0 * lt) + 0.7 * np.sin(2 * math.pi * 246.94 * lt) + 0.6 * np.sin(2 * math.pi * 293.66 * lt)) / 2.3
    claps[i0:] += 0.14 * np.exp(-2.6 * lt) * (1 - np.exp(-120 * lt)) * chord
    write_wav(AUDIO_DIR / "sfx_slow_claps.wav", claps, sr)


def main():
    make_training_pitch_day()
    make_training_pitch_goal()
    make_flashback_blue_wash()
    make_football()
    make_mannequin_row()
    make_chalk_line()
    make_practice_goal(ripple=False)
    make_practice_goal(ripple=True)
    make_offside_card("WELBECK", "48'", "offside_card_welbeck.png", tilt=-3.5, sil_flip=False)
    make_offside_card("JOAO PEDRO", "74'", "offside_card_joao.png", tilt=3.2, sil_flip=True)
    make_sweat_drop()
    make_onside_badge()
    make_storyboard_sheet()
    make_audio_stems()
    print("Built all non-likeness backgrounds, props, cards, storyboard sheet, and 8 original audio stems.")


if __name__ == "__main__":
    main()
