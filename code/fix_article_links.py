# 【功能描述】修复 Markdown 文章中的相对路径与无效锚点链接
# 【输入】article 目录下的 .md 文件
# 【输出】链接可点击的 Markdown（相对路径转绝对 URL）

import re
from pathlib import Path

CURSOR_BASE = "https://cursor.com"
ARTICLE_ROOT = Path(__file__).resolve().parent.parent / "article"

# 原站交互组件锚点，本地 Markdown 无对应目标，降级为纯文本
DEMO_ANCHOR_PREFIXES = (
    "trigram-decomposition",
    "build-all",
    "suffix-demo",
)


def normalize_link_url(url: str) -> str | None:
    """将相对 URL 转为绝对 URL；无效链接返回 None。"""
    url = url.strip()
    if not url or url == "#":
        return None

    if url.startswith("#"):
        fragment = url[1:]
        if any(fragment.startswith(p) for p in DEMO_ANCHOR_PREFIXES):
            return None
        # 页内脚注锚点保留
        if re.match(r"fn(-ref)?-\d+$", fragment):
            return url
        # 其他无目标的 # 锚点（如 #composer-25）降级
        if ":" not in fragment and "/" not in fragment:
            return url
        return None

    if url.startswith("/"):
        url = url.replace("/cn/blog/topic/%E7%A0%94%E7%A9%B6", "/cn/blog/topic/research")
        url = url.replace("/cn/blog/topic/研究", "/cn/blog/topic/research")
        return CURSOR_BASE + url

    if url.startswith("www."):
        return "https://" + url

    return url


def inject_footnote_anchors(md: str) -> str:
    """为脚注注入 HTML 锚点，使 [1](#fn-1) 与 [↩](#fnref-1) 可跳转。"""
    footnote_nums = set(re.findall(r"\]\(#fn-(\d+)\)", md))
    footnote_nums.update(re.findall(r"\]\(#fnref-(\d+)\)", md))

    for num in sorted(footnote_nums, key=int):
        fn_anchor = f'<a id="fn-{num}"></a>'
        if fn_anchor not in md:
            md = re.sub(
                rf"(?m)^({num})\.\s+",
                rf'{fn_anchor}\n\1. ',
                md,
                count=1,
            )

        fnref_anchor = f'<a id="fnref-{num}"></a>'
        if fnref_anchor not in md:
            md = md.replace(
                f"[{num}](#fn-{num})",
                f"{fnref_anchor}[{num}](#fn-{num})",
                1,
            )

    return md


def normalize_markdown_links(md: str) -> str:
    def repl(match: re.Match[str]) -> str:
        text = match.group(1)
        raw_url = match.group(2)
        url = normalize_link_url(raw_url)
        if url is None:
            return text
        return f"[{text}]({url})"

    md = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", repl, md)
    md = inject_footnote_anchors(md)
    return md


def fix_file(path: Path) -> bool:
    original = path.read_text(encoding="utf-8")
    fixed = normalize_markdown_links(original)
    if fixed != original:
        path.write_text(fixed, encoding="utf-8")
        return True
    return False


def fix_all(root: Path | None = None) -> int:
    root = root or ARTICLE_ROOT
    count = 0
    for path in sorted(root.rglob("*.md")):
        if fix_file(path):
            count += 1
            print(f"已修复: {path.relative_to(root.parent)}")
    return count


if __name__ == "__main__":
    n = fix_all()
    print(f"\n共修复 {n} 个文件")
