"""Generate public/og-default.png — 1200x630 OG social card.

Flat navy #05142b, off-white title, Geyser #d0e3e3 tagline + dot.
DejaVu Sans (system fallback for Geist). No texture, no photo.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
NAVY = (5, 20, 43)        # #05142b Canvas
OFFWHITE = (230, 240, 240)  # #e6f0f0 ink-strong (site off-white token)
GEYSER = (208, 227, 227)   # #d0e3e3 Geyser

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

img = Image.new("RGB", (W, H), NAVY)
d = ImageDraw.Draw(img)

# --- Geyser dot, upper-left (mirrors site header logo dot) ---
dot_cx, dot_cy, dot_r = 104, 112, 10
d.ellipse([dot_cx - dot_r, dot_cy - dot_r, dot_cx + dot_r, dot_cy + dot_r], fill=GEYSER)

MARGIN_X = 100
MAX_TEXT_W = W - 2 * MARGIN_X  # 1000

# --- Title: "Philliph Drummond", auto-fit bold ---
title = "Philliph Drummond"
size = 96
while size > 40:
    f = ImageFont.truetype(BOLD, size)
    if d.textlength(title, font=f) <= MAX_TEXT_W:
        break
    size -= 2
d.text((MARGIN_X, 218), title, font=f, fill=OFFWHITE, anchor="la")
title_bottom = 218 + f.getbbox(title)[3]

# --- Tagline: Geyser, two lines ---
tagline_a = "Designing systems at the edge of cryptography,"
tagline_b = "identity, and infrastructure."
tsize = 40
while tsize > 24:
    tf = ImageFont.truetype(REG, tsize)
    if max(d.textlength(tagline_a, font=tf), d.textlength(tagline_b, font=tf)) <= MAX_TEXT_W:
        break
    tsize -= 1
line_gap = 18
ta_y = title_bottom + 64
d.text((MARGIN_X, ta_y), tagline_a, font=tf, fill=GEYSER, anchor="la")
tb_y = ta_y + tsize + line_gap
d.text((MARGIN_X, tb_y), tagline_b, font=tf, fill=GEYSER, anchor="la")

out = "public/og-default.png"
img.save(out, "PNG", optimize=True)
print(f"wrote {out}: {img.size[0]}x{img.size[1]}, title_size={size}, tagline_size={tsize}")

# --- pixel verification: both hex colors present ---
px = img.load()
bg = px[0, 0]
dot = px[dot_cx, dot_cy]
title_px = px[MARGIN_X + 10, 218 + size // 2]
tag_px = px[MARGIN_X + 10, ta_y + tsize // 2]
print("bg      :", "#%02x%02x%02x" % bg)
print("dot     :", "#%02x%02x%02x" % dot)
print("title   :", "#%02x%02x%02x" % title_px)
print("tagline :", "#%02x%02x%02x" % tag_px)
assert bg == NAVY, "background pixel mismatch"
assert dot == GEYSER, "dot pixel mismatch"
print("pixel check: OK")
