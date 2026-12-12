"""moneyincloud auto-post agent: posts approved reels from queue.yaml to Instagram and YouTube.

Runs on GitHub Actions (cron) or anywhere with Python. No third-party scheduler.

  Instagram : Instagram API with Instagram Login (graph.instagram.com). Instagram has no API scheduling,
              so a reel is published by the run that happens at or just after its time.
  YouTube   : YouTube Data API v3. Uploaded as soon as the entry is approved, set to private with
              publishAt = its time, so YouTube itself releases it on time.

Only entries with `approved: true` are ever posted. What has been posted is recorded in posted.json.

Environment (GitHub secrets):
  IG_USER_ID, IG_ACCESS_TOKEN                     Instagram professional account + long-lived token
  YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN  OAuth client + refresh token (get_youtube_token.py)
  RAW_BASE   public base URL of this folder, e.g. https://raw.githubusercontent.com/moneyincloud/reels/main/autopost
Flags: --dry-run (print what would happen), --only instagram|youtube, --probe-ig <queue id>

Big videos can live as GitHub Release assets instead of git files (keeps the repo small):
an entry with `media_release: <tag>` reads `video` / `yt_video` from
https://github.com/<repo>/releases/download/<tag>/<file>. Covers and story images stay in media/.
Upload with: autopost/upload_media.sh <tag> <files...>
"""
import re
import argparse, datetime as dt, json, os, sys, time
from zoneinfo import ZoneInfo

import requests
import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
IST = ZoneInfo("Asia/Kolkata")
def graph():
    # IG... token = Instagram Login (graph.instagram.com); EAA... token = Unified/Facebook login system-user token (graph.facebook.com)
    tok = os.environ.get("IG_ACCESS_TOKEN", "")
    return "https://graph.facebook.com/v23.0" if tok.startswith("EAA") else "https://graph.instagram.com/v23.0"
LATE_LIMIT = dt.timedelta(hours=6)  # never post an Instagram reel more than 6 h after its slot


def log(*a):
    print(dt.datetime.now(IST).strftime("%Y-%m-%d %H:%M:%S IST"), *a, flush=True)


def load_state():
    p = os.path.join(HERE, "posted.json")
    return json.load(open(p)) if os.path.exists(p) else {}


def save_state(st):
    json.dump(st, open(os.path.join(HERE, "posted.json"), "w"), indent=1, ensure_ascii=False)


REPO = os.environ.get("GITHUB_REPOSITORY", "moneyincloud/reels")


# ---- Hashtags (owner, 12 Dec 2026: "use this hashtag in all the post") ----
# Instagram caps posts and Reels at 5 hashtags since Dec 2025, and YouTube ignores ALL hashtags on a video
# that has more than 15. So every Instagram post gets the best 5 of the owner's list for its topic, and every
# YouTube description gets 15 of them.
OWNER_TAGS = ["#stockmarket", "#sharemarket", "#investment", "#finance", "#stockmarketindia", "#indianstockmarket",
              "#sharemarketindia", "#nifty", "#sensex", "#banknifty", "#nse", "#bse", "#intradaytrading", "#daytrading",
              "#swingtrade", "#stockmarketnews", "#technicalanalysis", "#stockmarketeducation"]
_TOPIC = [  # (words in the caption/id, tags to prefer), checked in order
    (("intraday", "swing trad", "f&o", "options trading", "technical analysis", "breakout"), ["#intradaytrading", "#swingtrade", "#technicalanalysis"]),
    (("bank nifty", "banknifty", "bank stock", "banks"), ["#banknifty"]),
    (("gainers", "losers", "nifty", "sensex", "market today", "this week", "weekly"), ["#nifty", "#sensex", "#stockmarketnews"]),
    (("ipo", "listing", "listed", "results", "dividend", "ballot", "nse", "shares of"), ["#stockmarketnews", "#nse"]),
    (("sip", "salary", "loan", "emi", "tax", "insurance", "gold", "pf", "retire", "crore", "lakh", "budget", "fd"), ["#investment", "#finance", "#stockmarketeducation"]),
]
_HASH = re.compile(r"(?:^|\s)#[\w]+", re.UNICODE)


