#!/usr/bin/env python3
"""Append a YouTube Short to youtube_queue.json. The Zapier MR workflow uploads it at 12:00 UK on that date.
Usage: python3 tools/yt_queue.py YYYY-MM-DD NNN_slug "<title under 100 chars>" "<caption>"
The video URL is pinned to the latest commit that contains videos/NNN_slug.mp4 (commit and push the video first)."""
import json, subprocess, sys
date, slug, title, caption = sys.argv[1:5]
sha = subprocess.check_output(["git", "log", "-n1", "--format=%H", "--", f"videos/{slug}.mp4"], text=True).strip()
if not sha:
    sys.exit("video not committed yet")
q = json.load(open("youtube_queue.json"))
if any(e["date"] == date for e in q):
    sys.exit(f"{date} already queued")
q.append({"date": date, "title": title[:100], "caption": caption,
          "video_url": f"https://cdn.jsdelivr.net/gh/reclaivo/motivationreclaimed@{sha}/videos/{slug}.mp4"})
q.sort(key=lambda e: e["date"])
json.dump(q, open("youtube_queue.json", "w"), indent=1)
print("queued", date, slug)
