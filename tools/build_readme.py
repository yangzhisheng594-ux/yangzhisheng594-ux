"""生成 neofetch 风格 README，并渲染一张本地预览（仅用于自查排版）。"""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT = r"C:\Windows\Fonts\consola.ttf"
SANS = r"C:\Windows\Fonts\msyh.ttc"
COL = 22  # 值开始的列

ROWS = [
    ("OS", "Windows 11 · Web"),
    ("Host", "武汉 · 华中农业大学"),
    ("Kernel", "水产 24 级 · 在读"),
    ("Uptime", "21 年"),
    ("IDE", "VS Code · Claude Code"),
    None,
    ("Languages", "TypeScript · Python · Vue"),
    ("Stack.Web", "Vue3 · Node.js · 微信小程序"),
    ("Stack.Data", "MySQL · SQLite"),
    ("Stack.Cloud", "GitHub Actions · 阿里云"),
    None,
    ("Watching", "《夺宝幸运星》"),
    None,
    ("GitHub", "yangzhisheng594-ux"),
    ("Contributions", "153"),
    ("Repos", "13 public"),
    ("Followers", "0"),
    ("Since", "Nov 2025"),
]


def block():
    lines = ["yzs@shaseng", "-" * 46]
    for row in ROWS:
        if row is None:
            lines.append("")
            continue
        k, v = row
        dots = "." * max(2, COL - len(k) - 3)
        lines.append(f"{k}: {dots} {v}")
    return lines


if __name__ == "__main__":
    info = block()

    readme = f"""<table border="0">
<tr>
<td width="250" valign="top">

<img src="assets/avatar.jpg" width="215" alt="沙僧" />

<br/><br/>

**杨志胜**<br/>
<sub>志五 · 华中农业大学 · 水产 24 级</sub>

<br/>

<sub>水产在读，业余时间全给了命令行。</sub>

</td>
<td valign="top">

<pre>
{chr(10).join(info)}
</pre>

</td>
</tr>
</table>
"""
    with open(os.path.join(ROOT, "README.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write(readme)

    # ---- 本地预览：按 GitHub 宽度 880px 近似排版 ----
    W, PAD = 880, 18
    fcode = ImageFont.truetype(FONT, 12)
    fname = ImageFont.truetype(SANS, 17)
    fsub = ImageFont.truetype(SANS, 12)
    lh = 16
    avatar = Image.open(os.path.join(ROOT, "assets", "avatar.jpg")).resize((215, 215), Image.LANCZOS)
    left_w = 250
    right_h = lh * len(info)
    H = max(215 + 120, right_h) + PAD * 2
    card = Image.new("RGB", (W, H), (255, 255, 255))
    d = ImageDraw.Draw(card)
    d.rounded_rectangle([0, 0, W - 1, H - 1], 6, outline=(221, 217, 214))
    card.paste(avatar, (PAD, PAD))
    y = PAD + 215 + 14
    d.text((PAD, y), "杨志胜", font=fname, fill=(31, 35, 40))
    y += 26
    d.text((PAD, y), "志五 · 华中农业大学 · 水产 24 级", font=fsub, fill=(87, 96, 106))
    y += 20
    d.text((PAD, y), "水产在读，业余时间全给了命令行。", font=fsub, fill=(87, 96, 106))
    x = PAD + left_w
    for i, line in enumerate(info):
        d.text((x, PAD + i * lh), line, font=fcode, fill=(36, 41, 47))
    card.save(os.path.join(ROOT, "tools", "preview.png"))
    print("\n".join(info))
    print("preview saved")
