#!/usr/bin/env python3
"""Queue top-up for Motivation Reclaimed through the Buffer GraphQL API.

Runs in GitHub Actions (.github/workflows/queue-topup.yml). It costs NO Claude usage.
Claude makes a stock of ready videos once a week (Friday night) and lists them in stock.json (tools/stock.py).
Every day this script tops the Buffer queue up from that stock (up to Buffer's 10-per-channel cap, one post a day at
12:00 UK on Instagram, TikTok and YouTube). If the stock is empty it falls back to RECYCLE mode: it re-renders the
oldest-used specs with a fresh caption from captions_bank.json, only when under 48 hours are queued.

Env: BUFFER_API_KEY (repo secret), DRY_RUN=1 (only read Buffer and print the plan), FORCE=1 (skip the healthy check),
     MOCK_POSTS=1 (offline test, pretends the queue is empty, never touches the network).
"""
import os, sys, re, json, glob, time, subprocess, datetime as dt, urllib.request, urllib.error
from zoneinfo import ZoneInfo

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
API = "https://api.buffer.com"
ORG = "6b1c67c238776703a7611413"
# YouTube is NOT posted through Buffer any more (Buffer Free plan refuses automatic YouTube posts, owner 30 Dec 2026).
# YouTube goes through the Metricool connector, scheduled by Claude in the weekly runs (see CLAUDE.md).
CHANNELS = {"instagram": "6b1c683f5ead0a865d9d057f", "tiktok": "6b1c68875ead0a865d9d0938"}
YT_ID = "6b1c6aa85ead0a865d9d21ba"
REPO = "reclaivo/motivationreclaimed"
LONDON = ZoneInfo("Europe/London")
UTC = dt.timezone.utc
SLOT_HOURS = (12,)       # ONCE A DAY at 12:00 UK (owner, 15 Dec 2026; YouTube allows one post a day)
MAX_PER_CHANNEL = 10      # Buffer free plan
HEALTHY_HOURS = 48        # act only if some channel has less than this queued (once a day: 2 posts ahead)
FILL_DAYS_AHEAD = 3       # RECYCLE mode only: fill up to the 12:00 slot of today + 3 days
STOCK_DAYS_AHEAD = 9      # STOCK mode: fill up to today + 9 days (10 posts per channel is the Buffer cap)
STOCK_FILE = "stock.json"
MIN_REUSE_DAYS = 14       # never reuse a spec used within this many days (oldest-used first anyway)
STATE_FILE = "autofill_state.json"
DRY = os.environ.get("DRY_RUN") == "1"
FORCE = os.environ.get("FORCE") == "1"
MOCK = os.environ.get("MOCK_POSTS") == "1"


def log(*a):
    print(*a, flush=True)


# ---------------------------------------------------------------- Buffer API
def gql(query, variables=None):
    key = os.environ.get("BUFFER_API_KEY", "").strip()
    if not key:
        sys.exit("BUFFER_API_KEY is not set. Add it as a repository secret (Settings > Secrets and variables > Actions).")
    body = json.dumps({"query": query, "variables": variables or {}}).encode()
    req = urllib.request.Request(API, data=body, method="POST", headers={
        "Content-Type": "application/json", "Authorization": "Bearer " + key, "User-Agent": "motivationreclaimed-autofill/1.0"})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                out = json.loads(r.read().decode())
            break
        except urllib.error.HTTPError as e:
            txt = e.read().decode(errors="replace")[:400]
            if e.code in (429, 500, 502, 503) and attempt < 2:
                time.sleep(20 * (attempt + 1)); continue
            sys.exit(f"Buffer API HTTP {e.code}: {txt}")
        except urllib.error.URLError as e:
            if attempt < 2:
                time.sleep(10); continue
            sys.exit(f"Buffer API unreachable: {e}")
    if out.get("errors"):
        sys.exit("Buffer API error: " + json.dumps(out["errors"])[:600])
    return out["data"]


def fetch_scheduled():
    """-> {channel_name: [aware datetimes]} of posts currently scheduled."""
    res = {c: [] for c in CHANNELS}
    if MOCK:
        return res
    by_id = {v: k for k, v in CHANNELS.items()}
    after = None
    for _ in range(10):
        arg = f'after: "{after}", ' if after else ""
        q = ('query { posts(%sfirst: 100, input: {organizationId: "%s", filter: {status: [scheduled]}}) '
             '{ pageInfo { hasNextPage endCursor } edges { node { id channelId dueAt } } } }') % (arg, ORG)
        p = gql(q)["posts"]
        for e in p["edges"]:
            n = e["node"]
            if n.get("channelId") in by_id and n.get("dueAt"):
                res[by_id[n["channelId"]]].append(parse_iso(n["dueAt"]))
        if not p["pageInfo"]["hasNextPage"]:
            break
        after = p["pageInfo"]["endCursor"]
    return res


