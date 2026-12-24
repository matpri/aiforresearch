#!/usr/bin/env python3
"""Draw a square diagram card (1200x1200 PNG) for each LinkedIn post in the queue.

The model fills in a small card spec with each post (see generate_social.py); this script lays it
out with fixed templates in the site's style and takes a screenshot with headless Chrome.
No AI call and no extra cost. Output: public/social/<post id>.png (also served by the site).

Templates:
  flow          three boxes top to bottom: problem -> solution -> result
  before_after  two boxes side by side: before | after
  number        one big number with a caption

Usage:
  python scripts/render_cards.py                       # cards for scripts/data/social-queue.json
  python scripts/render_cards.py scripts/data/social-preview.json
  python scripts/render_cards.py --id ponytail-v3      # one post only, re-render even if it exists
"""
from __future__ import annotations

import argparse
import html
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "public" / "social"
FONTS = ROOT / "node_modules" / "@fontsource-variable"
LOGO = ROOT / "public" / "brand" / "logo-horizontal.svg"
SIZE = 1200

CSS = """
@font-face { font-family: 'Title'; src: url('{title_font}') format('woff2'); font-weight: 200 800; }
@font-face { font-family: 'Text'; src: url('{text_font}') format('woff2'); font-weight: 400 700; }
* { box-sizing: border-box; margin: 0; }
html, body { width: 1200px; height: 1200px; background: #ffffff; color: #161930; font-family: 'Text', system-ui, sans-serif; }
.card { width: 1200px; height: 1200px; padding: 84px 88px 64px; display: flex; flex-direction: column; }
.kicker { font-size: 34px; color: #555b7d; font-weight: 500; }
h1 { font-family: 'Title', system-ui, sans-serif; font-weight: 460; font-size: 104px; line-height: 1.0; letter-spacing: -0.035em; margin-top: 14px; }
h1.long { font-size: 80px; }
.body { flex: 1; display: flex; flex-direction: column; justify-content: center; padding: 36px 0 28px; }
.box { border-radius: 18px; padding: 30px 36px; border: 3px solid #161930; background: #fff; }
.box .label { font-size: 28px; font-weight: 650; color: #555b7d; margin-bottom: 8px; }
.box .text { font-size: 44px; line-height: 1.18; font-weight: 560; letter-spacing: -0.01em; }
.box.work { background: #f5f6fa; border-color: #e4e6ee; }
.box.focus { background: #eef4ff; border-color: #1167f5; }
.box.focus .label { color: #1167f5; }
.box.out { background: #161930; border-color: #161930; color: #fff; }
.box.out .label { color: #aeb4d6; }
.arrow { height: 54px; display: flex; justify-content: center; }
.arrow svg { width: 40px; height: 54px; }
.cols { display: grid; grid-template-columns: 1fr 72px 1fr; align-items: stretch; }
.cols .box { display: flex; flex-direction: column; justify-content: flex-start; min-height: 460px; }
.cols .box .text { font-size: 46px; }
.harrow { display: flex; align-items: center; justify-content: center; }
.harrow svg { width: 56px; height: 40px; }
.number { font-family: 'Title', system-ui, sans-serif; font-size: 230px; line-height: 0.95; letter-spacing: -0.04em; color: #1167f5; font-weight: 500; }
.number.long { font-size: 170px; }
.caption { font-size: 52px; line-height: 1.2; font-weight: 560; margin-top: 28px; max-width: 24ch; }
.note { font-size: 30px; color: #555b7d; margin-top: 26px; }
.foot { display: flex; align-items: center; justify-content: space-between; border-top: 2px solid #e4e6ee; padding-top: 30px; }
.foot img { height: 64px; }
.foot span { font-size: 34px; font-weight: 600; color: #1167f5; }
"""

