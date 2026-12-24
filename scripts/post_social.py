#!/usr/bin/env python3
"""Publish the next due LinkedIn post from scripts/data/social-queue.json through a Make.com webhook.

Runs from GitHub Actions several times each weekday morning. Each run sends at most one post:
the oldest one whose time has come and that was not sent yet. Posts more than 36 hours late
are skipped, so a long outage never floods the page. Standard library only.

Env: MAKE_WEBHOOK_URL (GitHub secret).
Usage:
  python scripts/post_social.py             # send the due post, if any
  python scripts/post_social.py --dry-run   # show what would be sent
  python scripts/post_social.py --test      # send a test payload with test=true (Make filters it out)
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

QUEUE_FILE = Path(__file__).resolve().parent / "data" / "social-queue.json"
MAX_LATE = dt.timedelta(hours=36)
# Cards are committed to the repository, so GitHub serves them as soon as they are pushed.
CARD_BASE = "https://raw.githubusercontent.com/matpri/aiforresearch/main/public/social/"
FALLBACK_IMAGE = "https://aiforresearch.eu/og-default.png"


def image_url(post_id: str) -> str:
    url = CARD_BASE + post_id + ".png"
    try:
        with urllib.request.urlopen(urllib.request.Request(url, method="HEAD"), timeout=30) as r:
            if r.status == 200:
                return url
    except Exception:
        pass
    print(f"No card found for {post_id}; using the default image.")
    return FALLBACK_IMAGE

# LinkedIn stores post text as "little text": these characters are markup and must be escaped
# with a backslash, or the post can be cut short (e.g. at the first parenthesis).
# https://learn.microsoft.com/en-us/linkedin/marketing/community-management/shares/little-text-format
LITTLE_RESERVED = set("\\|{}@[]()<>#*_~")


def unicode_bold(text: str) -> str:
    """LinkedIn has no bold. Map ASCII letters and digits to Unicode sans-serif bold for **marked** parts."""
    out = []
    for c in text:
        if "A" <= c <= "Z":
            out.append(chr(0x1D5D4 + ord(c) - ord("A")))
        elif "a" <= c <= "z":
            out.append(chr(0x1D5EE + ord(c) - ord("a")))
        elif "0" <= c <= "9":
            out.append(chr(0x1D7EC + ord(c) - ord("0")))
        else:
            out.append(c)
    return "".join(out)


def linkedin_text(text: str) -> str:
    """Queue text (with **bold** markers) -> what LinkedIn receives."""
    text = re.sub(r"\*\*(.+?)\*\*", lambda m: unicode_bold(m.group(1)), text, flags=re.S)
    return little_text(text)


def little_text(text: str) -> str:
    """Escape reserved characters; turn standalone #Tags into LinkedIn hashtag templates."""
    escaped = "".join("\\" + c if c in LITTLE_RESERVED else c for c in text)
    # A hashtag starts a word (so URL anchors such as /page/#section are left as escaped text).
    return re.sub(r"(?<!\S)\\#([A-Za-z][A-Za-z0-9]*)", r"{hashtag|\\#|\1}", escaped)


def send(payload: dict) -> int:
    url = os.environ.get("MAKE_WEBHOOK_URL", "").strip()
    if not url:
        print("MAKE_WEBHOOK_URL is not set: nothing sent. Add the secret to start publishing.")
        return 0
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json", "User-Agent": "AIforResearchSocial/1.0"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        return resp.status


def main() -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--test", action="store_true")
    args = ap.parse_args()

    if args.test:
        status = send({
            "test": True,
            "id": "test",
            "text": little_text("TEST from aiforresearch.eu (must not be published). #Test"),
            "url": "https://aiforresearch.eu/",
            "title": "Test",
            "image_url": FALLBACK_IMAGE,
        })
        if status:
            print(f"Test payload sent, HTTP {status}.")
        return 0

    if not QUEUE_FILE.exists():
        print("No queue file.")
        return 0
    queue = json.loads(QUEUE_FILE.read_text(encoding="utf-8"))
    now = dt.datetime.now(dt.timezone.utc)
    changed = False
    due = None
    for post in sorted(queue.get("posts", []), key=lambda p: p["scheduled_at"]):
        if post.get("posted_at") or post.get("skipped"):
            continue
        when = dt.datetime.fromisoformat(post["scheduled_at"])
        if when > now:
            break
        if now - when > MAX_LATE:
            post["skipped"] = f"too late at {now.isoformat(timespec='minutes')}"
            changed = True
            print(f"Skipped {post['id']} (scheduled {post['scheduled_at']}).")
            continue
        due = post
        break

    if due is None:
        print("Nothing due.")
    elif args.dry_run:
        print(f"Would send {due['id']} ({due['scheduled_at']}):\n\n{linkedin_text(due['text'])}")
    else:
        status = send({"test": False, "id": due["id"], "text": linkedin_text(due["text"]), "url": due["url"],
                       "title": due["title"], "image_url": image_url(due["id"])})
        if status == 0:
            pass  # no webhook configured yet; keep the post for later
        elif 200 <= status < 300:
            due["posted_at"] = now.isoformat(timespec="seconds")
            changed = True
            print(f"Sent {due['id']}, HTTP {status}.")
        else:
            print(f"Webhook answered HTTP {status}; will retry next run.")

    if changed and not args.dry_run:
        QUEUE_FILE.write_text(json.dumps(queue, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