def parse_iso(s):
    s = s.replace("Z", "+00:00")
    d = dt.datetime.fromisoformat(s)
    return d if d.tzinfo else d.replace(tzinfo=UTC)


def create_post(channel, due, text, video_url, title):
    meta = {}
    if channel == "instagram":
        meta = {"instagram": {"type": "reel", "shouldShareToFeed": True}}
    elif channel == "youtube":
        meta = {"youtube": {"type": "short", "title": title[:100], "categoryId": "22"}}
    inp = {"channelId": CHANNELS[channel], "schedulingType": "automatic", "mode": "customScheduled",
           "dueAt": due.astimezone(UTC).strftime("%Y-%m-%dT%H:%M:%S.000Z"), "text": text,
           "assets": [{"video": {"url": video_url}}]}
    if meta:
        inp["metadata"] = meta
    q = ("mutation CreatePost($input: CreatePostInput!) { createPost(input: $input) { "
         "... on PostActionSuccess { post { id dueAt } } ... on MutationError { message } } }")
    r = gql(q, {"input": inp})["createPost"]
    if "post" in r and r["post"]:
        return r["post"]["id"]
    raise RuntimeError(r.get("message", str(r)))


# ---------------------------------------------------------------- planning
def slots_between(now, last_day_offset):
    """UK 12:00 slots (once a day) as UTC datetimes, from now+90min to the 12:00 slot of today+offset."""
    today = now.astimezone(LONDON).date()
    end = dt.datetime.combine(today + dt.timedelta(days=last_day_offset), dt.time(12, 0), tzinfo=LONDON).astimezone(UTC)
    out = []
    for i in range(0, last_day_offset + 2):
        day = today + dt.timedelta(days=i)
        for h in SLOT_HOURS:
            t = dt.datetime.combine(day, dt.time(h, 0), tzinfo=LONDON).astimezone(UTC)
            if now + dt.timedelta(minutes=90) <= t <= end:
                out.append(t)
    return out


def has_slot(times, slot):
    return any(abs((t - slot).total_seconds()) < 600 for t in times)


def plan(now, existing, days_ahead=FILL_DAYS_AHEAD):
    """Returns [(slot, [channels missing it])] respecting the 10-per-channel cap."""
    count = {c: len(v) for c, v in existing.items()}
    out = []
    for s in slots_between(now, days_ahead):
        miss = [c for c in CHANNELS if not has_slot(existing[c], s) and count[c] < MAX_PER_CHANNEL]
        if miss:
            for c in miss:
                count[c] += 1
            out.append((s, miss))
    return out


def is_healthy(now, existing):
    for c in CHANNELS:
        last = max(existing[c]) if existing[c] else None
        if last is None or last < now + dt.timedelta(hours=HEALTHY_HOURS):
            return False
    return True


# ---------------------------------------------------------------- posted.md, state, specs
LINE = re.compile(r"^(\d{3}) \| ([a-z0-9_]+) \|.*?(\d{4}-\d{2}-\d{2})T(\d{2}:\d{2})")


def last_used():
    """spec number -> latest datetime it was posted or scheduled (from posted.md)."""
    res = {}
    for line in open("posted.md", encoding="utf-8"):
        if "REMOVED" in line:
            continue
        m = LINE.match(line)
        if m:
            d = dt.datetime.fromisoformat(f"{m.group(3)}T{m.group(4)}:00").replace(tzinfo=UTC)
            n = int(m.group(1))
            res[n] = max(res.get(n, d), d)
    return res


def load_stock():
    if os.path.exists(STOCK_FILE):
        return json.load(open(STOCK_FILE, encoding="utf-8"))
    return {"items": []}


def save_stock(sk):
    json.dump(sk, open(STOCK_FILE, "w", encoding="utf-8"), indent=1, ensure_ascii=False)


def stock_specs(sk):
    """spec numbers that belong to the stock and are not yet scheduled (never recycle these)."""
    return {int(i["spec"][:3]) for i in sk["items"] if i["status"] in ("ready", "assigned")}


def load_state():
    if os.path.exists(STATE_FILE):
        return json.load(open(STATE_FILE))
    return {"slots": {}, "used_captions": [], "last_signoff": None, "last_service": False, "service_i": 0}


def save_state(st):
    json.dump(st, open(STATE_FILE, "w"), indent=1)


