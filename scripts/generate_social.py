#!/usr/bin/env python3
"""Turn this week's issue into a queue of LinkedIn posts for the AI for Research page.

1. Reads the newest issue in src/content/news (only if it is from the last 3 days).
2. Lists what can be posted about, each with an ID: the issue (I0), its stories (S1...),
   its trending Claude Code skills (K1...), the tools (T1...) and glossary terms (G1...).
3. Asks Claude Haiku to write one post per weekly slot. The model only chooses IDs and
   writes text; the script adds the link, the hashtags and the AI label, so links can't be invented.
4. Saves the queue to scripts/data/social-queue.json. scripts/post_social.py publishes
   each post at its time through a Make.com webhook.

Usage:
  python scripts/generate_social.py            # needs ANTHROPIC_API_KEY
  python scripts/generate_social.py --dry-run  # print the prompt, call nothing
  python scripts/generate_social.py --force    # ignore the 3-day freshness check
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path
from zoneinfo import ZoneInfo

from typing import Literal

from pydantic import BaseModel, Field

sys.path.insert(0, str(Path(__file__).resolve().parent))
import generate_news as gn  # noqa: E402  (shared style rules: BANNED_WORDS, tidy, MODEL)

ROOT = Path(__file__).resolve().parent.parent
NEWS_DIR = ROOT / "src" / "content" / "news"
TOOLS_DIR = ROOT / "src" / "content" / "tools"
GLOSSARY_DIR = ROOT / "src" / "content" / "glossary"
QUEUE_FILE = ROOT / "scripts" / "data" / "social-queue.json"
SITE = "https://aiforresearch.eu"
ROME = ZoneInfo("Europe/Rome")
AI_LABEL = "Written with AI from the AI for Research weekly digest."
MIN_CHARS, MAX_CHARS = 380, 1150

# Weekly plan, Europe/Rome time. day: 0 = Monday. kind = which IDs the slot may use.
SLOTS = [
    {"day": 0, "time": "12:30", "kind": "issue", "prefixes": ("I",), "template": "flow",
     "format": "this week's issue: the problem in the takeaway, and the three stories that matter most"},
    {"day": 1, "time": "08:30", "kind": "story", "prefixes": ("S",), "template": "flow", "format": "problem -> solution"},
    {"day": 1, "time": "12:30", "kind": "skill", "prefixes": ("K",), "template": "before_after", "format": "problem -> solution"},
    {"day": 2, "time": "08:30", "kind": "story", "prefixes": ("S",), "template": "number",
     "format": "one number explained (pick a story whose material contains a clear number)"},
    {"day": 2, "time": "12:30", "kind": "learn", "prefixes": ("T", "G"), "template": "flow",
     "format": "a free tool to try, or a term every researcher using AI should know"},
    {"day": 3, "time": "08:30", "kind": "story", "prefixes": ("S",), "template": "before_after",
     "format": "something to check before you trust an AI result, or a risk a team could miss"},
    {"day": 3, "time": "12:30", "kind": "skill", "prefixes": ("K",), "template": "flow", "format": "problem -> solution"},
    {"day": 4, "time": "08:30", "kind": "story", "prefixes": ("S",), "template": "flow", "format": "problem -> solution"},
    {"day": 4, "time": "12:30", "kind": "skill, tool or term", "prefixes": ("K", "T", "G"), "template": "before_after",
     "format": "something to try next week"},
]

SYSTEM_PROMPT = """You write the LinkedIn posts of "AI for Research", a page that follows a free weekly digest of AI news for researchers (aiforresearch.eu). The readers are scientists, PhD students, research managers and grant writers, mostly in Europe, and most are not AI specialists.

Each post takes one item from this week's material. The goal is engagement: a researcher recognises a problem they have, sees how it can be solved, and clicks through to the site.