def ig_tags(entry):
    text = (entry.get("id", "") + " " + entry.get("ig_caption", "")).lower()
    picks = ["#stockmarketindia", "#sharemarket"]
    for words, tags in _TOPIC:
        if any(w in text for w in words):
            picks += [t for t in tags if t not in picks]
    picks += ["#stockmarket", "#investment", "#stockmarketeducation", "#nifty"]
    out = []
    for t in picks:
        if t not in out: out.append(t)
    return out[:5]


def with_tags(caption, tags):
    """Remove any hashtags already in the caption, then add the chosen ones on the last line."""
    body = _HASH.sub("", caption).rstrip()
    return body + "\n\n" + " ".join(tags)


def ig_caption(entry):
    return with_tags(entry["ig_caption"].strip(), ig_tags(entry))


def yt_tags_line():
    return " ".join([t for t in OWNER_TAGS if t not in ("#daytrading", "#swingtrade", "#bse")][:15])

def media_url(entry, name, base):
    """Public URL for a media file: a Release asset if the entry says so and it isn't in git, else the raw git URL."""
    if entry.get("media_release") and not os.path.exists(os.path.join(HERE, "media", name)):
        return f"https://github.com/{REPO}/releases/download/{entry['media_release']}/{name}"
    return f"{base}/media/{name}"


def local_media(entry, name):
    """Local path for a media file, downloading it from the Release first if needed (YouTube upload reads a file)."""
    p = os.path.join(HERE, "media", name)
    if not os.path.exists(p) and entry.get("media_release"):
        url = f"https://github.com/{REPO}/releases/download/{entry['media_release']}/{name}"
        log("downloading", url)
        with requests.get(url, stream=True, timeout=120) as r:
            r.raise_for_status()
            with open(p, "wb") as f:
                for ch in r.iter_content(1 << 20): f.write(ch)
    return p


def when(entry):
    return dt.datetime.strptime(entry["publish_at"], "%Y-%m-%d %H:%M").replace(tzinfo=IST)


# ---------------- Instagram ----------------
def ig_post(entry, dry, trial=False):
    GRAPH = graph()
    uid, tok, base = os.environ["IG_USER_ID"], os.environ["IG_ACCESS_TOKEN"], os.environ["RAW_BASE"].rstrip("/")
    if entry.get("images"):
        return ig_carousel(entry, dry, GRAPH, base)
    params = {"media_type": "REELS", "video_url": media_url(entry, entry['video'], base), "caption": ig_caption(entry),
              "share_to_feed": "true", "access_token": tok}
    if trial:  # Instagram trial reel: shown to non-followers only; graduate it yourself in the app (MANUAL)
        params.pop("share_to_feed"); params["trial_params"] = json.dumps({"graduation_strategy": "MANUAL"})
    if entry.get("cover"):
        params["cover_url"] = f"{base}/media/{entry['cover']}"
    if dry:
        log("DRY instagram container", {k: v for k, v in params.items() if k != "access_token"}); return {"dry": True}
    r = requests.post(f"{GRAPH}/{uid}/media", data=params, timeout=60); r.raise_for_status()
    cid = r.json()["id"]; log("instagram container", cid)
    for _ in range(40):  # up to ~10 min of processing
        time.sleep(15)
        s = requests.get(f"{GRAPH}/{cid}", params={"fields": "status_code,status", "access_token": tok}, timeout=30).json()
        code = s.get("status_code")
        if code == "FINISHED": break
        if code in ("ERROR", "EXPIRED"): raise RuntimeError(f"instagram processing {code}: {s.get('status')}")
    else:
        raise RuntimeError("instagram processing timed out")
    r = requests.post(f"{GRAPH}/{uid}/media_publish", data={"creation_id": cid, "access_token": tok}, timeout=60); r.raise_for_status()
    mid = r.json()["id"]
    info = requests.get(f"{GRAPH}/{mid}", params={"fields": "permalink", "access_token": tok}, timeout=30).json()
    if entry.get("first_comment"):
        c = requests.post(f"{GRAPH}/{mid}/comments", data={"message": entry["first_comment"], "access_token": tok}, timeout=30)
        if not c.ok: log("first comment failed (needs instagram_business_manage_comments):", c.text[:200])
    log("instagram published", info.get("permalink", mid))
    return {"media_id": mid, "permalink": info.get("permalink"), "at": dt.datetime.now(IST).isoformat()}


