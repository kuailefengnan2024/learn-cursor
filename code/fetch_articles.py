# 【功能描述】抓取 Cursor 研究类博客文章并尽量完整还原为 Markdown
# 【输入】CURSOR_RESEARCH_URL、输出目录 ARTICLE_DIR
# 【输出】article/cursor-research/ 下的 Markdown 文件与 manifest.json

from fix_article_links import normalize_markdown_links
import html as html_lib
import json
import re
import time
import urllib.error
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

CURSOR_RESEARCH_URL = "https://cursor.com/cn/blog/topic/research"
ARTICLE_DIR = Path(__file__).resolve().parent.parent / "article" / "cursor-research"
USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) CursorResearchBot/2.0"
REQUEST_DELAY_SEC = 0.5

FALLBACK_SLUGS = [
    "fast-regex-search",
    "agent-sandboxing",
    "composer-1-5",
    "self-driving-codebases",
    "secure-codebase-indexing",
    "building-bugbot",
    "dynamic-context-discovery",
    "productivity",
    "semsearch",
    "composer",
    "shadow-workspace",
    "problems-2023",
    "composer-2-5",
    "composer-2",
    "composer-2-technical-report",
    "bootstrapping-composer-with-autoinstall",
    "real-time-rl-for-composer",
    "tab-rl",
    "cloud-agent-lessons",
    "continually-improving-agent-harness",
    "cloud-agents",
    "agent-computer-use",
]


