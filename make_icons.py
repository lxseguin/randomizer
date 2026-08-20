"""Generate app icons: a colorful rounded gradient tile with white dice pips."""
import os, math
from PIL import Image, ImageDraw

os.makedirs("icons", exist_ok=True)

def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))

def gradient(size):
    # diagonal pink -> purple -> blue
    c1, c2, c3 = (255, 110, 196), (120, 115, 245), (77, 138, 240)
    img = Image.new("RGB", (size, size))
    px = img.load()
    for y in range(size):
        for x in range(size):
            t = (x + y) / (2 * size)
            if t < 0.5:
                px[x, y] = lerp(c1, c2, t * 2)
            else:
                px[x, y] = lerp(c2, c3, (t - 0.5) * 2)
    return img

def rounded_mask(size, radius):
    m = Image.new("L", (size, size), 0)
    d = ImageDraw.Draw(m)
    d.rounded_rectangle([0, 0, size - 1, size - 1], radius=radius, fill=255)
    return m

def draw_dice(img, size, inset_ratio=0.20):
    d = ImageDraw.Draw(img)
    inset = int(size * inset_ratio)
    box = [inset, inset, size - inset, size - inset]
    face = size - 2 * inset
    # white rounded dice face
    d.rounded_rectangle(box, radius=int(face * 0.22), fill=(255, 255, 255))
    # 5 pips (dice showing 5)
    r = int(face * 0.085)
    cx0, cy0 = inset, inset
    def pip(fx, fy):
        x = cx0 + int(face * fx)
        y = cy0 + int(face * fy)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(120, 115, 245))
    for fx, fy in [(0.28, 0.28), (0.72, 0.28), (0.5, 0.5), (0.28, 0.72), (0.72, 0.72)]:
        pip(fx, fy)

def make(size, radius_ratio, maskable=False, name=None):
    base = gradient(size)
    draw_dice(base, size, inset_ratio=0.28 if maskable else 0.20)
    if maskable:
        # keep full-bleed square (safe zone handled by inset above)
        out = base
    else:
        radius = int(size * radius_ratio)
        mask = rounded_mask(size, radius)
        out = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        out.paste(base, (0, 0), mask)
    out.save(os.path.join("icons", name))
    print("wrote icons/" + name)

# iOS home-screen icon (Apple applies its own rounding -> use square-ish)
make(180, 0.0, maskable=True, name="icon-180.png")
make(192, 0.22, name="icon-192.png")
make(512, 0.22, name="icon-512.png")
make(512, 0.0, maskable=True, name="icon-512-maskable.png")
print("done")