def ig_wait(GRAPH, cid, tok):
    for _ in range(40):
        time.sleep(10)
        s = requests.get(f"{GRAPH}/{cid}", params={"fields": "status_code,status", "access_token": tok}, timeout=30).json()
        code = s.get("status_code")
        if code == "FINISHED": return
        if code in ("ERROR", "EXPIRED"): raise RuntimeError(f"instagram processing {code}: {s.get('status')}")
    raise RuntimeError("instagram processing timed out")


def ig_story(entry, dry):
    """Instagram Story: the reel's story image (cover + NEW REEL banner). The API cannot add stickers or links."""
    GRAPH = graph(); uid, tok, base = os.environ["IG_USER_ID"], os.environ["IG_ACCESS_TOKEN"], os.environ["RAW_BASE"].rstrip("/")
    url = f"{base}/media/{entry['story']}"
    if dry:
        log("DRY instagram story", url); return {"dry": True}
    r = requests.post(f"{GRAPH}/{uid}/media", data={"media_type": "STORIES", "image_url": url, "access_token": tok}, timeout=60)
    if not r.ok: raise RuntimeError(f"story container failed: {r.text[:300]}")
    cid = r.json()["id"]; ig_wait(GRAPH, cid, tok)
    r = requests.post(f"{GRAPH}/{uid}/media_publish", data={"creation_id": cid, "access_token": tok}, timeout=60)
    if not r.ok: raise RuntimeError(f"story publish failed: {r.text[:300]}")
    log("instagram story published", r.json()["id"])
    return {"media_id": r.json()["id"], "at": dt.datetime.now(IST).isoformat()}


def ig_carousel(entry, dry, GRAPH, base):
    uid, tok = os.environ["IG_USER_ID"], os.environ["IG_ACCESS_TOKEN"]
    urls = [f"{base}/media/{x}" for x in entry["images"]]
    if dry:
        log("DRY instagram carousel", len(urls), "images", urls[0]); return {"dry": True}
    kids = []
    for u in urls:
        r = requests.post(f"{GRAPH}/{uid}/media", data={"image_url": u, "is_carousel_item": "true", "access_token": tok}, timeout=60)
        if not r.ok: raise RuntimeError(f"carousel item failed: {r.text[:300]}")
        kids.append(r.json()["id"]); ig_wait(GRAPH, kids[-1], tok)
    r = requests.post(f"{GRAPH}/{uid}/media", data={"media_type": "CAROUSEL", "children": ",".join(kids),
                      "caption": ig_caption(entry), "access_token": tok}, timeout=60)
    if not r.ok: raise RuntimeError(f"carousel container failed: {r.text[:300]}")
    cid = r.json()["id"]; ig_wait(GRAPH, cid, tok)
    r = requests.post(f"{GRAPH}/{uid}/media_publish", data={"creation_id": cid, "access_token": tok}, timeout=60)
    if not r.ok: raise RuntimeError(f"publish failed: {r.text[:300]}")
    mid = r.json()["id"]
    info = requests.get(f"{GRAPH}/{mid}", params={"fields": "permalink", "access_token": tok}, timeout=30).json()
    if entry.get("first_comment"):
        c = requests.post(f"{GRAPH}/{mid}/comments", data={"message": entry["first_comment"], "access_token": tok}, timeout=30)
        if not c.ok: log("first comment failed:", c.text[:200])
    log("instagram carousel published", info.get("permalink", mid))
    return {"media_id": mid, "permalink": info.get("permalink"), "at": dt.datetime.now(IST).isoformat()}