ARROW_DOWN = '<svg viewBox="0 0 40 54"><path d="M20 2V46" stroke="#555b7d" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M8 36L20 50L32 36" stroke="#555b7d" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'
ARROW_RIGHT = '<svg viewBox="0 0 56 40"><path d="M2 20H48" stroke="#555b7d" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M36 8L50 20L36 32" stroke="#555b7d" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def e(text: str) -> str:
    return html.escape(text or "")


def box(item: dict, cls: str) -> str:
    return f'<div class="box {cls}"><div class="label">{e(item.get("label"))}</div><div class="text">{e(item.get("text"))}</div></div>'


def card_html(card: dict) -> str:
    template = card.get("template", "flow")
    items = card.get("items") or []
    if template == "number" and card.get("number"):
        num = e(card["number"])
        body = f'<div class="number{" long" if len(card["number"]) > 5 else ""}">{num}</div><div class="caption">{e(card.get("caption"))}</div>'
        if items:
            body += f'<div class="note">{e(items[0].get("text"))}</div>'
    elif template == "before_after" and len(items) >= 2:
        body = f'<div class="cols">{box(items[0], "work")}<div class="harrow">{ARROW_RIGHT}</div>{box(items[1], "focus")}</div>'
    else:
        classes = ["", "focus", "out"]
        parts = []
        for i, item in enumerate(items[:3]):
            if i:
                parts.append(f'<div class="arrow">{ARROW_DOWN}</div>')
            parts.append(box(item, classes[min(i, 2)]))
        body = "".join(parts)
    heading = card.get("heading", "")
    css = CSS.replace("{title_font}", (FONTS / "bricolage-grotesque" / "files" / "bricolage-grotesque-latin-wght-normal.woff2").as_uri())
    css = css.replace("{text_font}", (FONTS / "familjen-grotesk" / "files" / "familjen-grotesk-latin-wght-normal.woff2").as_uri())
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{css}</style></head><body>
<div class="card">
  <div class="kicker">{e(card.get("kicker"))}</div>
  <h1 class="{'long' if len(heading) > 18 else ''}">{e(heading)}</h1>
  <div class="body">{body}</div>
  <div class="foot"><img src="{LOGO.as_uri()}" alt=""><span>aiforresearch.eu</span></div>
</div></body></html>"""


def find_chrome() -> str:
    candidates = [
        os.environ.get("CHROME_PATH", ""),
        shutil.which("google-chrome") or "",
        shutil.which("google-chrome-stable") or "",
        shutil.which("chromium") or "",
        shutil.which("chromium-browser") or "",
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    ]
    for c in candidates:
        if c and Path(c).exists():
            return c
    raise SystemExit("Chrome not found; set CHROME_PATH.")


def render(card: dict, out: Path, chrome: str) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        page = Path(tmp) / "card.html"
        page.write_text(card_html(card), encoding="utf-8")
        out.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(
            [chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--no-sandbox",
             "--allow-file-access-from-files", "--force-device-scale-factor=1",
             f"--window-size={SIZE},{SIZE}", f"--user-data-dir={Path(tmp) / 'profile'}",
             f"--screenshot={out}", "--virtual-time-budget=3000", page.as_uri()],
            check=True, capture_output=True, timeout=120,
        )


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("queue", nargs="?", default=str(ROOT / "scripts" / "data" / "social-queue.json"))
    ap.add_argument("--id", help="render only this post (always re-render)")
    args = ap.parse_args()
    path = Path(args.queue)
    if not path.exists():
        print("No queue file.")
        return 0
    queue = json.loads(path.read_text(encoding="utf-8"))
    chrome = find_chrome()
    count = 0
    for post in queue.get("posts", []):
        if not post.get("card") or (args.id and post["id"] != args.id):
            continue
        out = OUT_DIR / f"{post['id']}.png"
        if out.exists() and not args.id:
            continue
        render(post["card"], out, chrome)
        count += 1
        print(f"Card: {out.relative_to(ROOT)}")
    print(f"{count} card(s) rendered.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
