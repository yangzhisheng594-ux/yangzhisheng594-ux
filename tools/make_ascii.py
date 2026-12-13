"""把头像转成 ASCII 字符画，并渲染预览图（用于人工确认像不像）。"""
import sys
from PIL import Image, ImageOps, ImageDraw, ImageFont

SRC = r"D:\Pictures\本地保存\志五的头像.jpg"
OUT_DIR = sys.argv[1] if len(sys.argv) > 1 else "."
FONT = r"C:\Windows\Fonts\consola.ttf"

# 由密到疏：暗处用密字符，亮处用稀疏字符
RAMP = "@%#*+=-:. "


def to_ascii(cols: int, aspect: float = 2.15, white_cut: int = 246) -> list[str]:
    im = Image.open(SRC).convert("RGB")
    # 去掉白边，让主体充满画面
    mask = im.convert("L").point(lambda p: 255 if p < 244 else 0)
    bbox = mask.getbbox()
    if bbox:
        im = im.crop(bbox)
    g = ImageOps.autocontrast(ImageOps.grayscale(im), cutoff=1)
    rows = max(1, int(cols * g.height / g.width / aspect))
    g = g.resize((cols, rows), Image.LANCZOS)

    lines = []
    for y in range(g.height):
        row = []
        for x in range(g.width):
            v = g.getpixel((x, y))
            if v >= white_cut:
                row.append(" ")
            else:
                idx = min(len(RAMP) - 1, int(v / 256 * len(RAMP)))
                row.append(RAMP[idx])
        lines.append("".join(row).rstrip())
    # 去掉顶部/底部全空行
    while lines and not lines[0].strip():
        lines.pop(0)
    while lines and not lines[-1].strip():
        lines.pop()
    return lines


def preview(lines: list[str], path: str, size: int = 14) -> None:
    font = ImageFont.truetype(FONT, size)
    cw = font.getlength("M")
    lh = size + 2
    w = int(cw * max(len(l) for l in lines)) + 20
    h = lh * len(lines) + 20
    img = Image.new("RGB", (w, h), (251, 248, 243))
    d = ImageDraw.Draw(img)
    for i, line in enumerate(lines):
        d.text((10, 10 + i * lh), line, font=font, fill=(74, 64, 56))
    img.save(path)


if __name__ == "__main__":
    for cols in (40, 46, 54, 64):
        art = to_ascii(cols)
        preview(art, f"{OUT_DIR}/ascii_{cols}.png")
        print(f"cols={cols} rows={len(art)} maxlen={max(len(l) for l in art)}")