## Structure of every post (follow it)
1. **Hook**, on its own line and wrapped in double asterisks so it shows in bold: one sentence that names the problem the item solves, in the reader's own experience. A short question is fine here ("Has an AI assistant ever rewritten half your script when you only asked for one fix?"). It must be true to the item, never clickbait.
2. One or two short sentences that make the problem concrete, as it happens in daily research work. You may end this line with one emoji that fits the feeling (😩, 🤯, 😬, 🙃).
3. The solution: what the item is and what it does, in plain words. Start this paragraph with one fitting emoji (🐴, 🛠️, 🧪, 📚, 🔍, 🧭, 💡, 🗂️...). Write the name of the tool, skill, study or project in bold (double asterisks) the first time it appears, e.g. **Ponytail**. Do not explain what Claude Code, a skill or a plugin is.
4. If the material has a concrete result or number, one line starting with 📊 that states it, attributed ("Its README reports...", "The authors found..."). Skip it if there is nothing concrete.
5. One line starting with "🔬 In research:" and a concrete example: a specific researcher, a specific task, what changes for them. Framed as a possibility.
Nothing after that: the script adds the links, the hashtags and the AI label.

For policy or funding news, the "problem" is what a research team risks missing, and the "solution" is what to check or do.

## Rules
- Simple words, short sentences, straight to the point. 450 to 1000 characters.
- Use only facts given for the item. Do not add numbers, names, dates or claims that are not in the material. Never write star counts.
- 3 to 5 emojis in total, as described above. Bold only the hook and the first mention of the name, nothing else.
- No links, URLs, hashtags or sign-off in the text.
- Each post must sound different from the others: vary the hook and the wording.
- British English.

## Voice (strict)
Talk to the reader as "you". Never praise the item ("impressive", "exciting", "powerful"). No em dashes (—), no spaced en dashes, no exclamation marks, no "not just X but Y", no "Here's the thing", "Let that sink in", "game-changer", "delve", "leverage", "unlock", "revolutionize", "landscape", "crucial", "pivotal", "seamless", "robust", "cutting-edge", "in today's", "dive into", "imagine", "excited to share", "thrilled".

## Choosing items
Prefer what a researcher can try or check right away: tools and skills for research work, reproducibility and research integrity, AI for science, energy and climate modelling, Horizon Europe and research funding. Skip items that only matter to AI companies or investors.

## Format
Each slot gives a format that decides which angle you take. The structure above never changes: every post has the bold hook, the concrete problem, the solution with the bold name, the 📊 line when there is a result, and the "🔬 In research:" line as the last line.
For the issue slot: the hook names the problem behind this week's takeaway, the bold name is **This week's AI for Research issue**, the solution paragraph names the three stories that matter most, and the research line gives the takeaway as an action.

## Card
Each post also gets a small diagram card, drawn by a script from your fields. Plain text only: no emojis, no asterisks.
- template: use the slot's template. If the slot asks for "number" but the item has no clear number in its material, use "flow".
- kicker: the category, max 32 characters (e.g. "Trending Claude Code skill", "Research integrity", "EU funding", "Glossary", "This week's issue").
- heading: the name of the tool, study or topic, max 28 characters.
- flow: exactly 3 items, top to bottom, e.g. {"The problem", ...}, {"<name>", what it does}, {"The result" or "Try this", ...}.
- before_after: exactly 2 items, e.g. {"Before", ...}, {"With <name>", ...} or {"The risk", ...}, {"What to check", ...}.
- number: "number" is a figure copied exactly from the material (e.g. "18–66%", "$100 million", "39 tasks"); "caption" says what it measures in max 70 characters; 1 item with a practical tip.
- labels max 22 characters, item texts max 75 characters. Same facts as the post, nothing new.

