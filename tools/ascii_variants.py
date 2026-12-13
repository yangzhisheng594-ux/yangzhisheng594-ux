"""ASCII 头像多方案试验：亮度半调 / 边缘线稿 / 高分辨率半调。"""
import sys
from PIL import Image, ImageOps, ImageFilter, ImageDraw, ImageFont

SRC = r"D:\Pictures\本地保存\志五的头像.jpg"
OUT_DIR = sys.argv[1]
FONT = r"C:\Windows\Fonts\consola.ttf"
DENSE = "@%#*+=-:. "


def base(cols, aspect=2.15, contrast=1.0, blur=0.0):
    im = Image.open(SRC).convert("RGB")
    mask = im.convert("L").point(lambda p: 255 if p < 244 else 0)
    bb = mask.getbbox()
    if bb:
        im = im.crop(bb)
    g = ImageOps.autocontrast(ImageOps.grayscale(im), cutoff=2)
    if contrast != 1.0:
        g = g.point(lambda p: max(0, min(255, int(128 + (p - 128) * contrast))))
    if blur:
        g = g.filter(ImageFilter.GaussianBlur(blur))
    rows = max(1, int(cols * g.height / g.width / aspect))
    return g.resize((cols, rows), Image.LANCZOS)


def halftone(cols, contrast=1.0, blur=0.0, white_cut=244, ramp=DENSE):
    g = base(cols, contrast=contrast, blur=blur)
    out = []
    for y in range(g.height):
        row = ""
        for x in range(g.width):
            v = g.getpixel((x, y))
            row += " " if v >= white_cut else ramp[min(len(ramp) - 1, int(v / 256 * len(ramp)))]
        out.append(row.rstrip())
    return [l for l in out if l.strip()]


def edges(cols, keep_pct=0.45):
    im = Image.open(SRC).convert("RGB")
    mask = im.convert("L").point(lambda p: 255 if p < 244 else 0)
    bb = mask.getbbox()
    if bb:
        im = im.crop(bb)
    g = ImageOps.autocontrast(ImageOps.grayscale(im)).filter(ImageFilter.SMOOTH)
    g = g.filter(ImageFilter.FIND_EDGES)
    rows = max(1, int(cols * g.height / g.width / 2.15))
    sm = ImageOps.autocontrast(g.resize((cols, rows), Image.LANCZOS), cutoff=2)
    vals = sorted(sm.get_flattened_data() if hasattr(sm, "get_flattened_data") else list(sm.getdata()), reverse=True)
    thr = vals[max(0, int(len(vals) * keep_pct) - 1)]
    ramp = " .':-=+*#%@"
    out = []
    for y in range(sm.height):
        out.append("".join(
            " " if sm.getpixel((x, y)) < thr else ramp[min(len(ramp) - 1, int(sm.getpixel((x, y)) / 256 * len(ramp)))]
            for x in range(sm.width)
        ).rstrip())
    return [l for l in out if l.strip()]


def preview(lines, path, size=13, fg=(60, 52, 46)):
    font = ImageFont.truetype(FONT, size)
    cw = font.getlength("M")
    lh = size + 1
    w = int(cw * max(len(l) for l in lines)) + 20
    img = Image.new("RGB", (w, lh * len(lines) + 20), (251, 248, 243))
    d = ImageDraw.Draw(img)
    for i, line in enumerate(lines):
        d.text((10, 10 + i * lh), line, font=font, fill=fg)
    img.save(path)


if __name__ == "__main__":
    variants = {
        "edge_60": edges(60),
        "edge_80": edges(80),
        "half_80": halftone(80, contrast=1.25, blur=0.6),
        "half_60_c": halftone(60, contrast=1.35, blur=0.8, white_cut=238),
    }
    for name, art in variants.items():
        preview(art, f"{OUT_DIR}/{name}.png")
        print(f"{name}: rows={len(art)} maxlen={max(len(l) for l in art)}")
