"""生成 neofetch 风格的个人简介 README（纯文本，不依赖第三方库）。

用法：python tools/build_readme.py
改了内容重跑一次，再提交 README.md 即可。
"""
import os
import unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COL = 24  # 值开始的列
HEADER = "yzs@shaseng"
RULE = "-" * 54

# 分组：字符串是分组标题，列表是「键, 值」行
GROUPS = [
    [
        ("OS", "Windows 11"),
        ("Uptime", "21 years"),
        ("Host", "Wuhan · 华中农业大学"),
        ("Kernel", "Product & Software Engineer, Campus Builder"),
        ("IDE / Agent", "VS Code, Claude Code, 豆包"),
    ],
    "- Languages",
    [
        ("Languages.Programming", "TypeScript / Python / Rust"),
        ("Languages.Real", "中文 / English"),
    ],
    "- Focus",
    [
        ("Focus.App", "Desktop (Tauri), Mini Program, Android"),
        ("Focus.Automation", "Script, RPA, AI Agent"),
        ("Focus.Web", "Website"),
        ("Focus.Cloud", "Aliyun, Tencent Cloud, GitHub Actions"),
        ("Style", "AI Native / Vibe Coding"),
    ],
    "- Contact",
    [
        ("Portfolio", "uucampus.site | aijiayouzhan.com"),
    ],
    "- GitHub Stats",
    [
        ("Repos", "13 public"),
        ("Contributions", "153"),
        ("Followers", "0"),
        ("Since", "Nov 2025"),
    ],
]


def width(text):
    """终端宽度：中日韩全角字符算 2，其余算 1。"""
    return sum(2 if unicodedata.east_asian_width(ch) in "WF" else 1 for ch in text)


def pad(key, col=COL):
    return key + ":" + " " * max(2, col - width(key) - 1)


def block():
    lines = [HEADER, RULE]
    for group in GROUPS:
        if isinstance(group, str):
            lines.extend(["", group])
            continue
        lines.extend(pad(key) + value for key, value in group)
    return lines


def main():
    text = "\n".join(block())
    readme = f"<pre>\n{text}\n</pre>\n"
    with open(os.path.join(ROOT, "README.md"), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(readme)
    print(text)


if __name__ == "__main__":
    main()
