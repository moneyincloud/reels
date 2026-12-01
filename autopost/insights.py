"""Read-only stats report for @moneyincloud (Instagram + YouTube). Posts nothing, changes nothing.
Prints one JSON blob between INSIGHTS_JSON markers for the session to read from the run log."""
import os, json, datetime as dt, requests
from post import graph, yt_service

out = {"ig": {}, "yt": {}, "errors": []}
G = graph(); uid, tok = os.environ.get("IG_USER_ID"), os.environ.get("IG_ACCESS_TOKEN")
now = dt.datetime.utcnow(); since = int((now - dt.timedelta(days=28)).timestamp()); until = int(now.timestamp())


def g(path, **p):
    p["access_token"] = tok; r = requests.get(f"{G}/{path}", params=p, timeout=60)
    j = r.json()
    if "error" in j: raise RuntimeError(j["error"].get("message"))
    return j


try:
    out["ig"]["account"] = g(uid, fields="username,followers_count,follows_count,media_count")
    acc = {}
    for m in ["reach", "views", "profile_views", "accounts_engaged", "total_interactions", "follows_and_unfollows", "saves", "shares", "website_clicks"]:
        try:
            j = g(f"{uid}/insights", metric=m, period="day", metric_type="total_value", since=since, until=until,
                  **({"breakdown": "follow_type"} if m in ("views", "reach") else {}))
            acc[m] = j["data"][0]["total_value"]
        except Exception as e:
            acc[m] = f"n/a: {e}"[:160]
    out["ig"]["last_28_days"] = acc
    media, url, p = [], f"{uid}/media", {"fields": "id,caption,timestamp,media_product_type,media_type,permalink,like_count,comments_count", "limit": 50}
    j = g(url, **p); media = j.get("data", [])
    rows = []
    for m in media:
        if m["timestamp"] < (now - dt.timedelta(days=30)).strftime("%Y-%m-%d"): continue
        reel = m.get("media_product_type") == "REELS"
        mets = "views,reach,saved,shares,total_interactions,follows,profile_visits" + (",ig_reels_avg_watch_time" if reel else "")
        ins = {}
        for chunk in mets.split(","):
            try:
                ins[chunk] = g(f"{m['id']}/insights", metric=chunk)["data"][0]["values"][0]["value"]
            except Exception as e:
                ins[chunk] = None
        rows.append({"t": m["timestamp"][:16], "type": m.get("media_product_type"), "url": m.get("permalink"),
                     "cap": (m.get("caption") or "")[:70].replace("\n", " "), "likes": m.get("like_count"), "comments": m.get("comments_count"), **ins})
    out["ig"]["posts_30d"] = rows
except Exception as e:
    out["errors"].append(f"ig: {e}")

try:
    yt = yt_service()
    ch = yt.channels().list(part="statistics,snippet,contentDetails", mine=True).execute()["items"][0]
    out["yt"]["channel"] = {"title": ch["snippet"]["title"], **ch["statistics"]}
    up = ch["contentDetails"]["relatedPlaylists"]["uploads"]
    ids = [i["contentDetails"]["videoId"] for i in yt.playlistItems().list(part="contentDetails", playlistId=up, maxResults=50).execute()["items"]]
    vs = yt.videos().list(part="statistics,snippet,contentDetails,status", id=",".join(ids)).execute()["items"]
    out["yt"]["videos"] = [{"t": v["snippet"]["publishedAt"][:16], "title": v["snippet"]["title"][:70], "dur": v["contentDetails"]["duration"],
                            "privacy": v["status"]["privacyStatus"], **{k: v["statistics"].get(k) for k in ("viewCount", "likeCount", "commentCount")}} for v in vs]
except Exception as e:
    out["errors"].append(f"yt: {e}"[:300])
try:
    from googleapiclient.discovery import build
    ya = build("youtubeAnalytics", "v2", credentials=yt._http.credentials, cache_discovery=False)
    end = now.strftime("%Y-%m-%d"); st = (now - dt.timedelta(days=28)).strftime("%Y-%m-%d")
    out["yt"]["traffic"] = ya.reports().query(ids="channel==MINE", startDate=st, endDate=end, metrics="views,averageViewPercentage,averageViewDuration",
                                              dimensions="insightTrafficSourceType", sort="-views").execute().get("rows")
    out["yt"]["by_video"] = ya.reports().query(ids="channel==MINE", startDate=st, endDate=end, metrics="views,averageViewPercentage,averageViewDuration,subscribersGained,shares",
                                               dimensions="video", sort="-views", maxResults=40).execute().get("rows")
except Exception as e:
    out["errors"].append(f"yt-analytics: {e}"[:300])

print("INSIGHTS_JSON_START"); print(json.dumps(out, ensure_ascii=False)); print("INSIGHTS_JSON_END")