def fetch(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return resp.read().decode("utf-8", errors="ignore")


def slug_from_url(url: str) -> str:
    return url.rstrip("/").split("/")[-1]


def extract_article_links(html: str) -> list[str]:
    patterns = [
        r'href="(/cn/blog/[a-z0-9-]+)"',
        r'href="(https://cursor\.com/cn/blog/[a-z0-9-]+)"',
    ]
    links: set[str] = set()
    for pattern in patterns:
        for match in re.findall(pattern, html):
            if "/topic/" in match:
                continue
            url = match if match.startswith("http") else f"https://cursor.com{match}"
            links.add(url)
    return sorted(links)


def extract_prose_html(page_html: str) -> str:
    patterns = [
        r'<div class="prose prose--block prose--blog[^"]*">(.*?)</div>\s*</div>\s*</article>',
        r'<div class="prose prose--block prose--blog[^"]*">(.*?)</div>\s*<div class="col-span-full',
        r'class="prose prose--block prose--blog[^"]*">(.*?)</div>\s*</div>\s*<aside',
    ]
    for pattern in patterns:
        match = re.search(pattern, page_html, re.I | re.S)
        if match:
            return match.group(1)
    return ""


def extract_meta(page_html: str, url: str) -> dict[str, str]:
    title_match = re.search(r"<title>([^<]+)</title>", page_html, re.I)
    title = title_match.group(1).strip() if title_match else slug_from_url(url)
    title = re.sub(r"\s*·\s*Cursor\s*$", "", title)

    date_match = re.search(r'"datePublished"\s*:\s*"([^"]+)"', page_html)
    author_match = re.search(r'"author"[^}]*"name"\s*:\s*"([^"]+)"', page_html)
    desc_match = re.search(r'"description"\s*:\s*"([^"]+)"', page_html)

    return {
        "title": html_lib.unescape(title),
        "date": date_match.group(1) if date_match else "",
        "author": author_match.group(1) if author_match else "",
        "description": html_lib.unescape(desc_match.group(1)) if desc_match else "",
        "url": url,
    }


class ProseToMarkdown(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.parts: list[str] = []
        self.list_stack: list[tuple[str, int]] = []
        self.in_pre = False
        self.in_code = False
        self.in_figure = False
        self.link_href = ""
        self.pre_buffer: list[str] = []
        self.skip_tags = {"script", "style", "svg", "button"}
        self.skip_depth = 0
        self.seen_img_alts: set[str] = set()

    def _append(self, text: str) -> None:
        if self.skip_depth or not text:
            return
        if self.in_pre:
            self.pre_buffer.append(text)
            return
        self.parts.append(text)

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr = {k: (v or "") for k, v in attrs}
        if tag in self.skip_tags:
            self.skip_depth += 1
            return
        if self.skip_depth:
            return

        if tag in {"h1", "h2", "h3", "h4", "h5", "h6"}:
            level = int(tag[1])
            self.parts.append("\n\n" + "#" * level + " ")
        elif tag == "p":
            self.parts.append("\n\n")
        elif tag == "br":
            self.parts.append("\n")
        elif tag == "hr":
            self.parts.append("\n\n---\n\n")
        elif tag == "strong" or tag == "b":
            self.parts.append("**")
        elif tag == "em" or tag == "i":
            self.parts.append("*")
        elif tag == "code" and not self.in_pre:
            self.in_code = True
            self.parts.append("`")
        elif tag == "pre":
            self.in_pre = True
            self.pre_buffer = []
            self.parts.append("\n\n```\n")
        elif tag == "blockquote":
            self.parts.append("\n\n> ")
        elif tag == "a":
            self.link_href = attr.get("href", "")
            self.parts.append("[")
        elif tag == "li":
            if self.list_stack:
                kind, index = self.list_stack[-1]
                prefix = f"{index}. " if kind == "ol" else "- "
                self.parts.append(f"\n{prefix}")
                if kind == "ol":
                    self.list_stack[-1] = (kind, index + 1)
            else:
                self.parts.append("\n- ")
        elif tag == "ul":
            self.list_stack.append(("ul", 0))
            self.parts.append("\n")
        elif tag == "ol":
            self.list_stack.append(("ol", 1))
            self.parts.append("\n")
        elif tag == "figure":
            self.in_figure = True
        elif tag == "img":
            alt = attr.get("alt", "").strip()
            src = attr.get("src", "")
            if alt and alt not in self.seen_img_alts:
                self.seen_img_alts.add(alt)
                if src.startswith("/"):
                    src = "https://cursor.com" + src
                self.parts.append(f"\n\n![{alt}]({src})\n\n")

    def handle_endtag(self, tag: str) -> None:
        if tag in self.skip_tags:
            self.skip_depth = max(0, self.skip_depth - 1)
            return
        if self.skip_depth:
            return

        if tag in {"h1", "h2", "h3", "h4", "h5", "h6"}:
            self.parts.append("\n")
        elif tag == "strong" or tag == "b":
            self.parts.append("**")
        elif tag == "em" or tag == "i":
            self.parts.append("*")
        elif tag == "code" and not self.in_pre:
            self.in_code = False
            self.parts.append("`")
        elif tag == "pre":
            self.in_pre = False
            self.parts.append("".join(self.pre_buffer))
            self.parts.append("\n```\n\n")
            self.pre_buffer = []
        elif tag == "a":
            href = self.link_href
            self.parts.append(f"]({href})" if href else "]")
            self.link_href = ""
        elif tag == "ul" or tag == "ol":
            if self.list_stack:
                self.list_stack.pop()
            self.parts.append("\n")
        elif tag == "figure":
            self.in_figure = False

    def handle_data(self, data: str) -> None:
        if self.skip_depth:
            return
        text = data
        if not self.in_pre and not self.in_code:
            text = re.sub(r"\s+", " ", text)
        self._append(text)

    def get_markdown(self) -> str:
        raw = "".join(self.parts)
        raw = re.sub(r"\n{3,}", "\n\n", raw)
        raw = re.sub(r" +\n", "\n", raw)
        return raw.strip()


def html_prose_to_markdown(prose_html: str) -> str:
    parser = ProseToMarkdown()
    parser.feed(prose_html)
    parser.close()
    md = parser.get_markdown()
    # 清理标题中的锚点占位符：## [#](#slug)标题 → ## 标题
    md = re.sub(r"^(#{1,6})\s*\[#\]\(#[^)]*\)\s*", r"\1 ", md, flags=re.M)
    return md


def page_to_markdown(page_html: str, url: str) -> str | None:
    prose = extract_prose_html(page_html)
    if not prose or len(prose) < 200:
        return None

    meta = extract_meta(page_html, url)
    body = html_prose_to_markdown(prose)
    if len(body) < 100:
        return None

    body = normalize_markdown_links(body)

    header = [f"# {meta['title']}", ""]
    header.append(f"> 来源: {meta['url']}")
    if meta["date"]:
        header.append(f"> 发布日期: {meta['date']}")
    if meta["author"]:
        header.append(f"> 作者: {meta['author']}")
    if meta["description"]:
        header.append(f"> 摘要: {meta['description']}")
    header.append("")

    return "\n".join(header) + "\n" + body + "\n"


def main() -> None:
    ARTICLE_DIR.mkdir(parents=True, exist_ok=True)

    print(f"抓取列表页: {CURSOR_RESEARCH_URL}")
    try:
        index_html = fetch(CURSOR_RESEARCH_URL)
        urls = extract_article_links(index_html)
    except urllib.error.URLError as exc:
        print(f"列表页抓取失败，使用兜底 slug: {exc}")
        urls = []

    for slug in FALLBACK_SLUGS:
        url = f"https://cursor.com/cn/blog/{slug}"
        if url not in urls:
            urls.append(url)
    urls = sorted(set(urls))

    manifest = {"source": CURSOR_RESEARCH_URL, "version": 2, "articles": []}

    for url in urls:
        slug = slug_from_url(url)
        out_path = ARTICLE_DIR / f"{slug}.md"
        print(f"下载: {url}")
        try:
            page_html = fetch(url)
            md = page_to_markdown(page_html, url)
            if not md:
                print(f"  跳过（未能提取正文）: {slug}")
                continue
            out_path.write_text(md, encoding="utf-8")
            manifest["articles"].append(
                {"slug": slug, "url": url, "file": out_path.name, "bytes": out_path.stat().st_size}
            )
            print(f"  已保存: {out_path.name} ({out_path.stat().st_size} bytes)")
        except urllib.error.HTTPError as exc:
            print(f"  HTTP 错误 {exc.code}: {slug}")
        except urllib.error.URLError as exc:
            print(f"  网络错误: {slug} -> {exc}")
        time.sleep(REQUEST_DELAY_SEC)

    manifest_path = ARTICLE_DIR / "manifest.json"
    manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"\n完成: {len(manifest['articles'])} 篇 -> {ARTICLE_DIR}")


if __name__ == "__main__":
    main()
