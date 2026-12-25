"""Clean local edit for Joao Pedro applaud_open from applaud_clap (with inked contour + front hand protection)."""
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont

im = Image.open("assets/characters/joao_pedro/poses/applaud_clap.png").convert("RGBA")
arr = np.array(im)
h, w = arr.shape[:2]
rgb = arr[..., :3].astype(np.int16)
is_blue = (rgb[..., 2] > 115) & (rgb[..., 2] - rgb[..., 0] > 45)

# Clean exact rear palm silhouette (extends slightly under front palm for solid overlap during pivot)
rear_poly = np.array([
    [138, 286], [208, 286], [208, 320], [218, 348],
    [226, 378], [216, 404], [190, 398], [162, 380], [138, 342]
], np.int32)
rm = np.zeros((h, w), np.uint8)
cv2.fillPoly(rm, [rear_poly], 255)
rm[(arr[..., 3] < 40) | is_blue] = 0

hand = np.zeros_like(arr)
hand[rm > 0] = arr[rm > 0]
M = cv2.getRotationMatrix2D((216.0, 404.0), 28.0, 1.0)
rot = cv2.warpAffine(hand, M, (w, h), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
out_hand = rot.copy()
base = arr.copy()
base[rm > 0, 3] = 0

# Composite opened rear palm behind intact front hand + clean body
out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
out.alpha_composite(Image.fromarray(out_hand, "RGBA"))
out.alpha_composite(Image.fromarray(base, "RGBA"))
out.save("assets/characters/joao_pedro/poses/applaud_open.png")

c1 = im.crop((110, 240, 440, 520))
c2 = out.crop((110, 240, 440, 520))
pair = Image.new("RGBA", (690, 320), (204, 224, 228, 255))
pair.alpha_composite(c2, (10, 30))
pair.alpha_composite(c1, (350, 30))
d = ImageDraw.Draw(pair)
f = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 18)
d.text((16, 6), "applaud_open (inked edit v2)", font=f, fill=(20, 24, 30, 255))
d.text((356, 6), "applaud_clap (original)", font=f, fill=(20, 24, 30, 255))
pair.save("episodes/after-you-001/sheets/clap_pair_check.png")
print("Saved inked applaud_open v2 and clap_pair_check.png")
