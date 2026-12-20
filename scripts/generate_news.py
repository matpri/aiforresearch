#!/usr/bin/env python3
"""Generate the weekly "AI for Research" digest.

1. Reads the public feeds listed in scripts/sources.json.
2. Keeps items from the last 7 days, removes duplicates and items already covered.
3. Finds the Claude Code skills and plugins trending on GitHub this week
   (GitHub search API + a weekly star snapshot in scripts/data/skill-stars.json).
4. Asks Claude Haiku to pick and summarise the stories most useful to researchers
   and to explain the trending skills.
   The model refers to items by ID only (S001…, K001…), so every link and every
   star count in the article comes from the feeds or GitHub and never from the model.
5. Validates the result, writes src/content/news/<slug>.md and saves the new star snapshot.

Usage:
    python scripts/generate_news.py            # normal run (needs ANTHROPIC_API_KEY; GITHUB_TOKEN recommended)
    python scripts/generate_news.py --dry-run  # fetch feeds and GitHub only, print candidates; writes nothing
"""

from __future__ import annotations

import argparse
import calendar
import datetime as dt
import html
import json
import os
import re
import sys
import time
import unicodedata
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Literal

import feedparser
from pydantic import BaseModel

ROOT = Path(__file__).resolve().parent.parent
SOURCES_FILE = ROOT / "scripts" / "sources.json"
NEWS_DIR = ROOT / "src" / "content" / "news"
SKILL_STARS_FILE = ROOT / "scripts" / "data" / "skill-stars.json"

MODEL = "claude-haiku-5-5"
WINDOW_DAYS = 7
MAX_PER_SOURCE = 12
MAX_CANDIDATES = 220
MIN_STORIES = 5
MAX_STORIES = 10
USER_AGENT = "AIforResearchDigest/1.0 (+https://aiforresearch.eu/ai-transparency/)"

# Trending Claude Code skills (GitHub).
GITHUB_API = "https://api.github.com"
# Topics checked on 2026-12-20: each has hundreds to tens of thousands of repos.
# "claude-code" (65k repos) and "skills" are too broad and are left out.
SKILL_TOPICS = [
    "claude-code-skills", "claude-code-skill", "claude-skills",
    "claude-skill", "claude-code-plugin", "agent-skills",
]
# Topics also searched for young repos (created recently), which the star-sorted
# topic queries above would miss because older repos fill the first page.
SKILL_TOPICS_NEW = ["claude-code-skills", "claude-skills", "claude-code-plugin", "agent-skills"]
SKILL_PER_QUERY = 50
SKILL_PUSHED_DAYS = 30      # ignore repos with no push in the last 30 days
SKILL_NEW_DAYS = 60         # repos younger than this count as "new"
SKILL_MIN_STARS = 20        # below this, star counts are noise
SKILL_SNAPSHOT_SIZE = 300   # repos kept in the weekly snapshot (by stars, plus young repos)
SKILL_MAX_CANDIDATES = 8    # candidates passed to the model
SKILL_MIN_ITEMS = 3
SKILL_MAX_ITEMS = 5
SKILL_RECENT_ISSUES = 3     # do not feature a repo again within this many issues
README_CHARS = 1500

AI_KEYWORDS = re.compile(
    r"\b(AI|A\.I\.|artificial intelligence|machine learning|deep learning|neural|LLMs?|"
    r"language models?|chatbots?|ChatGPT|GPT-?\d|Claude|Gemini|Llama|generative|algorithm\w*|"
    r"foundation models?|agents?|AlphaFold|automation)\b",
    re.IGNORECASE,
)

# Writing rules from the "no AI slop" style guide, enforced after generation.
BANNED_WORDS = [
    "delve", "foster", "leverage", "utilize", "utilise", "facilitate", "empower", "streamline",
    "robust", "cutting-edge", "paradigm shift", "game changer", "game-changer", "tapestry",
    "realm", "beacon", "multifaceted", "meticulous", "intricate", "paramount", "transformative",
    "elevate", "embark", "supercharge", "harness", "ever-evolving", "groundbreaking",
    "revolutionize", "revolutionise", "landscape", "unlock", "seamless", "pivotal",
    "testament", "underscore", "it's worth noting", "it is worth noting", "it's important to note",
    "in today's world", "in the age of", "at the end of the day", "let's dive in",
    "in conclusion", "this changes everything", "stands as", "plays a vital role", "plays a crucial role",
    "this is huge", "serves as", "experts say", "experts agree", "studies show", "many argue",
    "widely regarded", "what most people", "here's the thing", "here's what", "let me be clear",
    "the key point", "marks a milestone", "major step forward", "interestingly", "overall,",
    "in short,", "ultimately,",
]

