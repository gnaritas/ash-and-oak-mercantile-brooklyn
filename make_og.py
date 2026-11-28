#!/usr/bin/env python3
"""make_og.py — og.png 1200x630 share card for Ash & Oak Mercantile (Brooklyn MI).
Bone-paper gradient with a faint gold glow behind the wordmark, the house twig mark
(ash leaflets + lobed oak leaf + ash key seed — same geometry as the on-site SVG)
centered above, the tagline in serif italic, a gold small-caps subline, and a sage
garland hairline along the bottom. Shop identity only — no builder tokens. Hard fit
assertions."""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "public", "og.png")

W, H = 1200, 630
BONE = (247, 244, 236)
BONE2 = (239, 233, 219)
INK = (36, 33, 25)
INK2 = (76, 70, 56)
SAGE = (93, 112, 86)
SAGE_DK = (65, 81, 61)
GOLD = (176, 138, 79)
GOLD3 = (206, 168, 104)

def SERIF(size, italic=False, bold=True):
    cands = (["/System/Library/Fonts/Supplemental/Iowan Old Style BoldItalic.ttf",
              "/System/Library/Fonts/Supplemental/Georgia BoldItalic.ttf"] if italic else
             ["/System/Library/Fonts/Supplemental/Iowan Old Style Bold.ttf",
              "/System/Library/Fonts/Supplemental/Georgia Bold.ttf",
              "/System/Library/Fonts/Times.ttc"])
    for c in cands:
        if os.path.exists(c):
            try:
                return ImageFont.truetype(c, size)
            except OSError:
                continue
    return ImageFont.load_default()

def SANS(size):
    cands = ["/System/Library/Fonts/Supplemental/Arial Bold.ttf",
             "/System/Library/Fonts/Supplemental/Helvetica Bold.ttf"]
    for c in cands:
        if os.path.exists(c):
            try:
                return ImageFont.truetype(c, size)
            except OSError:
                continue
    return ImageFont.load_default()

img = Image.new("RGB", (W, H), BONE)
dr = ImageDraw.Draw(img)

# vertical bone gradient
for y in range(H):
    t = y / max(1, H - 1)
    r = int(BONE[0] + (BONE2[0] - BONE[0]) * t)
    g = int(BONE[1] + (BONE2[1] - BONE[1]) * t)
    b = int(BONE[2] + (BONE2[2] - BONE[2]) * t)
    dr.line([(0, y), (W, y)], fill=(r, g, b))

# faint gold radial glow centered behind the wordmark line
GX, GY, GR = W // 2, 330, 480
for y in range(H):
    dy = y - GY
    if abs(dy) > GR:
        continue
    rowfall = (1 - (dy / GR) ** 2) ** 1.4
    span = int(GR * 1.55 * rowfall)
    xa, xb = max(0, GX - span), min(W, GX + span)
    for x in range(xa, xb):
        dx = (x - GX) / span if span else 1
        f = rowfall * (1 - dx * dx) ** 1.6
        if f <= 0.01:
            continue
        base = img.getpixel((x, y))
        nr = int(max(0, base[0] + (GOLD3[0] - 255) * f * 0.18))
        ng = int(max(0, base[1] + (GOLD3[1] - 255) * f * 0.16))
        nb = int(max(0, base[2] + (GOLD3[2] - 255) * f * 0.16))
        img.putpixel((x, y), (nr, ng, nb))

def quad_chain(start, segs):
    """Absolute point chain from an SVG 'M x y q dx1 dy1 dx2 dy2 ...' chain."""
    pts = [start]
    x, y = start
    for i in range(0, len(segs), 4):
        c = (x + segs[i], y + segs[i + 1])
        e = (x + segs[i + 2], y + segs[i + 3])
        pts += [c, e]
        x, y = e
    return pts

def dense(pts, steps=14):
    """Sample each quadratic (control midpoint convention) densely."""
    out = []
    for i in range(0, len(pts) - 2, 2):
        p0, pc, p2 = pts[i], pts[i + 1], pts[i + 2]
        for j in range(steps + 1):
            t = j / steps
            mt = 1 - t
            x = mt * mt * p0[0] + 2 * mt * t * pc[0] + t * t * p2[0]
            y = mt * mt * p0[1] + 2 * mt * t * pc[1] + t * t * p2[1]
            out.append((x, y))
    return out

