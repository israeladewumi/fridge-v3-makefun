"""Compose entry.png: 'Cool as a Cucumber'.

A huge cucumber takes a 3 a.m. ice-bath spa inside the fridge: reclining
in a metal tub mounded with ice cubes, cucumber slices over its own eyes,
cold mist curling up, clock at 3:00, warm bulb glow against the cold.
Rendered at 2048x2048 with PIL and downscaled to 1024x1024.
No external assets; deterministic (fixed seed).
"""

import math
import random

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

S = 2
W = 1024 * S
rng = random.Random(1705)


def sc(v):
    return int(round(v * S))


def box(x0, y0, x1, y1):
    return [sc(x0), sc(y0), sc(x1), sc(y1)]


def vgrad(w, h, top, bottom):
    t = np.linspace(0, 1, h)[:, None, None]
    arr = (np.array(top)[None, None, :] * (1 - t)
           + np.array(bottom)[None, None, :] * t)
    arr = np.repeat(arr, w, axis=1).astype(np.uint8)
    return Image.fromarray(arr, "RGB").convert("RGBA")


def paste_rot(base, layer, center, angle):
    rot = layer.rotate(angle, expand=True, resample=Image.BICUBIC)
    base.alpha_composite(rot, (int(sc(center[0]) - rot.width / 2),
                               int(sc(center[1]) - rot.height / 2)))


# ---------------------------------------------------------------- background
img = vgrad(W, W, (16, 42, 66), (7, 18, 34))
d = ImageDraw.Draw(img, "RGBA")

# fridge walls: side panels + inner frame
for x0, x1, a in [(0, 46, 90), (978, 1024, 90)]:
    d.rectangle(box(x0, 0, x1, 1024), fill=(120, 180, 220, a))
d.rounded_rectangle(box(26, 26, 998, 998), radius=sc(36),
                    outline=(140, 195, 235, 160), width=sc(5))

# top shelf with soft sleeping jars (background, kept muted)
shelf_y = 252
jar_specs = [(300, 128, 86, 124, (52, 84, 112)), (408, 152, 70, 100, (64, 96, 118)),
             (560, 118, 96, 134, (48, 78, 108)), (678, 158, 66, 94, (70, 102, 122))]
for x, y, w, h, col in jar_specs:
    d.rounded_rectangle(box(x, y, x + w, y + h), radius=sc(14), fill=col + (255,))
    d.rounded_rectangle(box(x - 4, y - 16, x + w + 4, y), radius=sc(6),
                        fill=(col[0] + 26, col[1] + 30, col[2] + 30, 255))
    ey = y + h * 0.45
    for ex in (x + w * 0.32, x + w * 0.68):
        d.arc(box(ex - 11, ey - 8, ex + 11, ey + 10), 15, 165,
              fill=(16, 30, 46, 220), width=sc(4))
d.rectangle(box(56, shelf_y, 968, shelf_y + 14), fill=(150, 195, 228, 255))
d.rectangle(box(56, shelf_y + 14, 968, shelf_y + 22), fill=(70, 110, 150, 255))

# clock at 3:00, top left
cx, cy, r = 150, 148, 74
glow = Image.new("RGBA", (W, W), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.ellipse(box(cx - r - 30, cy - r - 30, cx + r + 30, cy + r + 30),
           fill=(255, 230, 170, 60))
img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(sc(28))))
d = ImageDraw.Draw(img, "RGBA")
d.ellipse(box(cx - r, cy - r, cx + r, cy + r), fill=(252, 246, 226, 255),
          outline=(20, 36, 54, 255), width=sc(7))
for ang in range(0, 360, 30):
    a = math.radians(ang)
    x1, y1 = cx + (r - 16) * math.sin(a), cy - (r - 16) * math.cos(a)
    x2, y2 = cx + (r - 6) * math.sin(a), cy - (r - 6) * math.cos(a)
    d.line([sc(x1), sc(y1), sc(x2), sc(y2)], fill=(30, 48, 68, 255), width=sc(5))
d.line([sc(cx), sc(cy), sc(cx), sc(cy - r + 24)], fill=(24, 40, 60, 255), width=sc(9))
d.line([sc(cx), sc(cy), sc(cx + r - 30), sc(cy)], fill=(24, 40, 60, 255), width=sc(11))
d.ellipse(box(cx - 9, cy - 9, cx + 9, cy + 9), fill=(216, 64, 64, 255))