SYSTEM_PROMPT = """You are the editor of "AI for Research", a weekly digest for scientists, PhD students, research managers and grant writers, mostly in Europe. Most readers are not AI specialists: they are biologists, historians, engineers, economists. They are busy and sceptical. They want to know which AI developments change how they do research, find literature, analyse data, write papers or apply for funding, explained so that a non-specialist understands them on first reading.

## Your job
The user message has two lists of candidates:
1. News items with IDs S001, S002, ... From these, choose the stories that matter most to researchers this week.
2. Trending Claude Code skills and plugins from GitHub with IDs K001, K002, ... From these, write the "trending skills" section.

Selection rules for news:
- Pick 6 to 10 top stories and 3 to 8 quick hits, using S IDs only. Never use the same item twice.
- Prefer, in this order: AI tools and models researchers can use now; AI for science (co-scientist systems, research agents, agent skills for research, AI in the lab); important papers; EU policy, AI Act and research funding news; open science and research integrity. Include general AI industry news only if it changes what researchers can do.
- Skip marketing fluff, funding rounds, stock news, product deals and items that are only loosely related to research.
- If two items cover the same story, pick the better source.
- Use only facts present in the candidate's title and summary. Do not add numbers, dates, names or claims that are not there. If a summary is thin, write less.

Rules for trending skills:
- Pick 3 to 5 K candidates (all of them if fewer than 3 are listed), using K IDs only. Prefer the ones a researcher could use (literature, data analysis, writing, lab work, coding for science), but keep the order of the trending score in mind: do not skip a clearly top-trending repo only because it is not about research.
- A skill is a folder of instructions and scripts that Claude Code loads when a task needs it; a plugin bundles skills, commands or tools so they install together. You may say this in plain words if it helps.
- Use only facts from the candidate's name, description, topics and README excerpt. Do not invent features, users, releases, events or numbers.
- Never write star counts, download counts or any other numbers about popularity. The script adds the star numbers itself.
- what_it_does: one or two plain sentences on what the skill or plugin does and how you use it.
- why_trending: one or two sentences giving the likely reason people are starring it, taken from the README or description (for example the problem it solves, a gap it fills, a new release or version named in the README). If the README gives no clear reason, describe what makes it useful in plain terms. Do not invent events.
- research_use: one concrete, possible use for a researcher, framed as a possibility ("A lab group could use it to ..."). If it has no plausible research use, say who it is for in one plain sentence instead.

## How to write
Write like a sharp human science journalist explaining things to a clever colleague from another field, in British English. Follow these rules strictly:
- Lead with the concrete fact: who released or found what, and what it does. Names, numbers and mechanisms beat abstractions.
- Plain words and short sentences. Most sentences under 20 words. Active voice.
- Explain any technical term in a few plain words the first time you use it (for example "a context window, the amount of text the model can read at once"). Avoid jargon when an everyday word works.
- "in_practice" is one concrete, simple example of how a researcher could use this tool or finding in their own work, for example "A PhD student with 200 interview transcripts could ask it to group the answers by theme and quote the passages for each theme." Name who, with what material, does what. If the story is about policy or funding, say what a research team should do or check (for example "If your project uses a chatbot with study participants, check whether ..."). Frame it as a possible use ("could", "might", "can try"), never as a fact, a result or a claim about the product beyond what the candidate item says. Never write generic lines such as "this could change research".
- Never use these words or phrases: delve, foster, leverage, utilize, facilitate, empower, streamline, robust, cutting-edge, groundbreaking, paradigm shift, game changer, tapestry, realm, beacon, multifaceted, meticulous, intricate, paramount, transformative, elevate, embark, supercharge, harness, ever-evolving, landscape, unlock, seamless, pivotal, revolutionize, testament, underscore, "it's worth noting", "in today's world", "in the age of", "let's dive in", "in conclusion", "plays a vital role".
- No binary contrasts ("This is not X, it's Y"), no rhetorical questions, no colon reveals ("The best part: ..."), no hype, no exclamation marks, no emoji.
- Do not use em dashes. Use commas, full stops or parentheses.
- No "-ing" tails that pretend to add meaning ("..., highlighting the importance of ...").
- Do not tell the reader what to think ("This is important", "Interestingly", "The key point is", "This matters because"). Show the fact.
- No faux-insight setups ("What most people miss", "Here's what nobody tells you") and no throat-clearing ("Here's the thing", "Let me be clear").
- No weasel attribution ("experts say", "studies show", "many argue", "widely regarded"). Name the source from the item, or drop the claim.
- No importance puffery ("marks a milestone", "a major step forward", "solidifies its position"). State what happened.
- Prefer "is" and "has" over "serves as", "stands as", "represents".
- Repeat the clear word instead of rotating synonyms (if it is "the model", keep calling it "the model").
- Cut empty adverbs: just, simply, actually, truly, fundamentally, importantly, crucially, inevitably.
- No dramatic fragments ("And it works. Fast.") and no stacks of identical sentence shapes. Write complete sentences.
- No bold, no headings and no bullet lists inside any field. The script adds the labels.
- The takeaway is one or two plain sentences with a practical suggestion for the coming week. No recap, no "In short" or "Overall", no aphorism or clever closing line.

## Fields
- title: a specific headline for the issue that names the one or two biggest stories, max 70 characters. No "Issue", no date, no colon at the start.
- seo_slug: 3 to 6 lowercase words, hyphen-separated, naming the main topics (for example "ai-co-scientist-eu-ai-act").
- description: a 130 to 155 character summary for search results, naming two or three of the stories.
- intro: two or three sentences on what this week's issue covers. No greeting.
- tags: 3 to 6 short topic tags in Title Case (for example "AI for Science", "EU AI Act").
- top_stories: each with source_id (an S ID), headline, summary (two to four short sentences), in_practice and category.
- trending_skills: each with skill_id (a K ID), what_it_does, why_trending and research_use. Leave the list empty only if no K candidates are listed.
- quick_hits: each with source_id (an S ID) and one sentence of text.
"""