def spec_files():
    out = {}
    for f in sorted(glob.glob("specs/[0-9][0-9][0-9]_*.py")):
        n = int(os.path.basename(f)[:3])
        if n >= 31:
            out[n] = f
    return out


def pick_specs(count, now, st, sk):
    used = last_used()
    reserved = {int(v["spec"][:3]) for v in st["slots"].values()} | stock_specs(sk)
    cands = []
    for n, f in spec_files().items():
        if n in reserved:
            continue
        lu = used.get(n, dt.datetime(2000, 1, 1, tzinfo=UTC))
        if lu <= now - dt.timedelta(days=MIN_REUSE_DAYS):
            cands.append((lu, n, f))
    cands.sort()
    return [(n, f) for _, n, f in cands[:count]]


def pick_caption(st, bank):
    """Next unused caption; never the same sign-off twice in a row, never two service lines in a row."""
    used = set(st["used_captions"])
    pool = [c for c in bank["captions"] if c["id"] not in used]
    if not pool:
        st["used_captions"] = []
        pool = list(bank["captions"])
    for c in pool:
        if c["signoff"] and c["signoff"] == st["last_signoff"]:
            continue
        if c["service"] and st["last_service"]:
            continue
        return c
    return pool[0]


def build_caption(c, st, bank):
    parts = [c["title"]]
    if c["body"]:
        parts.append(c["body"])
    if c["signoff"]:
        parts.append(c["signoff"])
    if c["service"]:
        sl = bank["service_lines"]
        parts.append(sl[st["service_i"] % len(sl)])
        st["service_i"] += 1
    parts.append(" ".join(c["tags"]))
    return "\n\n".join(parts)


# ---------------------------------------------------------------- render + checks
def render_and_check(f):
    slug = os.path.splitext(os.path.basename(f))[0]
    out = f"videos/{slug}.mp4"
    if not os.path.exists(out):
        log("rendering", f)
        subprocess.run([sys.executable, "make_sketch.py", f], check=True)
    info = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=width,height:format=duration", "-of", "csv=p=0", out],
                          capture_output=True, text=True).stdout.split()
    ok = "1080,1920" in " ".join(info) and any(8.0 <= float(x) <= 10.0 for x in re.findall(r"\d+\.\d+", " ".join(info)))
    if not ok:
        raise RuntimeError(f"QA failed (size or length) for {out}: {info}")
    from PIL import Image, ImageStat
    for t in (0.0, 2.0, 4.5, 7.0, 9.0):
        png = f"/tmp/qa_{slug}_{t}.png"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(t), "-i", out, "-frames:v", "1", png], check=True)
        if ImageStat.Stat(Image.open(png).convert("L")).mean[0] < 0.8:
            raise RuntimeError(f"QA failed (empty frame at {t}s) for {out}")
    log("QA passed:", out)
    return out


def git(*args, check=True):
    return subprocess.run(["git", *args], check=check, capture_output=True, text=True)


def wait_for_url(urls):
    for attempt in range(8):
        for u in urls:
            try:
                req = urllib.request.Request(u, headers={"Range": "bytes=0-1", "User-Agent": "motivationreclaimed-autofill/1.0"})
                with urllib.request.urlopen(req, timeout=30) as r:
                    if r.status in (200, 206):
                        return u
            except Exception:
                pass
        time.sleep(30)
    return None


