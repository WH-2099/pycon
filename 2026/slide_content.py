import tomllib
from html import escape
from pathlib import Path

import marimo as mo

ROOT = Path(__file__).parent
SLIDES = tomllib.loads((ROOT / "slide_assets/chapters.toml").read_text())["slides"]
DETAILS = tomllib.loads((ROOT / "slide_assets/speaker-notes.toml").read_text())[
    "slides"
]


def content_slide(slide_id: str) -> mo.Html:
    slide = SLIDES[slide_id]
    notes = []
    for detail_id in slide["details"]:
        detail = DETAILS[detail_id]
        text = f"### {detail['title']}\n\n{detail['notes']}\n\n"
        if "code" in detail:
            text += (
                f"{detail['code_kind']}\n\n"
                f"```{detail['language']}\n{detail['code']}\n```\n\n"
            )
        text += "\n".join(
            f"- [来源 {i}]({url})" for i, url in enumerate(detail["sources"], 1)
        )
        notes.append(text)
    notes_html = mo.md("\n\n".join(notes))
    visual = ""
    if "example" in slide:
        example = DETAILS[slide["example"]]
        code = mo.md(f"```{example['language']}\n{example['code']}\n```")
        visual = f'<div class="content-code">{code.text}</div>'
    elif slide.get("image", True):
        picture = mo.image(
            ROOT / f"public/illustrations/{slide_id}.png", alt=slide["alt"]
        )
        visual = f'<figure class="content-visual">{picture}</figure>'
    return mo.Html(f"""
    <article class="content-slide" data-slide-id="{escape(slide_id)}">
      <header>
        <p class="content-section">{escape(slide["section"])}</p>
        <h1>{escape(slide["title"])}</h1>
        <p class="content-takeaway">{escape(slide["takeaway"])}</p>
      </header>
      {visual}
      <footer>{escape(slide["status"])}</footer>
      <aside class="notes">
        压缩复核：2026-09-11；底层实现沿用 2026-09-04 的固定版本核验。
        {notes_html.text}
      </aside>
    </article>
    """)
