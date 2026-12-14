# -*- coding: utf-8 -*-
"""个人主页生成器：保留左侧 ASCII 头像，只重排右侧文字。

用法：python tools/build_readme.py
改了下面 ROWS 的内容就重跑一次，README 和两个主题的 SVG 一起更新。
"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HEADER = "yzs@shaseng"
KEYS_X = 400      # 键的起始横坐标
VALUE_X = 572     # 值的起始横坐标
FONT = ("JetBrains Mono,ui-monospace,SFMono-Regular,'SF Mono',Menlo,"
        "Consolas,'Liberation Mono',monospace")

# 字符串是分组标题；("键", "值") 是内容行；("", "值") 是上一行值的续行
ROWS = [
    ("User", "杨志胜 · 志五"),
    ("OS", "Windows 11"),
    ("Uptime", "21 years"),
    ("Host", "Wuhan · 华中农业大学"),
    ("Kernel", "Product & Software Engineer,"),
    ("", "Campus Builder"),
    ("IDE / Agent", "VS Code, Claude Code, 豆包"),
    "- Languages",
    ("Languages.Programming", "TypeScript / Python / Rust"),
    ("Languages.Real", "中文 / English"),
    "- Focus",
    ("Focus.App", "Desktop, Mini Program, Android"),
    ("Focus.Automation", "Script, RPA, AI Agent"),
    ("Focus.Web", "Website"),
    ("Focus.Cloud", "Aliyun, Tencent, GitHub Actions"),
    ("Style", "AI Native / Vibe Coding"),
    "- Contact",
    ("Portfolio", "uucampus.site | aijiayouzhan.com"),
    "- GitHub Stats",
    ("Repos", "13 public"),
    ("Contributions", "153"),
    ("Followers", "0"),
    ("Since", "Nov 2025"),
    ("Watching", "《夺宝幸运星》"),
]

PALETTES = {
    "light": {"accent": "#D4381F", "muted": "#8c8177", "value": "#24292f", "rule": "#cfc7bd"},
    "dark": {"accent": "#FF7A5C", "muted": "#7d8590", "value": "#e6edf3", "rule": "#30363d"},
}

WIDTH = 880


def escape(text):
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def text_group(palette):
    lines = [f'<g font-family="{FONT}" font-size="13" xml:space="preserve">']
    lines.append(f'<text x="{KEYS_X}" y="24" fill="{palette["accent"]}">{HEADER}</text>')
    lines.append(f'<line x1="{KEYS_X}" y1="34" x2="862" y2="34" stroke="{palette["rule"]}" '
                 'stroke-width="1.2" stroke-dasharray="3 5"/>')
    y = 52
    for row in ROWS:
        if isinstance(row, str):
            y += 20
            lines.append(f'<text x="{KEYS_X}" y="{y}" fill="{palette["muted"]}">{escape(row)}</text>')
            y += 16
            continue
        key, value = row
        if key:
            lines.append(f'<text x="{KEYS_X}" y="{y}" fill="{palette["accent"]}">{escape(key)}:</text>')
        lines.append(f'<text x="{VALUE_X}" y="{y}" fill="{palette["value"]}">{escape(value)}</text>')
        y += 16
    lines.append("</g>")
    return "\n".join(lines), y


def rebuild(path, palette):
    """保留 <svg> 与第一组（ASCII 头像），只替换第二组文字。"""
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
    print("README + light_mode.svg + dark_mode.svg 已更新")


if __name__ == "__main__":
    main()