# -*- coding: utf-8 -*-
"""个人主页生成器：保留 ASCII 头像与原有点线排版，只替换右侧文字内容。

用法：python tools/build_readme.py
"""
import os
import re
import unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEYS_X = 400
END_X = 806          # 数值右端
ADV = 7.8            # 13.5px 等宽字体的单字符宽度
FONT = ("JetBrains Mono,ui-monospace,SFMono-Regular,'SF Mono',Menlo,"
        "Consolas,'Liberation Mono',monospace")

# 字符串 = 分组标题；("键", "值") = 内容行
ROWS = [
    ("HEADER", "1562602410@qq.com"),
    ("OS", "Windows 11"),
    ("Uptime", "21 years"),
    ("Host", "Wuhan"),
    ("Kernel", "Product & Software Engineer, Campus Builder"),
    ("IDE / Agent", "VS Code, CC, Orca, 豆姐"),
    "- Languages",
    ("Languages.Programming", "Polylog (AI-assisted)"),
    ("Languages.Real", "中文 / English"),
    "- Focus",
    ("Focus.App", "Mobile App, Mini Program"),
    ("Focus.Automation", "Script, RPA"),
    ("Focus.Web", "Website"),
    ("Focus.Cloud", "Aliyun, GitHub Actions, Cloudflare"),
    ("Style", "Vibe Coding / Rage Coding"),
    "- Contact",
    ("Portfolio", "uucampus.site | aijiayouzhan.com"),
    "- GitHub Stats",
    ("Repos", "13 public"),
    ("Contributions", "153"),
    ("Followers", "0"),
    ("Since", "Nov 2025"),
]

PALETTES = {
    "light": {"accent": "#D4381F", "muted": "#8c8177", "value": "#24292f", "rule": "#cfc7bd"},
    "dark": {"accent": "#FF7A5C", "muted": "#7d8590", "value": "#e6edf3", "rule": "#30363d"},
}

WIDTH = 820


def escape(text):
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def wide(text):
    return sum(2 if unicodedata.east_asian_width(ch) in "WF" else 1 for ch in text)


def text_group(palette):
    lines = [f'<g font-family="{FONT}" font-size="13.5" xml:space="preserve">']
    y = 28
    for row in ROWS:
        if isinstance(row, str):
            label = f"- {row.lstrip('- ')}"
            y += 21
            lines.append(f'<text x="{KEYS_X}" y="{y}" fill="{palette["muted"]}">{escape(label)} </text>')
            start = KEYS_X + wide(label) * ADV + ADV
            lines.append(f'<text x="{start:.1f}" y="{y}" fill="{palette["rule"]}" '
                         f'textLength="{END_X - start:.1f}" lengthAdjust="spacingAndGlyphs">'
                         f'{"-" * 60}</text>')
            y += 21
            continue

        key, value = row
        value_width = wide(value) * ADV

        if key == "HEADER":
            lines.append(f'<text x="{KEYS_X}" y="{y}" fill="{palette["accent"]}">{escape(value)}</text>')
            start = KEYS_X + wide(value) * ADV + ADV
            lines.append(f'<text x="{start:.1f}" y="{y}" fill="{palette["rule"]}" '
                         f'textLength="{END_X - start:.1f}" lengthAdjust="spacingAndGlyphs">'
                         f'{"-" * 60}</text>')
            y += 21
            continue

        lines.append(f'<text x="{KEYS_X}" y="{y}" fill="{palette["accent"]}" '
                     f'textLength="{wide(key + ":") * ADV:.1f}" lengthAdjust="spacingAndGlyphs">'
                     f'{escape(key)}:</text>')
        start = KEYS_X + wide(key + ":") * ADV + ADV
        stop = END_X - value_width - ADV
        if stop > start:
            lines.append(f'<text x="{start:.1f}" y="{y}" fill="{palette["rule"]}" '
                         f'textLength="{stop - start:.1f}" lengthAdjust="spacingAndGlyphs">'
                         f'{"." * 70}</text>')
        lines.append(f'<text x="{END_X}" y="{y}" text-anchor="end" fill="{palette["value"]}" '
                     f'textLength="{value_width:.1f}" lengthAdjust="spacingAndGlyphs">'
                     f'{escape(value)}</text>')
        y += 21
    lines.append("</g>")
    return "\n".join(lines), y


def rebuild(path, palette):
    with open(path, encoding="utf-8") as handle:
        source = handle.read()
    art = source[: source.index("</g>") + len("</g>")]
    body, last_y = text_group(palette)
    height = last_y + 22
    art = re.sub(r'width="\d+" height="\d+" viewBox="0 0 \d+ \d+"',
                 f'width="{WIDTH}" height="{height}" viewBox="0 0 {WIDTH} {height}"',
                 art, count=1)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(f"{art}\n{body}\n</svg>\n")


def main():
    for mode, palette in PALETTES.items():
        rebuild(os.path.join(ROOT, f"{mode}_mode.svg"), palette)
    readme = (
        '<picture>\n'
        '  <source media="(prefers-color-scheme: dark)" srcset="dark_mode.svg">\n'
        '  <source media="(prefers-color-scheme: light)" srcset="light_mode.svg">\n'
        '  <img alt="杨志胜 · 志五" src="light_mode.svg">\n'
        '</picture>\n'
    )
    with open(os.path.join(ROOT, "README.md"), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(readme)
    print("已更新 README.md / light_mode.svg / dark_mode.svg")


if __name__ == "__main__":
    main()