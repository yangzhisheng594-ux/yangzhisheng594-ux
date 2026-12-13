"""边缘线稿型 ASCII 头像：多参数对比，输出一张对比图。"""
import sys
from PIL import Image, ImageOps, ImageFilter, ImageDraw, ImageFont

SRC = r"D:\Pictures\本地保存\志五的头像.jpg"
FONT = r"C:\Windows\Fonts\consola.ttf"
RAMP = " .':-=+*#%@"


def art(cols, inset=10, keep_pct=0.32, ramp=RAMP):
    im = Image.open(SRC).convert("RGB")
    mask = im.convert("L").point(lambda p: 255 if p < 244 else 0)
    bb = mask.getbbox()
    if bb:
        im = im.crop((bb[0] + inset, bb[1] + inset, bb[2] - inset, bb[3] - inset))
    g = ImageOps.autocontrast(ImageOps.grayscale(im), cutoff=1).filter(ImageFilter.SMOOTH)
    g = g.filter(ImageFilter.FIND_EDGES)
    rows = max(1, int(cols * g.height / g.width / 2.15))
    sm = ImageOps.autocontrast(g.resize((cols, rows), Image.LANCZOS), cutoff=2)
    flat = list(sm.get_flattened_data()) if hasattr(sm, "get_flattened_data") else list(sm.getdata())
    vals = sorted(flat, reverse=True)
    thr = vals[max(0, int(len(vals) * keep_pct) - 1)]
    lines = []
    for y in range(sm.height):
        lines.append("".join(
            " " if sm.getpixel((x, y)) < thr else ramp[min(len(ramp) - 1, int(sm.getpixel((x, y)) / 256 * len(ramp)))]
            for x in range(sm.width)
        ).rstrip())
    return [l for l in lines if l.strip()]


def render(lines, size=12):
    font = ImageFont.truetype(FONT, size)
    lh = size + 1
    w = int(font.getlength("M") * max(len(l) for l in lines)) + 16
    img = Image.new("RGB", (w, lh * len(lines) + 12), (251, 248, 243))
    d = ImageDraw.Draw(img)
    for i, line in enumerate(lines):
        d.text((8, 6 + i * lh), line, font=font, fill=(60, 52, 46))
    return img


if __name__ == "__main__":
    specs = [("A 68col keep32", 68, 10, 0.32), ("B 72col keep28", 72, 10, 0.28), ("C 64col keep40", 64, 12, 0.40)]
    imgs = []
    for name, cols, inset, keep in specs:
        a = art(cols, inset, keep)
        print(name, "rows", len(a))
        imgs.append((name, render(a)))
    pad = 14
    W = sum(i.width for _, i in imgs) + pad * (len(imgs) + 1)
    H = max(i.height for _, i in imgs) + 34
    canvas = Image.new("RGB", (W, H), (240, 236, 230))
    d = ImageDraw.Draw(canvas)
    x = pad
    f = ImageFont.truetype(FONT, 13)
    for name, i in imgs:
        d.text((x, 8), name, font=f, fill=(90, 80, 70))
        canvas.paste(i, (x, 28))
        x += i.width + pad
    out = sys.argv[1] + "/compare.png"
    canvas.save(out)
    print("saved", out, canvas.size)