# warm bulb, top right, with light cone
bx, by = 892, 104
cone = Image.new("RGBA", (W, W), (0, 0, 0, 0))
cd = ImageDraw.Draw(cone)
cd.polygon([(sc(bx), sc(by + 30)), (sc(430), sc(760)), (sc(980), sc(760))],
           fill=(255, 214, 130, 34))
img.alpha_composite(cone.filter(ImageFilter.GaussianBlur(sc(36))))
glow = Image.new("RGBA", (W, W), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.ellipse(box(bx - 110, by - 110, bx + 110, by + 110), fill=(255, 214, 130, 110))
img.alpha_composite(glow.filter(ImageFilter.GaussianBlur(sc(42))))
d = ImageDraw.Draw(img, "RGBA")
d.rectangle(box(bx - 17, by - 62, bx + 17, by - 30), fill=(96, 118, 140, 255))
d.ellipse(box(bx - 42, by - 42, bx + 42, by + 42), fill=(255, 226, 150, 255),
          outline=(150, 110, 40, 255), width=sc(4))
d.ellipse(box(bx - 24, by - 30, bx + 2, by - 4), fill=(255, 248, 214, 255))

# ---------------------------------------------------------------- tub back
tub_cx, rim_y = 512, 618
# floor shelf + shadow
d.rectangle(box(40, 906, 984, 922), fill=(140, 188, 224, 255))
d.rectangle(box(40, 922, 984, 936), fill=(64, 102, 142, 255))
shadow = Image.new("RGBA", (W, W), (0, 0, 0, 0))
sd = ImageDraw.Draw(shadow)
sd.ellipse(box(110, 862, 914, 946), fill=(0, 0, 0, 150))
img.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(sc(20))))
d = ImageDraw.Draw(img, "RGBA")

# back rim ellipse (inside of tub)
d.ellipse(box(96, rim_y - 92, 928, rim_y + 92), fill=(38, 74, 104, 255),
          outline=(190, 220, 242, 255), width=sc(7))
d.ellipse(box(126, rim_y - 72, 898, rim_y + 72), fill=(24, 56, 84, 255))

# ---------------------------------------------------------------- cucumber
# drawn horizontal on its own layer, then rotated so the head (left) rises
cw, ch = 820, 300
cuke = Image.new("RGBA", (sc(cw), sc(ch)), (0, 0, 0, 0))
body_grad = vgrad(sc(cw), sc(ch), (74, 176, 84), (22, 104, 52))
mask = Image.new("L", (sc(cw), sc(ch)), 0)
md = ImageDraw.Draw(mask)
md.rounded_rectangle([sc(14), sc(38), sc(cw - 14), sc(ch - 38)],
                     radius=sc(112), fill=255)
cuke.paste(body_grad, (0, 0), mask)
cd2 = ImageDraw.Draw(cuke, "RGBA")
# longitudinal pale stripes, clipped by re-applying mask alpha
stripes = Image.new("RGBA", cuke.size, (0, 0, 0, 0))
std = ImageDraw.Draw(stripes)
for i, yy in enumerate(range(66, ch - 50, 34)):
    wob = [sc(x) for x in range(30, cw - 20, 40)]
    pts = []
    for x in range(30, cw - 20, 40):
        pts.append((sc(x), sc(yy + 7 * math.sin(x / 130.0 + i))))
    std.line(pts, fill=(168, 226, 140, 120), width=sc(11))
stripes.putalpha(Image.composite(stripes.split()[3],
                                 Image.new("L", cuke.size, 0), mask))
cuke.alpha_composite(stripes)
cd2 = ImageDraw.Draw(cuke, "RGBA")
# top highlight + outline
cd2.arc([sc(40), sc(46), sc(cw - 40), sc(ch - 60)], 185, 335,
        fill=(220, 255, 205, 190), width=sc(15))
cd2.rounded_rectangle([sc(14), sc(38), sc(cw - 14), sc(ch - 38)],
                      radius=sc(112), outline=(10, 62, 34, 255), width=sc(8))
# stem at head end
cd2.line([sc(30), sc(120), sc(2), sc(84)], fill=(18, 92, 46, 255), width=sc(17))
cd2.ellipse([sc(-2), sc(70), sc(26), sc(98)], fill=(28, 122, 58, 255),
            outline=(10, 62, 34, 255), width=sc(4))