## Output
One post per slot, in slot order. For each: the slot number, the ID of the item you chose (it must match the slot's allowed kinds), the post text, and 2 or 3 hashtags without the # sign (e.g. AIforScience, PhDLife, HorizonEurope, ClaudeCode, OpenScience, ResearchIntegrity). Never use the same item twice. Prefer the stories most useful to a broad research audience for story slots."""


class CardItem(BaseModel):
    label: str
    text: str


class Card(BaseModel):
    template: Literal["flow", "before_after", "number"]
    kicker: str
    heading: str
    number: str = ""
    caption: str = ""
    items: list[CardItem]


class Post(BaseModel):
    slot: int = Field(description="Slot number from the list")
    item_id: str = Field(description="ID of the chosen item, e.g. S3, K1, T1, G4, I0")
    text: str = Field(description="Post text without links, hashtags or AI label")
    hashtags: list[str] = Field(description="2 or 3 hashtags without #")
    card: Card


class Plan(BaseModel):
    posts: list[Post]


# --------------------------------------------------------------------------- reading content

def front_matter(text: str) -> tuple[dict[str, str], str]:
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not m:
        return {}, text
    meta = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip().strip('"')
    return meta, m.group(2)


def heading_slug(text: str) -> str:
    """Same rule as github-slugger, which Astro uses for heading IDs."""
    s = text.strip().lower()
    s = re.sub(r"[^\w\- ]", "", s, flags=re.UNICODE)
    return s.replace(" ", "-")


def latest_issue() -> tuple[Path, dict, str] | None:
    files = sorted(NEWS_DIR.glob("*.md"))
    best = None
    for f in files:
        meta, body = front_matter(f.read_text(encoding="utf-8"))
        try:
            pub = dt.datetime.fromisoformat(meta.get("pubDate", "").replace("Z", "+00:00"))
        except ValueError:
            continue
        if best is None or pub > best[1]["_pub"]:
            meta["_pub"] = pub
            best = (f, meta, body)
    return best


def section(body: str, title: str) -> str:
    m = re.search(rf"^## {re.escape(title)}\s*$(.*?)(?=^## |\Z)", body, re.M | re.S)
    return m.group(1) if m else ""


def field(block: str, label: str) -> str:
    m = re.search(rf"\*\*{re.escape(label)}:\*\*\s*(.+)", block)
    return m.group(1).strip() if m else ""


def link_in(block: str, label: str) -> str:
    m = re.search(rf"^{re.escape(label)}:\s*\[[^\]]*\]\((https?://[^)\s]+)\)", block, re.M)
    return m.group(1) if m else ""


def build_items(issue_path: Path, meta: dict, body: str) -> dict[str, dict]:
    slug = issue_path.stem
    issue_url = f"{SITE}/news/{slug}/"
    items: dict[str, dict] = {}
    takeaway = section(body, "This week's takeaway").strip()
    intro = body.split("## Top stories")[0].strip()
    items["I0"] = {
        "kind": "issue", "title": meta.get("title", ""), "url": issue_url,
        "facts": f"Issue {meta.get('issue')} of the weekly digest. Title: {meta.get('title')}. Summary: {meta.get('description')} Intro: {intro} Takeaway: {takeaway}",
    }
    stories = re.split(r"^### ", section(body, "Top stories"), flags=re.M)[1:]
    for i, block in enumerate(stories, 1):
        heading = block.splitlines()[0].strip()
        title = re.sub(r"^\d+\.\s*", "", heading)
        paras = [p.strip() for p in block.split("\n\n")[1:] if p.strip()]
        meta_line = next((p for p in paras if p.startswith("*")), "")
        summary = next((p for p in paras if not p.startswith(("*", "Source:"))), "")
        items[f"S{i}"] = {
            "kind": "story", "title": title, "url": f"{issue_url}#{heading_slug(heading)}",
            "extra": ("📰 Original source", link_in(block, "Source")),
            "facts": f"{title}. {meta_line.replace('*', '')} {summary} Possible use: {field(block, 'Try it in your research')}",
        }
    skills = re.split(r"^### ", section(body, "Trending Claude Code skills this week"), flags=re.M)[1:]
    for i, block in enumerate(skills, 1):
        name = block.splitlines()[0].strip()
        why = re.sub(r"\s*\([^)]*stars?[^)]*\)\s*\.?$", "", field(block, "Why it is trending"))
        items[f"K{i}"] = {
            "kind": "skill", "title": name, "url": f"{issue_url}#trending-claude-code-skills-this-week",
            "extra": ("🔗 Repository", link_in(block, "Repository") or f"https://github.com/{name}"),
            "facts": f"GitHub repository {name}, a Claude Code skill or plugin trending this week. What it does: {field(block, 'What it does')} Why people look at it: {why} Possible use in research: {field(block, 'Use it in research')}",
        }
    for i, f in enumerate(sorted(TOOLS_DIR.glob("*.md*")), 1):
        m, _ = front_matter(f.read_text(encoding="utf-8"))
        by = "made by AI for Research" if m.get("byUs") == "true" else f"made by {m.get('author')}, not by AI for Research"
        items[f"T{i}"] = {
            "kind": "tool", "title": m.get("name", f.stem), "url": f"{SITE}/tools/{f.stem}/",
            "extra": ("🔗 Repository", m.get("repo", "")),
            "facts": f"Free tool on the site: {m.get('name')}, a {m.get('kind')}, {by}. {m.get('summary')}",
        }
    for i, f in enumerate(sorted(GLOSSARY_DIR.glob("*.md")), 1):
        m, _ = front_matter(f.read_text(encoding="utf-8"))
        items[f"G{i}"] = {
            "kind": "glossary", "title": m.get("term", f.stem), "url": f"{SITE}/glossary/{f.stem}/",
            "facts": f"Glossary entry for beginners: {m.get('term')}. Definition: {m.get('short')}",
        }
    return items


# --------------------------------------------------------------------------- planning and checks

def week_slots(pub: dt.datetime) -> list[dict]:
    local = pub.astimezone(ROME)
    monday = (local - dt.timedelta(days=local.weekday())).date()
    out = []
    for n, s in enumerate(SLOTS, 1):
        h, mi = map(int, s["time"].split(":"))
        when = dt.datetime.combine(monday + dt.timedelta(days=s["day"]), dt.time(h, mi), ROME)
        out.append({**s, "slot": n, "when": when})
    return out


def user_prompt(items: dict[str, dict], slots: list[dict]) -> str:
    lines = ["## Slots"]
    for s in slots:
        lines.append(
            f"Slot {s['slot']}: {s['when'].strftime('%A %H:%M')}, kind: {s['kind']} (IDs starting with {' or '.join(s['prefixes'])}), "
            f"format: {s['format']}, card template: {s['template']}"
        )
    lines.append("\n## Material")
    for k, v in items.items():
        lines.append(f"[{k}] ({v['kind']}) {v['facts']}")
    return "\n".join(lines)


def banned_found(text: str) -> list[str]:
    low = text.lower()
    out = []
    for w in dict.fromkeys(gn.BANNED_WORDS + ["game-changer", "excited to share", "thrilled", "let that sink in", "here's the thing"]):
        tail = r"\w*\b" if w[-1].isalnum() else ""
        if re.search(rf"\b{re.escape(w)}{tail}", low):
            out.append(w)
    return out


def check(plan: Plan, items: dict[str, dict], slots: list[dict]) -> list[str]:
    problems = []
    by_slot = {s["slot"]: s for s in slots}
    seen = set()
    for p in plan.posts:
        s = by_slot.get(p.slot)
        if s is None:
            problems.append(f"slot {p.slot} does not exist")
            continue
        if p.item_id not in items:
            problems.append(f"slot {p.slot}: unknown ID {p.item_id}")
        elif not p.item_id.startswith(s["prefixes"]):
            problems.append(f"slot {p.slot}: {p.item_id} is not allowed (use {s['prefixes']})")
        if p.item_id in seen:
            problems.append(f"slot {p.slot}: {p.item_id} used twice")
        seen.add(p.item_id)
        n = len(p.text)
        if not MIN_CHARS <= n <= MAX_CHARS:
            problems.append(f"slot {p.slot}: {n} characters (write 450 to 1000)")
        if re.search(r"https?://|www\.", p.text):
            problems.append(f"slot {p.slot}: contains a link (the script adds it)")
        if not p.text.lstrip().startswith("**") or p.text.count("**") != 4:
            problems.append(f"slot {p.slot}: start with the hook in **bold** and put the name in **bold** at its first mention; bold nothing else")
        last = [ln for ln in p.text.strip().splitlines() if ln.strip()][-1]
        if not last.strip().startswith("🔬 In research:"):
            problems.append(f"slot {p.slot}: the last line must start with '🔬 In research:'")
        if len(re.findall(r"[\U0001F300-\U0001FAFF\u2600-\u27BF]", p.text)) < 3:
            problems.append(f"slot {p.slot}: use 3 to 5 emojis as in the structure")
        if "#" in p.text:
            problems.append(f"slot {p.slot}: contains a hashtag in the text")
        if gn.STAR_COUNT.search(p.text):
            problems.append(f"slot {p.slot}: mentions star counts")
        for w in banned_found(p.text):
            problems.append(f"slot {p.slot}: banned word or phrase '{w}'")
        if re.search(r"\bnot just\b.*\bbut\b", p.text.lower()):
            problems.append(f"slot {p.slot}: 'not just X but Y'")
        problems += card_problems(p, items)
    missing = set(by_slot) - {p.slot for p in plan.posts}
    if missing:
        problems.append(f"missing slots: {sorted(missing)}")
    return problems


def card_problems(p: Post, items: dict[str, dict]) -> list[str]:
    c, out = p.card, []
    want = {"flow": 3, "before_after": 2}.get(c.template)
    if want and len(c.items) != want:
        out.append(f"slot {p.slot}: card '{c.template}' needs exactly {want} items")
    if c.template == "number":
        facts = items.get(p.item_id, {}).get("facts", "")
        digits = re.sub(r"\D", "", c.number)
        if not c.number or not digits or digits not in re.sub(r"\D", "", facts):
            out.append(f"slot {p.slot}: card number '{c.number}' is not in the item's material (use flow instead)")
        if len(c.caption) > 80:
            out.append(f"slot {p.slot}: card caption too long")
    if len(c.kicker) > 34 or len(c.heading) > 30:
        out.append(f"slot {p.slot}: card kicker or heading too long")
    for it in c.items:
        if len(it.label) > 24 or len(it.text) > 80:
            out.append(f"slot {p.slot}: card item too long ('{it.label}')")
    blob = " ".join([c.kicker, c.heading, c.caption] + [f"{i.label} {i.text}" for i in c.items])
    if "*" in blob or re.search(r"[\U0001F300-\U0001FAFF]", blob):
        out.append(f"slot {p.slot}: no emojis or asterisks on the card")
    return out


def call_model(prompt: str, feedback: str | None = None) -> Plan:
    import anthropic

    client = anthropic.Anthropic(max_retries=4, timeout=600)
    content = prompt + (f"\n\n{feedback}" if feedback else "")
    last_err: Exception | None = None
    # Haiku thinks before answering; with nine posts the thinking can eat most of the budget
    # and the JSON gets cut off. parse() then raises before stop_reason can be read, so the
    # whole call is retried on any parse failure.
    for attempt in range(1, 4):
        try:
            response = client.messages.parse(
                model=gn.MODEL,
                max_tokens=16000,
                system=SYSTEM_PROMPT,
                output_config={"effort": "medium"},
                output_format=Plan,
                messages=[{"role": "user", "content": content}],
            )
        except anthropic.APIError:
            raise
        except Exception as e:  # truncated or invalid JSON from the model
            last_err = e
            print(f"  attempt {attempt}: unparsable output ({type(e).__name__}); retrying", file=sys.stderr)
            continue
        u = response.usage
        print(f"  attempt {attempt}: stop={response.stop_reason} in={u.input_tokens} out={u.output_tokens}",
              file=sys.stderr)
        if response.stop_reason == "refusal":
            raise RuntimeError("Model refused.")
        if response.stop_reason in ("max_tokens", "schema_enforcement_failed") or response.parsed_output is None:
            last_err = RuntimeError(f"Bad output (stop_reason={response.stop_reason}).")
            continue
        return response.parsed_output
    raise RuntimeError(f"No usable plan after 3 attempts: {last_err}")


READ_MORE = {
    "issue": "👉 Read this week's issue",
    "story": "👉 More in this week's AI for Research issue",
    "skill": "👉 More in this week's AI for Research issue",
    "tool": "👉 How it works, explained simply",
    "glossary": "👉 The full glossary entry, with examples",
}


def compose(p: Post, item: dict) -> str:
    text = tidy_post(p.text)
    links = [f"{READ_MORE.get(item['kind'], '👉 Read more')}: {item['url']}"]
    label, extra = item.get("extra", ("", ""))
    if extra:
        links.append(f"{label}: {extra}")
    tags = " ".join("#" + re.sub(r"[^A-Za-z0-9]", "", t) for t in p.hashtags[:3] if t.strip())
    parts = [text, "\n".join(links), tags, f"🤖 {AI_LABEL}"]
    return "\n\n".join(x for x in parts if x)


def tidy_card(card: dict) -> dict:
    for k in ("kicker", "heading", "number", "caption"):
        card[k] = gn.tidy(card.get(k, "")) if k != "number" else card.get(k, "").strip()
    card["items"] = [{"label": gn.tidy(i["label"]), "text": gn.tidy(i["text"])} for i in card.get("items", [])]
    return card


def tidy_post(text: str) -> str:
    """gn.tidy() collapses newlines; keep paragraph breaks for LinkedIn."""
    # Every line of the model's text becomes its own paragraph: blank lines read better on LinkedIn.
    paras = [gn.tidy(p) for p in re.split(r"\n+", text.strip()) if p.strip()]
    return "\n\n".join(paras)


# --------------------------------------------------------------------------- main

def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--preview", action="store_true", help="write to social-preview.json; never published")
    args = ap.parse_args()

    found = latest_issue()
    if not found:
        print("No issue found.", file=sys.stderr)
        return 0
    path, meta, body = found
    pub = meta["_pub"]
    if not args.force and dt.datetime.now(dt.timezone.utc) - pub > dt.timedelta(days=3):
        print(f"Newest issue ({path.name}) is older than 3 days; no posts generated.", file=sys.stderr)
        return 0
    out_file = QUEUE_FILE.with_name("social-preview.json") if args.preview else QUEUE_FILE
    if QUEUE_FILE.exists() and not args.force:
        old = json.loads(QUEUE_FILE.read_text(encoding="utf-8"))
        if old.get("issue") == path.stem:
            print("Posts for this issue already exist.", file=sys.stderr)
            return 0

    items = build_items(path, meta, body)
    slots = week_slots(pub)
    prompt = user_prompt(items, slots)
    if args.dry_run:
        print(prompt)
        return 0

    plan = call_model(prompt)
    problems = check(plan, items, slots)
    if problems:
        print("Retrying once:", *problems, sep="\n  ", file=sys.stderr)
        plan = call_model(prompt, "Your previous answer had these problems. Fix all of them:\n- " + "\n- ".join(problems))
        problems = check(plan, items, slots)

    by_slot = {s["slot"]: s for s in slots}
    bad_slots = {int(m.group(1)) for pr in problems if (m := re.match(r"slot (\d+):", pr))}
    posts, used = [], set()
    for p in sorted(plan.posts, key=lambda p: p.slot):
        s = by_slot.get(p.slot)
        if s is None or p.slot in bad_slots or p.item_id not in items or p.item_id in used:
            print(f"  dropped slot {p.slot} ({p.item_id})", file=sys.stderr)
            continue
        used.add(p.item_id)
        item = items[p.item_id]
        posts.append({
            "id": f"{'preview-' if args.preview else ''}{path.stem}-{p.slot}",
            "scheduled_at": s["when"].isoformat(),
            "item": p.item_id,
            "title": item["title"],
            "url": item["url"],
            "text": compose(p, item),
            "card": tidy_card(p.card.model_dump()),
            "posted_at": None,
        })
    if not posts:
        print("No usable posts.", file=sys.stderr)
        return 1
    out_file.parent.mkdir(parents=True, exist_ok=True)
    out_file.write_text(json.dumps({"issue": path.stem, "posts": posts}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(posts)} posts to {out_file.relative_to(ROOT)}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
