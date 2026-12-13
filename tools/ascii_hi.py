"""高分辨率 + 强模糊降噪后的半调字符画，看能否读出沙僧轮廓。"""
import sys
from PIL import Image, ImageOps, ImageFilter, ImageDraw, ImageFont

SRC = r"D:\Pictures\本地保存\志五的头像.jpg"
FONT = r"C:\Windows\Fonts\consola.ttf"


def art(cols, blur=6, levels=5, ramp=" .:-=#", aspect=2.15):
    im = Image.open(SRC).convert("RGB")
    mask = im.convert("L").point(lambda p: 255 if p < 244 else 0)
    bb = mask.getbbox()
    if bb:
        im = im.crop((bb[0] + 8, bb[1] + 8, bb[2] - 8, bb[3] - 8))
    g = ImageOps.grayscale(im).filter(ImageFilter.GaussianBlur(blur))
    rows = max(1, int(cols * g.height / g.width / aspect))
    g = ImageOps.autocontrast(g.resize((cols, rows), Image.LANCZOS), cutoff=1)
    g = ImageOps.posterize(g, 2 + (levels.bit_length() - 1))  # 减少灰阶
    lines = []
    for y in range(g.height):
        s = ""
        for x in range(g.width):
            v = g.getpixel((x, y))
            i = min(len(ramp) - 1, int(v / 256 * len(ramp)))
            s += ramp[i]
        lines.append(s.rstrip())
    return [l for l in lines if l.strip()]


def render(lines, size=9):
    font = ImageFont.truetype(FONT, size)
    lh = size + 1
    w = int(font.getlength("M") * max(len(l) for l in lines)) + 12
    img = Image.new("RGB", (w, lh * len(lines) + 12), (251, 248, 243))
    d = ImageDraw.Draw(img)
    for i, line in enumerate(lines):
        d.text((6, 6 + i * lh), line, font=font, fill=(55, 48, 42))
    return img


if __name__ == "__main__":
    out = sys.argv[1]
    for cols, blur, lv in ((100, 8, 4), (120, 8, 5)):
        a = art(cols, blur, lv)
        print(cols, "rows", len(a), "maxlen", max(len(l) for l in a))
        render(a).save(f"{out}/hi_{cols}.png")