Category = Literal[
    "Tools & models",
    "AI for science",
    "Papers",
    "EU policy & funding",
    "Open science & integrity",
    "Industry",
]


class Story(BaseModel):
    source_id: str
    headline: str
    summary: str
    in_practice: str
    category: Category


class QuickHit(BaseModel):
    source_id: str
    text: str


class TrendingSkill(BaseModel):
    skill_id: str
    what_it_does: str
    why_trending: str
    research_use: str


class Issue(BaseModel):
    title: str
    seo_slug: str
    description: str
    intro: str
    top_stories: list[Story]
    trending_skills: list[TrendingSkill]
    quick_hits: list[QuickHit]
    takeaway: str
    tags: list[str]


# --------------------------------------------------------------------------- feeds

def clean_text(value: str, limit: int = 500) -> str:
    value = re.sub(r"<[^>]+>", " ", value or "")
    value = html.unescape(value)
    value = re.sub(r"\s+", " ", value).strip()
    if len(value) > limit:
        value = value[:limit].rsplit(" ", 1)[0] + "…"
    return value


def fetch_feed(url: str) -> feedparser.FeedParserDict:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=30) as resp:  # noqa: S310 (fixed https URLs)
        data = resp.read()
    return feedparser.parse(data)


def unwrap_link(link: str) -> str:
    """Bing News RSS wraps article links in a click tracker; the real URL is in the `url` parameter."""
    parsed = urllib.parse.urlparse(link)
    if parsed.netloc.endswith("bing.com") and parsed.path.endswith("apiclick.aspx"):
        target = urllib.parse.parse_qs(parsed.query).get("url", [""])[0]
        if target.startswith(("http://", "https://")):
            return target
    return link


def publisher_from_url(link: str) -> str:
    host = urllib.parse.urlparse(link).netloc.lower().removeprefix("www.")
    return host or "Unknown source"


def entry_time(entry) -> float | None:
    t = entry.get("published_parsed") or entry.get("updated_parsed")
    return calendar.timegm(t) if t else None


def normalise_title(title: str) -> str:
    return re.sub(r"[^a-z0-9 ]", "", title.lower()).strip()


def already_used_urls() -> set[str]:
    urls: set[str] = set()
    for md in NEWS_DIR.glob("*.md"):
        urls.update(re.findall(r"\]\((https?://[^)\s]+)\)", md.read_text(encoding="utf-8")))
    return urls


def collect_candidates(now: float) -> list[dict]:
    sources = json.loads(SOURCES_FILE.read_text(encoding="utf-8"))
    used = already_used_urls()
    seen_titles: set[str] = set()
    seen_urls: set[str] = set()
    candidates: list[dict] = []
    cutoff = now - WINDOW_DAYS * 86400

    for src in sources:
        try:
            feed = fetch_feed(src["url"])
        except Exception as exc:  # one broken feed must not stop the issue
            print(f"  ! {src['name']}: {exc}", file=sys.stderr)
            continue
        kept = []
        for entry in feed.entries:
            ts = entry_time(entry)
            link = unwrap_link((entry.get("link") or "").strip())
            title = clean_text(entry.get("title", ""), 220)
            if not ts or ts < cutoff or ts > now + 86400 or not link.startswith("http") or not title:
                continue
            summary = clean_text(entry.get("summary", "") or entry.get("description", ""))
            if src.get("keywords") and not AI_KEYWORDS.search(f"{title} {summary}"):
                continue
            norm = normalise_title(title)
            if link in used or link in seen_urls or norm in seen_titles:
                continue
            publisher = src["name"]
            # Bing News searches mix many publishers: name the real one.
            if "bing.com/news" in src["url"]:
                publisher = clean_text(entry.get("news_source", ""), 80) or publisher_from_url(link)
            if len(re.sub(r"[^A-Za-z]", "", title)) < 12:
                continue
            kept.append({
                "title": title,
                "summary": summary,
                "url": link,
                "source": publisher,
                "feed": src["name"],
                "category": src["category"],
                "date": dt.datetime.fromtimestamp(ts, dt.timezone.utc).strftime("%Y-%m-%d"),
                "ts": ts,
            })
        kept.sort(key=lambda c: c["ts"], reverse=True)
        kept = kept[:MAX_PER_SOURCE]
        for c in kept:
            seen_urls.add(c["url"])
            seen_titles.add(normalise_title(c["title"]))
        candidates.extend(kept)
        print(f"  {len(kept):3d}  {src['name']}", file=sys.stderr)

    candidates.sort(key=lambda c: c["ts"], reverse=True)
    candidates = candidates[:MAX_CANDIDATES]
    for i, c in enumerate(candidates, 1):
        c["id"] = f"S{i:03d}"
    return candidates


