"""Lädt bei Instagram veröffentlichte Reels zusätzlich als YouTube Short hoch (YouTube Data API v3, videos.insert).
Secrets: YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN. Zustand: posted_youtube.json {video: {id, zeit}}.
Standard: nur Videos, die in den letzten 12 Stunden bei Instagram erschienen sind. BACKFILL=<video1,video2> lädt gezielt weitere hoch."""
import json, os, sys, urllib.request, urllib.parse, urllib.error
from datetime import datetime, timedelta, timezone

DRY = os.environ.get("DRY_RUN") == "1"
queue = {x["video"]: x for x in json.load(open("queue.json", encoding="utf-8"))}
posted_at = json.load(open("posted_at.json"))
try: done = json.load(open("posted_youtube.json"))
except FileNotFoundError: done = {}
now = datetime.now(timezone.utc)
want = [v.strip() for v in os.environ.get("BACKFILL", "").split(",") if v.strip()]
for v, t in sorted(posted_at.items(), key=lambda kv: kv[1]):
    if v in done or v not in queue: continue
    if want and v not in want: continue
    if not want and now - datetime.fromisoformat(t) > timedelta(hours=12): continue
    if v not in want: want.append(v)
todo = [v for v in want if v in queue and v not in done][:3]
if not todo:
    print("Nichts hochzuladen."); sys.exit(0)
print("Hochladen:", todo)
if DRY: print("DRY_RUN."); sys.exit(0)
for k in ("YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN"):
    if not os.environ.get(k): sys.exit(f"Secret {k} fehlt (Repo Settings > Secrets and variables > Actions).")


def post(url, data=None, headers=None, method="POST", raw=False):
    req = urllib.request.Request(url, data=data, headers=headers or {}, method=method)
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            return (r.headers, r.read()) if raw else json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"HTTP {e.code}: {e.read()[:400].decode()}")


tok = post("https://oauth2.googleapis.com/token", urllib.parse.urlencode({
    "client_id": os.environ["YT_CLIENT_ID"], "client_secret": os.environ["YT_CLIENT_SECRET"],
    "refresh_token": os.environ["YT_REFRESH_TOKEN"], "grant_type": "refresh_token"}).encode(),
    {"Content-Type": "application/x-www-form-urlencoded"})["access_token"]
for v in todo:
    q = queue[v]
    title = (q["name"] + " #Shorts")[:100]
    desc = q["caption"].rstrip() + "\n#Shorts"
    meta = {"snippet": {"title": title, "description": desc, "categoryId": "27", "defaultLanguage": "de", "defaultAudioLanguage": "de"},
            "status": {"privacyStatus": "public", "selfDeclaredMadeForKids": False, "embeddable": True}}
    data = open(v, "rb").read()
    h, _ = post("https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status",
                json.dumps(meta).encode(), {"Authorization": f"Bearer {tok}", "Content-Type": "application/json; charset=UTF-8",
                                            "X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(len(data))}, raw=True)
    r = post(h["Location"], data, {"Content-Type": "video/mp4", "Content-Length": str(len(data))}, method="PUT")
    done[v] = {"id": r["id"], "zeit": datetime.now(timezone.utc).isoformat()}
    json.dump(done, open("posted_youtube.json", "w"), indent=1)
    print("Hochgeladen:", v, "->", "https://youtube.com/shorts/" + r["id"])