# twig mark subpaths in the 48-unit grid, same control chains as the SVG mark
TWIG = [
    ([(24, 42), (24, 28), (24, 16), (24, 10), (27, 6)], SAGE, 2.2, False),
    (quad_chain((24, 34), [-8, -1, -12, -7, -1.6, -3, 0.4, -5.4, 4.8, 1.4, 9, 6.4, 2.4, 2.8, 2.6, 6]), SAGE, 2.0, True),
    (quad_chain((24, 24.5), [-6.4, -1, -9.6, -6.4, -1.4, -2.6, 0.4, -4.8, 4, 1.2, 7.4, 5.6, 1.8, 2.2, 1.8, 5.6]), (109, 128, 102), 1.8, True),
    (quad_chain((24, 15), [-4.6, -0.6, -6.8, -4.6, -1, -2, 0.2, -3.8, 3, 0.8, 5.4, 4, 1.4, 1.8, 1.2, 4.4]), (121, 138, 114), 1.6, True),
    (quad_chain((24, 30), [7, 0.4, 11, -4.4, 2.6, -3, 1.2, -6.8, -1.2, -3, -4.4, -3.2, -3.4, -0.2, -5.4, 2.4, -2, 2.6, -2.4, 6, -0.2, 3, 0, 6]), SAGE, 2.0, True),
    (quad_chain((29.2, 3.4), [4, -1.4, 6.4, 0.6, -2, 2.6, -5.8, 2]), (121, 138, 114), 1.5, False),
]

def draw_twig(cx, top, s):
    """Map the 48x44 unit grid so unit-x maps around cx and unit-y 0 sits at top."""
    def m(x, y):
        return (cx + (x - 24) * s, top + y * s)
    for chain, col, lw, close in TWIG:
        dpts = [m(x, y) for x, y in dense(chain)]
        if close:
            dpts = dpts + dpts[:2]
        dr.line(dpts, fill=col, width=max(3, int(lw * s)), joint="curve")
    # ash key seed + gold accent
    kx, ky = m(27.4, 4.4)
    kr = 2.2 * s
    dr.ellipse([(kx - kr, ky - kr), (kx + kr, ky + kr)], fill=GOLD)

# mark centered above the wordmark
MARK_S = 3.15
draw_twig(W // 2, 58, MARK_S)

# wordmark
wm = "Ash & Oak Mercantile"
f_wm = SERIF(96)
wm_w = dr.textlength(wm, font=f_wm)
assert wm_w < W - 120, f"wordmark too wide: {wm_w}"
dr.text(((W - wm_w) // 2, 226), wm, font=f_wm, fill=INK)

# tagline italic
f_tg = SERIF(44, italic=True)
tg = "Well-chosen pieces for everyday life."
tg_w = dr.textlength(tg, font=f_tg)
assert tg_w < W - 140, f"tagline too wide: {tg_w}"
dr.text(((W - tg_w) // 2, 356), tg, font=f_tg, fill=SAGE_DK)

# gold small-caps subline with hand letter-spacing
f_sc = SANS(24)
sub = "WOMEN'S CLOTHING BOUTIQUE & GIFTS"
sp = 5.5
chars = list(sub)
total = sum(dr.textlength(c, font=f_sc) for c in chars) + sp * (len(chars) - 1)
assert total < W - 120, f"subline too wide: {total}"
x = (W - total) // 2
for c in chars:
    dr.text((x, 444), c, font=f_sc, fill=GOLD)
    x += dr.textlength(c, font=f_sc) + sp

# thin rule under the subline
rw = 190
dr.line([(W // 2 - rw, 500), (W // 2 + rw, 500)], fill=(176, 138, 79, 160), width=2)

# city line
f_ct = SERIF(34)
ct = "Brooklyn, Michigan · Irish Hills region"
ct_w = dr.textlength(ct, font=f_ct)
assert ct_w < W - 140, f"city line too wide: {ct_w}"
dr.text(((W - ct_w) // 2, 522), ct, font=f_ct, fill=INK2)

# bottom garland: gold hairline with three small sage leaves riding it
def garland_leaf(cx, cy, flip=False):
    chain = quad_chain((cx, cy), [-6, -6, -4, -13, 6, 2, 8, 10, 0.7, 2.9, -3.8, 3.3])
    if flip:
        chain = [(2 * cx - px, py) for px, py in quad_chain((cx, cy), [6, -6, 4, -13, -6, 2, -8, 10, -0.7, 2.9, 3.8, 3.3])]
    dpts = dense(chain, 12) + [(cx, cy)]
    dr.line(dpts, fill=SAGE, width=4, joint="curve")

base_pts = []
for i in range(61):
    t = i / 60
    x = 40 + t * (W - 80)
    y = 598 + -10 * (abs((t - 0.5)) * 2) ** 2 * (t * (1 - t) * 4) - 6 * (t * (1 - t) * 4)
    base_pts.append((x, y))
dr.line(base_pts, fill=(176, 138, 79), width=3, joint="curve")
garland_leaf(W // 2 - 150, 583, flip=True)
garland_leaf(W // 2, 578)
garland_leaf(W // 2 + 150, 583, flip=True)

img.save(OUT, "PNG", optimize=True)
print("wrote", OUT, img.size)