def candidates_prompt(candidates: list[dict], start: dt.date, end: dt.date) -> str:
    lines = [
        f"Week covered: {start.isoformat()} to {end.isoformat()}.",
        f"{len(candidates)} candidate items follow. Refer to them only by their ID.",
        "",
    ]
    for c in candidates:
        lines.append(f"[{c['id']}] {c['title']}")
        lines.append(f"Source: {c['source']} ({c['category']}), {c['date']}")
        if c["summary"]:
            lines.append(f"Summary: {c['summary']}")
        lines.append("")
    return "\n".join(lines)


# --------------------------------------------------------------------------- trending skills (GitHub)

def github_get(path_or_url: str, accept: str = "application/vnd.github+json") -> bytes:
    url = path_or_url if path_or_url.startswith("http") else GITHUB_API + path_or_url
    headers = {
        "User-Agent": USER_AGENT,
        "Accept": accept,
        "X-GitHub-Api-Version": "2022-11-28",
    }
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    if token:
        headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as resp:  # noqa: S310 (fixed https host)
        return resp.read()


def parse_gh_date(value: str) -> dt.date:
    return dt.datetime.strptime(value[:10], "%Y-%m-%d").date()


def search_skill_repos(today: dt.date) -> dict[str, dict]:
    """Run the topic searches and return {full_name: repo_info}, deduplicated."""
    pushed_since = (today - dt.timedelta(days=SKILL_PUSHED_DAYS)).isoformat()
    created_since = (today - dt.timedelta(days=SKILL_NEW_DAYS)).isoformat()
    queries = [f"topic:{t} pushed:>={pushed_since}" for t in SKILL_TOPICS]
    queries += [f"topic:{t} created:>={created_since}" for t in SKILL_TOPICS_NEW]
    # Unauthenticated search allows 10 requests per minute; with a token, 30.
    pause = 1.0 if os.environ.get("GITHUB_TOKEN") else 6.5

    repos: dict[str, dict] = {}
    for n, q in enumerate(queries):
        if n:
            time.sleep(pause)
        params = urllib.parse.urlencode(
            {"q": q, "sort": "stars", "order": "desc", "per_page": SKILL_PER_QUERY}
        )
        try:
            data = json.loads(github_get(f"/search/repositories?{params}"))
        except Exception as exc:  # one failed query must not stop the issue
            print(f"  ! GitHub search '{q}': {exc}", file=sys.stderr)
            continue
        items = data.get("items", [])
        for r in items:
            if r.get("archived") or r.get("fork") or r.get("disabled"):
                continue
            stars = int(r.get("stargazers_count") or 0)
            if stars < SKILL_MIN_STARS:
                continue
            name = r["full_name"]
            if name in repos:
                continue
            repos[name] = {
                "full_name": name,
                "url": r["html_url"],
                "description": clean_text(r.get("description") or "", 300),
                "topics": r.get("topics") or [],
                "stars": stars,
                "created": parse_gh_date(r["created_at"]),
                "pushed": parse_gh_date(r.get("pushed_at") or r["created_at"]),
            }
        print(f"  {len(items):3d}  GitHub {q}", file=sys.stderr)
    return repos


def load_skill_snapshot() -> dict | None:
    try:
        snap = json.loads(SKILL_STARS_FILE.read_text(encoding="utf-8"))
        return {"date": parse_gh_date(snap["date"]), "stars": dict(snap["stars"])}
    except FileNotFoundError:
        return None
    except Exception as exc:
        print(f"  ! unreadable star snapshot, ignoring it: {exc}", file=sys.stderr)
        return None