# ---------------------------------------------------------------- main
def heal_youtube(now, existing, st):
    """Self-heal (20-29 Dec 2026): Buffer's YouTube daily limit is a rolling 24 hours, so a post that sits exactly 24 h
    after the previous one sometimes errors ("would go over this channel's daily posting limit"; seen 15, 17, 19, 29 Dec).
    This re-queues the same video (same caption) on YouTube ONLY, one day after YouTube's last queued slot, so the video is
    never lost and nothing cascades. Instagram and TikTok are untouched. Never raises: a failure here must not stop the top-up."""
    if MOCK:
        return
    try:
        st.setdefault("healed", [])
        q = ('query { posts(first: 20, input: {organizationId: "%s", filter: {status: [error], channelIds: ["%s"]}}) '
             '{ edges { node { id dueAt text error { message } } } } }') % (ORG, YT_ID)
        for e in gql(q)["posts"]["edges"]:
            n = e["node"]
            msg = ((n.get("error") or {}).get("message") or "").lower()
            if "daily posting limit" not in msg or n["id"] in st["healed"] or not n.get("dueAt"):
                continue
            due = parse_iso(n["dueAt"])
            if due < now - dt.timedelta(days=3):
                continue
            key = due.strftime("%Y-%m-%dT%H:%M:%SZ")
            a = st["slots"].get(key)
            if not a or not os.path.exists(f"videos/{a['spec']}.mp4"):
                log(f"HEAL skipped {n['id']}: no spec or video file for {key}"); continue
            yt = existing["youtube"]
            if len(yt) >= MAX_PER_CHANNEL:
                log("HEAL skipped: YouTube queue at the 10 cap"); continue
            last = max(yt) if yt else now
            day = last.astimezone(LONDON).date() + dt.timedelta(days=1)
            new = dt.datetime.combine(day, dt.time(12, 0), tzinfo=LONDON).astimezone(UTC)
            log(f"HEAL {n['id']} ({a['spec']}) failed on the daily limit -> YouTube only at {new.isoformat()}")
            if DRY:
                continue
            sha = git("rev-parse", "HEAD").stdout.strip()
            rel = f"videos/{a['spec']}.mp4"
            url = wait_for_url([f"https://cdn.jsdelivr.net/gh/{REPO}@{sha}/{rel}", f"https://raw.githubusercontent.com/{REPO}/{sha}/{rel}"])
            if not url:
                log("HEAL skipped: video URL not reachable"); continue
            pid = create_post("youtube", new, a["caption"], url, a["caption"].splitlines()[0])
            st["healed"].append(n["id"])
            yt.append(new)
            log(f"HEAL scheduled youtube {new.isoformat()} -> {pid}")
    except BaseException as ex:  # never stop the top-up
        log("HEAL failed (ignored):", repr(ex)[:300])


YT_BLOCKED = False