# ---------------- YouTube ----------------
def yt_service():
    from google.oauth2.credentials import Credentials
    from googleapiclient.discovery import build
    creds = Credentials(None, refresh_token=os.environ["YT_REFRESH_TOKEN"], token_uri="https://oauth2.googleapis.com/token",
                        client_id=os.environ["YT_CLIENT_ID"], client_secret=os.environ["YT_CLIENT_SECRET"],
                        scopes=["https://www.googleapis.com/auth/youtube.upload"])
    return build("youtube", "v3", credentials=creds, cache_discovery=False)


YT_FOOTER = ("🔔 Subscribe for a new episode every week:\n"
             "MON · Upcoming IPOs explained\nWED · IPO listing report (issue price vs listing day)\n"
             "FRI · Animal Friday money lesson + weekly market recap\nSAT · Top 10 gainers & losers (large, mid, small caps)")


def yt_post(entry, dry):
    t = when(entry)
    status = {"privacyStatus": "public", "selfDeclaredMadeForKids": False}
    if t > dt.datetime.now(IST) + dt.timedelta(minutes=15):  # let YouTube release it at the slot
        status = {"privacyStatus": "private", "publishAt": t.astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                  "selfDeclaredMadeForKids": False}
    desc = with_tags(entry.get("yt_description", "").strip(), yt_tags_line().split())
    if not entry.get("yt_long") and "Subscribe" not in desc:
        desc += "\n\n" + YT_FOOTER
    desc = desc.replace("<", "less than ").replace(">", "more than ")  # YouTube rejects angle brackets
    body = {"snippet": {"title": entry["yt_title"].replace("<", "").replace(">", "")[:100], "description": desc,
                        "tags": entry.get("yt_tags", []), "categoryId": "27"},  # 27 = Education
            "status": status}
    if dry:
        log("DRY youtube upload", body["snippet"]["title"], status); return {"dry": True}
    from googleapiclient.http import MediaFileUpload
    yt = yt_service()
    req = yt.videos().insert(part="snippet,status", body=body,
                             media_body=MediaFileUpload(local_media(entry, entry.get("yt_video") or entry["video"]), chunksize=8 * 1024 * 1024, resumable=True))
    resp = None
    while resp is None:
        _, resp = req.next_chunk()
    vid = resp["id"]
    if entry.get("cover"):
        try:
            yt.thumbnails().set(videoId=vid, media_body=MediaFileUpload(os.path.join(HERE, "media", entry["cover"]))).execute()
        except Exception as e:  # custom thumbnails need a verified channel
            log("thumbnail skipped:", str(e)[:160])
    log("youtube uploaded", vid, status.get("publishAt", "public now"))
    url = f"https://www.youtube.com/watch?v={vid}" if entry.get("yt_long") else f"https://youtube.com/shorts/{vid}"
    return {"video_id": vid, "url": url, "publish_at": status.get("publishAt"), "at": dt.datetime.now(IST).isoformat()}


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--dry-run", action="store_true"); ap.add_argument("--only", choices=["instagram", "youtube"])
    ap.add_argument("--wait-minutes", type=int, default=0, help="sleep until an Instagram slot due within N minutes, then post on time")
    ap.add_argument("--check-ig", action="store_true", help="read-only: confirm the Instagram token + user ID work (posts nothing)")
    ap.add_argument("--probe-ig", metavar="QUEUE_ID", help="make an Instagram reel container for this entry and wait until it is processed, but NEVER publish it (tests the video URL)")
    a = ap.parse_args()
    if a.probe_ig:
        e = next(x for x in (yaml.safe_load(open(os.path.join(HERE, "queue.yaml"))) or []) if x["id"] == a.probe_ig)
        GRAPH = graph(); uid, tok, base = os.environ["IG_USER_ID"], os.environ["IG_ACCESS_TOKEN"], os.environ["RAW_BASE"].rstrip("/")
        url = media_url(e, e["video"], base); log("probe video_url", url)
        r = requests.post(f"{GRAPH}/{uid}/media", data={"media_type": "REELS", "video_url": url, "share_to_feed": "false",
                          "access_token": tok}, timeout=60)
        if not r.ok: log("PROBE FAILED at container:", r.text[:300]); sys.exit(1)
        cid = r.json()["id"]
        try:
            ig_wait(GRAPH, cid, tok); log("PROBE OK: Instagram fetched and processed the video (container", cid, "not published; it expires in 24 h)")
        except Exception as ex:
            log("PROBE FAILED:", str(ex)[:300]); sys.exit(1)
        return
    if a.check_ig:
        st = load_state()
        if not os.environ.get("IG_ACCESS_TOKEN") or not os.environ.get("IG_USER_ID"):
            res = {"ok": False, "error": "IG_ACCESS_TOKEN or IG_USER_ID secret missing"}
        else:
            r = requests.get(f"{graph()}/{os.environ['IG_USER_ID']}", params={"fields": "username,media_count",
                             "access_token": os.environ["IG_ACCESS_TOKEN"]}, timeout=30)
            j = r.json()
            res = {"ok": r.ok, "username": j.get("username"), "media_count": j.get("media_count"),
                   "error": (j.get("error") or {}).get("message"), "api": graph()}
        res["at"] = dt.datetime.now(IST).isoformat(); log("instagram check:", res)
        st.setdefault("_ig_check", {})[res["at"]] = res; save_state(st); return
    queue = yaml.safe_load(open(os.path.join(HERE, "queue.yaml"))) or []
    st = load_state(); now = dt.datetime.now(IST); failed = False
    if a.wait_minutes:
        due = [when(e) for e in queue if e.get("approved") and "instagram" in e.get("platforms", [])
               and "instagram" not in st.get(e["id"], {}) and now < when(e) <= now + dt.timedelta(minutes=a.wait_minutes)]
        if due:
            t = min(due); log("waiting until", t.strftime("%H:%M IST"), "for the Instagram slot")
            time.sleep(max(0, (t - dt.datetime.now(IST)).total_seconds()) + 5); now = dt.datetime.now(IST)
    for e in queue:
        if not e.get("approved"):
            continue
        key = e["id"]; done = st.setdefault(key, {})
        for plat in e.get("platforms", ["instagram", "youtube"]):
            if a.only and plat != a.only or plat in done:
                continue
            t = when(e)
            if plat == "instagram_story":  # goes out story_delay_min (default 60) after the reel
                t = t + dt.timedelta(minutes=e.get("story_delay_min", 60))
            if plat == "instagram_trial":
                continue  # trial copies switched off 1 Dec 2026 (they got 0-1 views and look like duplicates)
            if plat in ("instagram", "instagram_trial", "instagram_story"):
                if now < t: continue
                if now - t > LATE_LIMIT:
                    log(f"{key}: instagram slot missed by more than 6 h, skipped (re-date it in queue.yaml)"); continue
            try:
                res = (ig_post(e, a.dry_run) if plat == "instagram" else ig_post(e, a.dry_run, trial=True)
                       if plat == "instagram_trial" else ig_story(e, a.dry_run) if plat == "instagram_story" else yt_post(e, a.dry_run))
                if not a.dry_run: done[plat] = res; save_state(st)
            except Exception as ex:
                failed = True; log(f"{key}: {plat} FAILED:", str(ex)[:400])
    if not a.dry_run and not a.only == "instagram" and os.environ.get("YT_REFRESH_TOKEN"):
        fix_thumbs(queue, st)
    sys.exit(1 if failed else 0)


def fix_thumbs(queue, st):
    """Set the custom cover on every uploaded YouTube video once, and record the result (youtube_thumb)."""
    from googleapiclient.http import MediaFileUpload
    yt = None
    for e in queue:
        rec = st.get(e["id"], {})
        if "youtube" not in rec or "youtube_thumb" in rec or not e.get("cover"):
            continue
        yt = yt or yt_service()
        try:
            yt.thumbnails().set(videoId=rec["youtube"]["video_id"],
                                media_body=MediaFileUpload(os.path.join(HERE, "media", e["cover"]), mimetype="image/jpeg")).execute()
            rec["youtube_thumb"] = {"ok": True, "at": dt.datetime.now(IST).isoformat()}; save_state(st)
            log(e["id"], "youtube thumbnail set")
        except Exception as ex:  # e.g. 429 rate limit: not recorded, so the next run retries
            log(e["id"], "youtube thumbnail not set yet:", str(ex)[:200])


if __name__ == "__main__":
    main()