# face: cucumber slices over the eyes (spa recursion), serene smile
def slice_disc(draw, cx_, cy_, r_):
    draw.ellipse([sc(cx_ - r_), sc(cy_ - r_), sc(cx_ + r_), sc(cy_ + r_)],
                 fill=(196, 240, 170, 255), outline=(16, 96, 48, 255), width=sc(10))
    draw.ellipse([sc(cx_ - r_ * 0.72), sc(cy_ - r_ * 0.72),
                  sc(cx_ + r_ * 0.72), sc(cy_ + r_ * 0.72)],
                 outline=(120, 200, 110, 255), width=sc(5))
    for ang in range(0, 360, 45):
        a = math.radians(ang + 20)
        sx, sy = cx_ + r_ * 0.45 * math.cos(a), cy_ + r_ * 0.45 * math.sin(a)
        draw.ellipse([sc(sx - 8), sc(sy - 13), sc(sx + 8), sc(sy + 13)],
                     fill=(240, 252, 214, 255), outline=(120, 200, 110, 255),
                     width=sc(3))


slice_disc(cd2, 162, 112, 62)
slice_disc(cd2, 304, 112, 62)
# rosy cheeks + contented smile
for chx in (128, 348):
    cd2.ellipse([sc(chx - 30), sc(176), sc(chx + 30), sc(212)],
                fill=(255, 138, 150, 170))
cd2.arc([sc(188), sc(158), sc(290), sc(240)], 15, 165,
        fill=(10, 54, 30, 255), width=sc(11))

paste_rot(img, cuke, (505, 476), -8)
d = ImageDraw.Draw(img, "RGBA")


# ---------------------------------------------------------------- ice mound
def ice_cube(cx_, cy_, size, angle):
    layer = Image.new("RGBA", (sc(size * 2), sc(size * 2)), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer, "RGBA")
    m = size * 0.52
    ld.rounded_rectangle([sc(m), sc(m), sc(size * 2 - m), sc(size * 2 - m)],
                         radius=sc(size * 0.2), fill=(196, 232, 252, 242),
                         outline=(120, 190, 232, 255), width=sc(5))
    ld.polygon([(sc(m + 8), sc(m + 8)), (sc(size * 1.15), sc(m + 8)),
                (sc(m + 8), sc(size * 1.15))], fill=(255, 255, 255, 190))
    ld.line([sc(size * 0.72), sc(size * 1.3), sc(size * 1.32), sc(size * 0.78)],
            fill=(140, 205, 242, 200), width=sc(6))
    paste_rot(img, layer, (cx_, cy_), angle)


for i in range(40):
    x = rng.uniform(150, 880)
    # mound profile: higher at the ends, dipping where the body lies
    base = 634 - 46 * math.exp(-((x - 210) / 190) ** 2) \
        - 40 * math.exp(-((x - 820) / 170) ** 2) + rng.uniform(-14, 20)
    ice_cube(x, base, rng.uniform(54, 88), rng.uniform(-32, 32))
d = ImageDraw.Draw(img, "RGBA")

# feet poking out of the ice, right end, toes wiggling
for fx, fy, ang in [(798, 548, -14), (866, 572, 12)]:
    foot = Image.new("RGBA", (sc(150), sc(190)), (0, 0, 0, 0))
    fd = ImageDraw.Draw(foot, "RGBA")
    fd.rounded_rectangle([sc(52), sc(58), sc(98), sc(186)], radius=sc(22),
                         fill=(52, 156, 76, 255), outline=(10, 62, 34, 255),
                         width=sc(6))
    fd.ellipse([sc(34), sc(18), sc(116), sc(88)], fill=(196, 240, 170, 255),
               outline=(10, 62, 34, 255), width=sc(6))
    for tx in (50, 75, 100):
        fd.ellipse([sc(tx - 11), sc(4), sc(tx + 11), sc(30)],
                   fill=(140, 220, 130, 255), outline=(10, 62, 34, 255), width=sc(4))
    paste_rot(img, foot, (fx, fy), ang)
d = ImageDraw.Draw(img, "RGBA")

# ---------------------------------------------------------------- tub front
front_mask = Image.new("L", (W, W), 0)
fmd = ImageDraw.Draw(front_mask)
fmd.polygon([(sc(96), sc(rim_y)), (sc(928), sc(rim_y)),
             (sc(856), sc(884)), (sc(168), sc(884))], fill=255)