def score_skill_repos(repos: dict[str, dict], snapshot: dict | None, today: dt.date) -> list[dict]:
    """Give each repo a trending score, an estimate of stars gained in one week.

    1. Repo in the previous snapshot (and the snapshot is 3 to 21 days old):
       score = stars gained since the snapshot, scaled to 7 days. This is the real signal.
    2. Otherwise, repo created in the last SKILL_NEW_DAYS days:
       score = stars per day since creation x 7. A young repo collected all its
       stars recently, so this is a fair estimate of its weekly growth.
    3. Otherwise (older repo with no history, e.g. on the first run or when the
       repo is new to our searches): score = lifetime stars per day x 7 x 0.5.
       The lifetime average overstates current growth of older repos, hence the
       0.5 damping. After one week with a snapshot, rule 1 takes over for them.
    A snapshot younger than 3 days (e.g. a manual re-run) is too short to measure
    growth, so it is ignored and rules 2 and 3 apply.
    """
    prev = None
    if snapshot:
        age = (today - snapshot["date"]).days
        if 3 <= age <= 21:
            prev = snapshot
    scored = []
    for r in repos.values():
        r = dict(r)
        age_days = max((today - r["created"]).days, 1)
        if prev and r["full_name"] in prev["stars"]:
            days = (today - prev["date"]).days
            gained = r["stars"] - int(prev["stars"][r["full_name"]])
            r["gained"] = gained
            r["gained_days"] = days
            r["since"] = prev["date"]
            r["basis"] = "snapshot"
            r["score"] = gained * 7 / days
        elif age_days <= SKILL_NEW_DAYS:
            r["basis"] = "new"
            r["score"] = r["stars"] / age_days * 7
        else:
            r["basis"] = "lifetime"
            r["score"] = r["stars"] / age_days * 7 * 0.5
        scored.append(r)
    scored.sort(key=lambda r: (r["score"], r["stars"]), reverse=True)
    return scored


def build_skill_snapshot(repos: dict[str, dict], today: dt.date) -> dict:
    """Top repos by stars, plus young repos (whose growth we want to track next week)."""
    by_stars = sorted(repos.values(), key=lambda r: r["stars"], reverse=True)
    keep = by_stars[:SKILL_SNAPSHOT_SIZE]
    young = [r for r in by_stars[SKILL_SNAPSHOT_SIZE:]
             if (today - r["created"]).days <= SKILL_NEW_DAYS][:100]
    stars = {r["full_name"]: r["stars"] for r in keep + young}
    return {"date": today.isoformat(), "stars": dict(sorted(stars.items()))}


