#!/usr/bin/env python3
"""Stock of ready videos for the daily GitHub Action (tools/autofill.py).

  python3 tools/stock.py status
  python3 tools/stock.py add NNN_slug "<full caption text>"    (video must already exist in videos/ and be QA-passed)
  python3 tools/stock.py add NNN_slug --file caption.txt

The caption is the whole post text: title line, body, optional sign-off, optional service line, hashtags (3-5).
The first line is also the YouTube title (max 100 characters). Items are scheduled in the order they were added.
"""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
F = "stock.json"
sk = json.load(open(F, encoding="utf-8")) if os.path.exists(F) else {"items": []}
cmd = sys.argv[1] if len(sys.argv) > 1 else "status"
if cmd == "status":
    c = {}
    for i in sk["items"]:
        c[i["status"]] = c.get(i["status"], 0) + 1
    print("stock:", c or "empty", "| ready = days of cover still in GitHub (not yet in Buffer)")
elif cmd == "add":
    slug = sys.argv[2]
    text = open(sys.argv[4], encoding="utf-8").read().strip() if len(sys.argv) > 4 and sys.argv[3] == "--file" else sys.argv[3].strip()
    if not os.path.exists(f"videos/{slug}.mp4") or not os.path.exists(f"specs/{slug}.py"):
        sys.exit(f"videos/{slug}.mp4 and specs/{slug}.py must both exist")
    if any(i["spec"] == slug and i["status"] in ("ready", "assigned") for i in sk["items"]):
        sys.exit("already in stock")
    title = text.splitlines()[0]
    if len(title) > 90 or "\u2014" in text or "\u2013" in text:
        sys.exit("title over 90 characters, or contains a dash character")
    sk["items"].append({"spec": slug, "caption": text, "status": "ready", "slot": None})
    json.dump(sk, open(F, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print("added", slug)