# round the bottom corners by cutting with background-coloured circles later
tub_grad = vgrad(W, W, (168, 205, 230), (74, 118, 156))
img.paste(tub_grad, (0, 0), front_mask)
d = ImageDraw.Draw(img, "RGBA")
# vertical sheen bands + panel lines
for x, wdt, a in [(250, 90, 70), (470, 46, 46), (700, 70, 56)]:
    band = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    bd = ImageDraw.Draw(band)
    bd.polygon([(sc(x), sc(rim_y)), (sc(x + wdt), sc(rim_y)),
                (sc(x + wdt - 26), sc(884)), (sc(x - 26), sc(884))],
               fill=(255, 255, 255, a))
    band.putalpha(Image.composite(band.split()[3],
                                  Image.new("L", (W, W), 0), front_mask))
    img.alpha_composite(band.filter(ImageFilter.GaussianBlur(sc(14))))
d = ImageDraw.Draw(img, "RGBA")
for x in (330, 512, 694):
    d.line([sc(x), sc(rim_y + 26), sc(x - 14), sc(862)],
           fill=(52, 92, 128, 170), width=sc(6))
# rim front lip
d.arc(box(96, rim_y - 92, 928, rim_y + 92), 0, 180,
      fill=(214, 238, 252, 255), width=sc(16))
d.line([sc(96), sc(rim_y), sc(168), sc(884)], fill=(44, 84, 120, 255), width=sc(8))
d.line([sc(928), sc(rim_y), sc(856), sc(884)], fill=(44, 84, 120, 255), width=sc(8))
d.line([sc(168), sc(884), sc(856), sc(884)], fill=(44, 84, 120, 255), width=sc(8))
# rivets + handles
for x in range(210, 830, 88):
    d.ellipse(box(x - 8, rim_y + 44, x + 8, rim_y + 60), fill=(70, 112, 150, 255),
              outline=(220, 242, 255, 200), width=sc(3))
for hx in (70, 954):
    d.arc(box(hx - 42, rim_y + 30, hx + 42, rim_y + 130), 90, 270 if hx < 512 else 90,
          fill=(120, 168, 205, 255), width=sc(13))

# lemon half with straw, resting on the rim beside the hand
lx, ly = 196, 656
d.pieslice(box(lx - 62, ly - 62, lx + 62, ly + 62), 0, 180,
           fill=(250, 214, 64, 255), outline=(176, 132, 16, 255), width=sc(6))
d.pieslice(box(lx - 48, ly - 48, lx + 48, ly + 48), 0, 180, fill=(253, 240, 150, 255))
for ang in (25, 65, 105, 145):
    a = math.radians(ang)
    d.line([sc(lx), sc(ly), sc(lx + 46 * math.cos(a)), sc(ly + 46 * math.sin(a))],
           fill=(240, 200, 70, 255), width=sc(5))
d.line([sc(lx + 6), sc(ly - 6), sc(lx + 40), sc(ly - 78)],
       fill=(232, 84, 104, 255), width=sc(15))
d.line([sc(lx + 40), sc(ly - 78), sc(lx + 74), sc(ly - 90)],
       fill=(232, 84, 104, 255), width=sc(15))


# ---------------------------------------------------------------- cold mist
mist = Image.new("RGBA", (W, W), (0, 0, 0, 0))
md2 = ImageDraw.Draw(mist)
for _ in range(26):
    x, y = rng.uniform(140, 900), rng.uniform(430, 660)
    rx, ry = rng.uniform(60, 150), rng.uniform(16, 34)
    md2.ellipse(box(x - rx, y - ry, x + rx, y + ry), fill=(225, 244, 255, 34))
img.alpha_composite(mist.filter(ImageFilter.GaussianBlur(sc(16))))
d = ImageDraw.Draw(img, "RGBA")

# sparkles on the ice
for _ in range(10):
    x, y, r = rng.uniform(170, 870), rng.uniform(540, 660), rng.uniform(6, 11)
    d.line([sc(x - r), sc(y), sc(x + r), sc(y)], fill=(255, 255, 255, 220), width=sc(4))
    d.line([sc(x), sc(y - r), sc(x), sc(y + r)], fill=(255, 255, 255, 220), width=sc(4))

# vignette
vig = Image.new("L", (W, W), 0)
vd = ImageDraw.Draw(vig)
vd.ellipse(box(-260, -260, 1284, 1284), fill=255)
vig = vig.filter(ImageFilter.GaussianBlur(sc(150)))
dark = Image.new("RGBA", (W, W), (2, 8, 18, 255))
img = Image.composite(img, dark, vig)

out = img.convert("RGB").resize((1024, 1024), Image.LANCZOS)
out.save("entry.png", optimize=True)
print("entry.png written")
