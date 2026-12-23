"""Higgsfield Community Blogs source adapter."""

from __future__ import annotations

import re
from typing import Any
from urllib.parse import parse_qs, unquote, urlsplit

FEED_URL = "https://higgsfield.ai/zh/community/blogs"
SEED_URL = "https://higgsfield.ai/@higgsfield.studio/blogs/kling-4-5-for-animation"


def canonical_url(raw: str) -> str:
    """Normalize a Higgsfield blog URL to its canonical form."""
    u = urlsplit(raw)
    path = unquote(u.path).rstrip("/")
    match = re.fullmatch(
        r"(?:/[a-z]{2}(?:-[A-Za-z]{2})?)?(/@[\w.-]+/blogs/[\w.-]+)", path
    )
    if (
        u.scheme != "https"
        or u.hostname != "higgsfield.ai"
        or not match
        or path.split("/")[-1] in (".", "..")
    ):
        raise ValueError(raw)
    return "https://higgsfield.ai" + match[1]


def fetch_feed(page: Any, pages: int = 3) -> dict[str, Any]:
    """Scan publicly visible article links from the Higgsfield community feed."""
    page.goto(FEED_URL, wait_until="domcontentloaded", timeout=90000)
    sel = 'a[href*="/blogs/"]'
    page.wait_for_selector(sel, timeout=75000)
    mode = "默认排序 · 滚动观察窗口"
    articles: dict[str, str] = {}

    for i in range(pages):
        page.wait_for_selector(sel, timeout=45000)
        rows = page.locator(sel).evaluate_all(
            'els=>els.map(a=>[a.href,a.getAttribute("aria-label")||a.innerText.trim().split("\\n")[0]])'
        )
        for href, title in rows:
            try:
                articles[canonical_url(href)] = title
            except ValueError:
                pass
        if i + 1 < pages:
            page.locator(sel).last.scroll_into_view_if_needed(timeout=10000)
            page.mouse.wheel(0, 2200)
            page.wait_for_timeout(5500)

    if not articles:
        raise ValueError("empty feed")
    return {"mode": mode, "articles": articles}


def fetch_article(page: Any, url: str) -> dict[str, Any]:
    """Extract structured content blocks, prompts, parameters, and media links."""
    url = canonical_url(url)
    page.goto(url, wait_until="domcontentloaded", timeout=90000)
    container = page.locator(".blog-post-reader .rde-content").first
    container.locator(":scope > *").first.wait_for(state="attached", timeout=75000)
    page.wait_for_timeout(1400)

    lazy = container.locator(
        ".asset-carousel:not(:has(video,img,audio,iframe)),video:not([src]),img:not([src])"
    )
    if lazy.count():
        for element in lazy.element_handles()[:60]:
            try:
                element.evaluate("x=>x.scrollIntoView({block:'center'})")
                page.wait_for_timeout(180)
            except Exception:
                pass
        page.wait_for_timeout(650)

    if canonical_url(page.url) != url:
        raise ValueError("article redirect does not match requested source")
    blocks = container.evaluate(
        r"""d=>Array.from(d.children,x=>{
      let extra={},k=x.tagName,t=x.innerText||x.textContent,links=Array.from(x.querySelectorAll('a'),a=>a.href)
      let media=Array.from(x.querySelectorAll('video,img,audio,iframe'),v=>({type:v.tagName,url:v.getAttribute('src')?v.src:v.currentSrc||v.querySelector('source')?.src||'',alt:v.alt||''}))
      if(x.matches('.blog-prompt')){
        k='PROMPT'
        let a=links.find(l=>new URL(l).searchParams.has('recreate'))
        let shown=x.cloneNode(true);shown.querySelectorAll('button,a,svg').forEach(y=>y.remove())
        let prompt=a?new URL(a).searchParams.get('recreate'):null
        if(prompt && !x.textContent.replace(/\s/g,'').includes(prompt.replace(/\s/g,''))){
          let body=shown.querySelector('[data-lexical-editor]')||shown
          extra.displayed=Array.from(body.querySelectorAll('p'),y=>y.textContent).join('\n')||body.textContent
        }
        t=prompt||Array.from(shown.querySelectorAll('p'),y=>y.innerText).join('\n')||shown.textContent
      }else if(x.matches('.asset-carousel')){k='MEDIA';t=Array.from(x.querySelectorAll('.asset-carousel__caption'),a=>a.textContent).join('\n')}
      else if(k==='UL'||k==='OL')t=Array.from(x.children,y=>'- '+y.innerText).join('\n')
      return {k,t,links,media,...extra}
    })"""
    )

    for block in blocks:
        if block["k"] == "PROMPT":
            if not block["t"].strip():
                raise ValueError("empty prompt")
            block["params"] = {}
            for link in block["links"]:
                q = parse_qs(urlsplit(link).query)
                if "recreate" in q:
                    block["params"] = {
                        k: v[0] if len(v) == 1 else v
                        for k, v in q.items()
                        if k != "recreate"
                    }
            block["links"] = [l for l in block["links"] if "recreate=" not in l]
        if block["media"] and re.fullmatch(r"\d+:\d+ / \d+:\d+", block["t"].strip()):
            block["t"] = ""
        if block["k"] == "MEDIA" and not block["media"]:
            block["warning"] = "图集未加载，参见原网页"
        if block["media"] and any(
            not v["url"].startswith("https://") for v in block["media"]
        ):
            block["warning"] = "部分媒体无静态地址，参见原网页"
            block["media"] = [
                v for v in block["media"] if v["url"].startswith("https://")
            ]
        for v in block["media"]:
            v["url"] = v["url"].split("#")[0]
            if not v["url"].startswith("https://"):
                raise ValueError("media needs review")

    if not blocks or len("".join(x["t"] for x in blocks)) < 40:
        raise ValueError("incomplete")
    return {"url": url, "title": page.title().split(" | ")[0], "blocks": blocks}