def main():
    global YT_BLOCKED
    now = dt.datetime.now(UTC)
    sk = load_stock()
    ready = [i for i in sk["items"] if i["status"] == "ready"]
    use_stock = bool(ready) or any(i["status"] == "assigned" for i in sk["items"])
    log(f"stock: {len(ready)} ready, {sum(i['status']=='assigned' for i in sk['items'])} assigned, "
        f"{sum(i['status']=='scheduled' for i in sk['items'])} scheduled")
    existing = fetch_scheduled()
    log("queue per channel:", {c: len(v) for c, v in existing.items()},
        "| last:", {c: (max(v).isoformat() if v else None) for c, v in existing.items()})
    st0 = load_state()
    n_healed = len(st0.get("healed", []))
    # heal_youtube disabled: YouTube is handled through Metricool
    if not DRY and len(st0.get("healed", [])) != n_healed:
        save_state(st0)  # commit at once so a later run never heals the same post twice
        git("config", "user.name", "motivationreclaimed-bot")
        git("config", "user.email", "mr@reclaivo.com")
        git("add", STATE_FILE)
        if git("diff", "--cached", "--quiet", check=False).returncode:
            git("commit", "-m", "Queue top-up: YouTube daily limit heal")
            git("pull", "--rebase", "origin", "main")
            git("push", "origin", "HEAD:main")
    if not use_stock and not FORCE and is_healthy(now, existing):
        log("Queue is healthy (48 h or more queued on every channel) and the stock is empty. Nothing to do.")
        return
    todo = plan(now, existing, STOCK_DAYS_AHEAD if use_stock else FILL_DAYS_AHEAD)
    if not todo:
        log("Queue is short but every slot up to the horizon is filled or at the 10-post cap. Nothing to do.")
        return
    bank = json.load(open("captions_bank.json", encoding="utf-8"))
    st = load_state()
    # assign a spec + caption to each slot (reuse an earlier assignment after a partial failure)
    new_slots = [s for s, _ in todo if s.strftime("%Y-%m-%dT%H:%M:%SZ") not in st["slots"]]
    new_slots.sort()
    # 1) stock first, in order
    for s in list(new_slots):
        item = next((i for i in sk["items"] if i["status"] == "ready"), None)
        if not item:
            break
        key = s.strftime("%Y-%m-%dT%H:%M:%SZ")
        st["slots"][key] = {"spec": item["spec"], "caption": item["caption"], "logged": False, "stock": True}
        item["status"], item["slot"] = "assigned", key
        new_slots.remove(s)
    # 2) recycle only for the first FILL_DAYS_AHEAD days if the stock ran out
    horizon = now + dt.timedelta(days=FILL_DAYS_AHEAD + 1)
    new_slots = [s for s in new_slots if s <= horizon]
    specs = pick_specs(len(new_slots), now, st, sk)
    if len(specs) < len(new_slots):
        log(f"Only {len(specs)} reusable specs available for {len(new_slots)} new slots; planning fewer.")
    for s, (n, f) in zip(new_slots, specs):
        c = pick_caption(st, bank)
        text = build_caption(c, st, bank)
        st["used_captions"].append(c["id"])
        st["last_signoff"] = c["signoff"] or None
        st["last_service"] = bool(c["service"])
        st["slots"][s.strftime("%Y-%m-%dT%H:%M:%SZ")] = {"spec": os.path.basename(f)[:-3], "caption": text, "logged": False}
    work = [(s, ch) for s, ch in todo if s.strftime("%Y-%m-%dT%H:%M:%SZ") in st["slots"]]
    for s, ch in work:
        a = st["slots"][s.strftime("%Y-%m-%dT%H:%M:%SZ")]
        log(f"PLAN {s.isoformat()} -> {a['spec']} on {','.join(ch)}\n   {a['caption'].splitlines()[0]}")
    if DRY:
        log("DRY RUN: nothing rendered, committed or posted.")
        return
    if not work:
        return
    # render + QA
    for s, _ in work:
        render_and_check(f"specs/{st['slots'][s.strftime('%Y-%m-%dT%H:%M:%SZ')]['spec']}.py")
    # commit + push so the videos have a public pinned URL
    save_state(st); save_stock(sk)
    git("config", "user.name", "motivationreclaimed-bot")
    git("config", "user.email", "mr@reclaivo.com")
    git("add", "videos", STATE_FILE, STOCK_FILE)
    if git("diff", "--cached", "--quiet", check=False).returncode:
        git("commit", "-m", "Queue top-up: render recycled videos")
        git("pull", "--rebase", "origin", "main")
        git("push", "origin", "HEAD:main")
    sha = git("rev-parse", "HEAD").stdout.strip()
    errors = []
    for s, channels in work:
        key = s.strftime("%Y-%m-%dT%H:%M:%SZ")
        a = st["slots"][key]
        rel = f"videos/{a['spec']}.mp4"
        url = wait_for_url([f"https://cdn.jsdelivr.net/gh/{REPO}@{sha}/{rel}", f"https://raw.githubusercontent.com/{REPO}/{sha}/{rel}"])
        if not url:
            errors.append(f"{rel}: video URL not reachable"); continue
        title = a["caption"].splitlines()[0]
        for ch in channels:
            if ch == "youtube" and YT_BLOCKED:
                continue
            try:
                pid = create_post(ch, s, a["caption"], url, title)
                log(f"scheduled {ch} {key} {a['spec']} -> {pid}")
            except Exception as e:
                if ch == "youtube" and "not available on the free plan" in str(e).lower():
                    YT_BLOCKED = True  # Buffer Free plan no longer allows automatic YouTube posts: skip YouTube, keep IG and TikTok going
                    log("YOUTUBE UNAVAILABLE (Buffer Free plan refuses automatic YouTube posts). Skipping YouTube; Instagram and TikTok continue.")
                    continue
                errors.append(f"{ch} {key}: {e}"); log("FAILED", ch, key, e)
    # log to posted.md (only slots that had no errors)
    bad = " ".join(errors)
    lines = []
    for s, _ in work:
        key = s.strftime("%Y-%m-%dT%H:%M:%SZ")
        a = st["slots"][key]
        if not a["logged"] and key not in bad:
            kind = "STOCK" if a.get("stock") else "RECYCLE"
            lines.append(f"{a['spec'][:3]} | {a['spec'][4:]} | {kind} | {key} | auto top-up via Buffer API (GitHub Action)")
            a["logged"] = True
            for i in sk["items"]:
                if i.get("slot") == key:
                    i["status"] = "scheduled"
    if lines:
        with open("posted.md", "a", encoding="utf-8") as fh:
            fh.write("\n".join(lines) + "\n")
    # housekeeping: drop videos whose last slot is more than 3 days old
    used = last_used()
    for v in glob.glob("videos/*.mp4"):
        n = int(os.path.basename(v)[:3])
        if n in used and n not in stock_specs(sk) and used[n] < now - dt.timedelta(days=3):
            git("rm", "-q", "-f", v, check=False)
    save_state(st); save_stock(sk)
    git("add", "posted.md", STATE_FILE, STOCK_FILE)
    if git("diff", "--cached", "--quiet", check=False).returncode:
        git("commit", "-m", "Queue top-up: log recycled posts")
        git("pull", "--rebase", "origin", "main")
        git("push", "origin", "HEAD:main")
    if errors:
        sys.exit("Finished with errors:\n" + "\n".join(errors))
    log("Done.")


if __name__ == "__main__":
    main()