def save_skill_snapshot(snapshot: dict) -> None:
    SKILL_STARS_FILE.parent.mkdir(parents=True, exist_ok=True)
    SKILL_STARS_FILE.write_text(json.dumps(snapshot, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


def clean_readme(text: str, limit: int = README_CHARS) -> str:
    """Strip Markdown and HTML noise from a README and keep the first `limit` characters."""
    text = re.sub(r"<!--.*?-->", " ", text, flags=re.DOTALL)
    text = re.sub(r"```.*?```", " ", text, flags=re.DOTALL)  # code blocks (install commands etc.)
    text = re.sub(r"~~~.*?~~~", " ", text, flags=re.DOTALL)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", text)  # images and badges
    text = re.sub(r"\[!\[[^\]]*\]\([^)]*\)\]\([^)]*\)", " ", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)  # links -> link text
    text = re.sub(r"\[([^\]]*)\]\[[^\]]*\]", r"\1", text)
    text = re.sub(r"^\s*\[[^\]]+\]:\s*\S+.*$", " ", text, flags=re.MULTILINE)  # link definitions
    text = re.sub(r"<[^>]+>", " ", text)  # HTML tags
    text = html.unescape(text)
    text = re.sub(r"https?://\S+", " ", text)
    text = re.sub(r"^\s*\|?\s*:?-{3,}.*$", " ", text, flags=re.MULTILINE)  # table rules
    text = re.sub(r"^\s*[-*_]{3,}\s*$", " ", text, flags=re.MULTILINE)  # horizontal rules
    text = re.sub(r"^\s{0,3}#{1,6}\s*(.*?)\s*#*\s*$", r"\1.", text, flags=re.MULTILINE)  # headings
    text = re.sub(r"^\s*>\s?", "", text, flags=re.MULTILINE)  # quotes
    text = re.sub(r"^\s*(?:[-*+]|\d+[.)])\s+", "", text, flags=re.MULTILINE)  # list markers
    text = text.replace("|", " ")
    text = re.sub(r"(\*\*|__|`+|\*|~~)", "", text)
    text = re.sub(r"\.{2,}", ".", re.sub(r"\.\s*\.", ".", text))
    text = re.sub(r"\s+", " ", text).strip(" .")
    if len(text) > limit:
        text = text[:limit].rsplit(" ", 1)[0] + "…"
    return text


def fetch_readme(full_name: str) -> str:
    try:
        raw = github_get(f"/repos/{full_name}/readme", accept="application/vnd.github.raw")
    except Exception as exc:
        print(f"  ! README {full_name}: {exc}", file=sys.stderr)
        return ""
    return clean_readme(raw.decode("utf-8", errors="replace"))


def recently_featured_repos(n_issues: int = SKILL_RECENT_ISSUES) -> set[str]:
    """owner/repo names linked in the trending section of the last n issues."""
    # Sort by issue number: file times are meaningless after a git checkout.
    issues = []
    for md in NEWS_DIR.glob("*.md"):
        text = md.read_text(encoding="utf-8")
        m = re.search(r"^issue:\s*(\d+)", text, re.MULTILINE)
        issues.append((int(m.group(1)) if m else 0, text))
    issues.sort(key=lambda t: t[0], reverse=True)
    featured: set[str] = set()
    for _, text in issues[:n_issues]:
        section = text.split("## Trending Claude Code skills this week", 1)
        if len(section) == 2:
            body = section[1].split("\n## ", 1)[0]
            featured.update(re.findall(r"\(https://github\.com/([\w.-]+/[\w.-]+)\)", body))
    return {f.lower() for f in featured}


def collect_trending_skills(today: dt.date) -> tuple[list[dict], dict | None]:
    """Return (candidates with IDs K001…, new snapshot or None if GitHub gave nothing)."""
    repos = search_skill_repos(today)
    if not repos:
        return [], None
    scored = score_skill_repos(repos, load_skill_snapshot(), today)
    recent = recently_featured_repos()
    picked = [r for r in scored if r["full_name"].lower() not in recent and r["score"] > 0]
    picked = picked[:SKILL_MAX_CANDIDATES]
    for i, r in enumerate(picked, 1):
        r["id"] = f"K{i:03d}"
        r["readme"] = fetch_readme(r["full_name"])
    return picked, build_skill_snapshot(repos, today)


def skill_stats(r: dict, today: dt.date) -> str:
    """The popularity numbers shown to readers. Written by the script, never by the model."""
    total = f"{r['stars']:,}"
    if r["basis"] == "snapshot":
        gained = f"{r['gained']:+,} stars"
        days = r["gained_days"]
        when = "this week" if 5 <= days <= 9 else f"since {r['since'].isoformat()}"
        return f"{gained} {when}, {total} in total"
    if r["basis"] == "new":
        if (today - r["created"]).days <= 31:
            return f"new this month, {total} stars"
        return f"created on {r['created'].isoformat()}, {total} stars"
    return f"{total} stars in total"


def skills_prompt(skills: list[dict], today: dt.date) -> str:
    if not skills:
        return "No trending Claude Code skill candidates were found this week. Return an empty trending_skills list."
    lines = [
        f"{len(skills)} trending Claude Code skill and plugin candidates follow, most trending first. "
        "Refer to them only by their K ID. The star numbers are context for you; never write them.",
        "",
    ]
    for r in skills:
        if r["basis"] == "snapshot":
            gained = f"{r['gained']:+d} since {r['since'].isoformat()}"
        else:
            gained = "new to our tracking (no weekly history)"
        lines.append(f"[{r['id']}] {r['full_name']}")
        if r["description"]:
            lines.append(f"Description: {r['description']}")
        if r["topics"]:
            lines.append(f"Topics: {', '.join(r['topics'][:12])}")
        lines.append(f"Stars: {r['stars']}; stars gained: {gained}; created: {r['created'].isoformat()}")
        if r.get("readme"):
            lines.append(f"README excerpt: {r['readme']}")
        lines.append("")
    return "\n".join(lines)


# --------------------------------------------------------------------------- model

def call_model(user_prompt: str, feedback: str | None = None) -> Issue:
    import anthropic

    client = anthropic.Anthropic(max_retries=4, timeout=300)
    messages = [{"role": "user", "content": user_prompt}]
    if feedback:
        messages[0]["content"] += "\n\n" + feedback
    response = client.messages.parse(
        model=MODEL,
        max_tokens=16000,
        system=SYSTEM_PROMPT,
        output_config={"effort": "medium"},
        output_format=Issue,
        messages=messages,
    )
    if response.stop_reason == "refusal":
        raise RuntimeError(f"Model refused: {response.stop_details}")
    if response.stop_reason == "max_tokens":
        raise RuntimeError("Model output was cut off (max_tokens).")
    if response.parsed_output is None:
        raise RuntimeError("Model returned no parsable output.")
    u = response.usage
    print(f"  tokens: in={u.input_tokens} out={u.output_tokens}", file=sys.stderr)
    return response.parsed_output


# --------------------------------------------------------------------------- validation

def tidy(text: str) -> str:
    text = text.strip()
    text = re.sub(r"\s*—\s*", ", ", text)  # no em dashes
    text = re.sub(r"\s+–\s+", ", ", text)  # spaced en dash used as a dash
    text = text.replace("!", ".")
    return re.sub(r"\s{2,}", " ", text)


STAR_COUNT = re.compile(r"\b\d[\d,.]*\s*k?\+?\s*(?:github\s+)?stars?\b", re.IGNORECASE)


def style_problems(issue: Issue) -> list[str]:
    skill_texts = [f"{k.what_it_does} {k.why_trending} {k.research_use}" for k in issue.trending_skills]
    blob = " ".join(
        [issue.title, issue.description, issue.intro, issue.takeaway]
        + [f"{s.headline} {s.summary} {s.in_practice}" for s in issue.top_stories]
        + skill_texts
        + [q.text for q in issue.quick_hits]
    ).lower()
    def banned_pattern(w: str) -> str:
        tail = r"\w*\b" if w[-1].isalnum() else ""
        return rf"\b{re.escape(w)}{tail}"

    found = [w for w in BANNED_WORDS if re.search(banned_pattern(w), blob)]
    problems = [f"banned word or phrase used: '{w}'" for w in found]
    if re.search(r"\b(?:is|was|isn't|wasn't) not (?:just|only|merely)\b", blob) or re.search(r"\bnot just\b.*\bbut\b", blob):
        problems.append("binary contrast ('not just X but Y') used")
    if any(STAR_COUNT.search(t) for t in skill_texts):
        problems.append("star counts written in trending_skills (the script adds them; remove all numbers about stars)")
    return problems


def skill_errors(issue: Issue, skills_by_id: dict[str, dict]) -> list[str]:
    """Problems in the trending-skills section. They trigger the retry but never fail the issue:
    render_markdown() drops unknown or duplicate IDs and caps the list."""
    errors = []
    ids = [k.skill_id for k in issue.trending_skills]
    unknown = [i for i in ids if i not in skills_by_id]
    if unknown:
        errors.append(f"unknown trending skill IDs (use K IDs from the list only): {unknown}")
    if len(ids) != len(set(ids)):
        errors.append("the same trending skill is used twice")
    valid = {i for i in ids if i in skills_by_id}
    wanted_min = min(SKILL_MIN_ITEMS, len(skills_by_id))
    if len(valid) < wanted_min:
        errors.append(f"only {len(valid)} valid trending skills (write {wanted_min} to {SKILL_MAX_ITEMS})")
    if len(ids) > SKILL_MAX_ITEMS:
        errors.append(f"{len(ids)} trending skills (maximum {SKILL_MAX_ITEMS})")
    return errors


def validate(issue: Issue, by_id: dict[str, dict]) -> list[str]:
    errors = []
    ids = [s.source_id for s in issue.top_stories] + [q.source_id for q in issue.quick_hits]
    unknown = [i for i in ids if i not in by_id]
    if unknown:
        errors.append(f"unknown source IDs: {unknown}")
    if len(ids) != len(set(ids)):
        errors.append("the same item is used twice")
    valid_top = [s for s in issue.top_stories if s.source_id in by_id]
    if len(valid_top) < MIN_STORIES:
        errors.append(f"only {len(valid_top)} valid top stories (minimum {MIN_STORIES})")
    return errors


# --------------------------------------------------------------------------- output

def slugify(value: str) -> str:
    value = unicodedata.normalize("NFKD", value).encode("ascii", "ignore").decode()
    value = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    return "-".join(value.split("-")[:7]) or "weekly-digest"


def yaml_str(value: str) -> str:
    return json.dumps(value, ensure_ascii=False)


def next_issue_number() -> int:
    numbers = []
    for md in NEWS_DIR.glob("*.md"):
        m = re.search(r"^issue:\s*(\d+)", md.read_text(encoding="utf-8"), re.MULTILINE)
        if m:
            numbers.append(int(m.group(1)))
    return max(numbers, default=0) + 1


def render_skills(issue: Issue, skills_by_id: dict[str, dict], today: dt.date) -> tuple[list[str], int]:
    out = [
        "## Trending Claude Code skills this week",
        "",
        "New to skills? Read [what a skill is](/glossary/skill/) and [how plugins differ](/glossary/plugin/).",
        "",
    ]
    picked, seen = [], set()
    for k in issue.trending_skills:
        if k.skill_id in skills_by_id and k.skill_id not in seen:
            seen.add(k.skill_id)
            picked.append(k)
    picked = picked[:SKILL_MAX_ITEMS]
    if not picked:
        out += ["No GitHub data on trending skills was available this week.", ""]
        return out, 0
    for k in picked:
        r = skills_by_id[k.skill_id]
        why = tidy(k.why_trending).rstrip(" .")
        out += [
            f"### {r['full_name']}",
            "",
            f"**What it does:** {tidy(k.what_it_does)}",
            "",
            f"**Why it is trending:** {why} ({skill_stats(r, today)}).",
            "",
            f"**Use it in research:** {tidy(k.research_use)}",
            "",
            f"Repository: [{r['full_name']}]({r['url']})",
            "",
        ]
    return out, len(picked)


def render_markdown(issue: Issue, by_id: dict[str, dict], number: int, pub: dt.datetime,
                    skills_by_id: dict[str, dict] | None = None) -> str:
    top, seen = [], set()
    for s in issue.top_stories:
        if s.source_id in by_id and s.source_id not in seen:
            seen.add(s.source_id)
            top.append(s)
    top = top[:MAX_STORIES]
    hits = [q for q in issue.quick_hits if q.source_id in by_id and q.source_id not in seen]
    skills_md, n_skills = render_skills(issue, skills_by_id or {}, pub.date())
    sources_used = len(top) + len(hits) + n_skills

    description = tidy(issue.description)
    if len(description) > 160:
        description = description[:157].rsplit(" ", 1)[0] + "…"
    tags = [t.strip() for t in issue.tags if t.strip()][:6]

    out = [
        "---",
        f"title: {yaml_str(tidy(issue.title))}",
        f"description: {yaml_str(description)}",
        f"pubDate: {pub.strftime('%Y-%m-%dT%H:%M:%SZ')}",
        f"issue: {number}",
        f"tags: {json.dumps(tags, ensure_ascii=False)}",
        f"sources: {sources_used}",
        "aiGenerated: true",
        f"model: {yaml_str(MODEL)}",
        "---",
        "",
        tidy(issue.intro),
        "",
        "## Top stories",
        "",
    ]
    for i, s in enumerate(top, 1):
        c = by_id[s.source_id]
        out += [
            f"### {i}. {tidy(s.headline)}",
            "",
            f"*{s.category}* · {c['source']} · {c['date']}",
            "",
            tidy(s.summary),
            "",
            f"**Try it in your research:** {tidy(s.in_practice)}",
            "",
            f"Source: [{c['source']}: {c['title']}]({c['url']})",
            "",
        ]
    out += skills_md
    if hits:
        out += ["## Quick hits", ""]
        for q in hits:
            c = by_id[q.source_id]
            out.append(f"- {tidy(q.text)} ([{c['source']}]({c['url']}))")
        out.append("")
    out += ["## This week's takeaway", "", tidy(issue.takeaway), ""]
    return "\n".join(out)


# --------------------------------------------------------------------------- main

def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--dry-run", action="store_true", help="fetch feeds and print candidates; no API call")
    args = parser.parse_args()

    now_dt = dt.datetime.now(dt.timezone.utc).replace(microsecond=0)
    now = now_dt.timestamp()
    start = (now_dt - dt.timedelta(days=WINDOW_DAYS)).date()
    end = now_dt.date()

    print("Fetching feeds…", file=sys.stderr)
    candidates = collect_candidates(now)
    print(f"{len(candidates)} candidates", file=sys.stderr)
    if len(candidates) < MIN_STORIES * 2:
        print("Not enough fresh items to build an issue.", file=sys.stderr)
        return 1

    print("Fetching trending Claude Code skills from GitHub…", file=sys.stderr)
    skills, new_snapshot = collect_trending_skills(end)
    print(f"{len(skills)} trending skill candidates", file=sys.stderr)
    for r in skills:
        print(f"  {r['id']}  score {r['score']:8.1f}  [{r['basis']:8s}]  {r['full_name']}  "
              f"({skill_stats(r, end)})", file=sys.stderr)

    prompt = candidates_prompt(candidates, start, end) + "\n\n" + skills_prompt(skills, end)
    if args.dry_run:
        print(prompt)
        return 0

    by_id = {c["id"]: c for c in candidates}
    skills_by_id = {r["id"]: r for r in skills}
    issue = call_model(prompt)
    errors = validate(issue, by_id)
    problems = skill_errors(issue, skills_by_id) + style_problems(issue)
    if errors or problems:
        print(f"  retrying: {errors + problems}", file=sys.stderr)
        feedback = (
            "Your previous draft had these problems. Write the issue again and fix them:\n- "
            + "\n- ".join(errors + problems)
        )
        issue = call_model(prompt, feedback)
        errors = validate(issue, by_id)
        if errors:
            print(f"Validation failed: {errors}", file=sys.stderr)
            return 1
        remaining = skill_errors(issue, skills_by_id) + style_problems(issue)
        if remaining:
            print(f"  warning, issues left: {remaining}", file=sys.stderr)

    number = next_issue_number()
    slug = f"{slugify(issue.seo_slug)}-{end.isoformat()}"
    path = NEWS_DIR / f"{slug}.md"
    NEWS_DIR.mkdir(parents=True, exist_ok=True)
    path.write_text(render_markdown(issue, by_id, number, now_dt, skills_by_id), encoding="utf-8")
    print(f"Wrote {path.relative_to(ROOT)}", file=sys.stderr)

    # Save the star snapshot only after the issue is written, so a failed run does
    # not move next week's baseline. A snapshot younger than 3 days is kept as the
    # baseline (see score_skill_repos), so manual re-runs do not reset it.
    if new_snapshot:
        old = load_skill_snapshot()
        if old is None or (end - old["date"]).days >= 3:
            save_skill_snapshot(new_snapshot)
            print(f"Wrote {SKILL_STARS_FILE.relative_to(ROOT)} ({len(new_snapshot['stars'])} repos)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
