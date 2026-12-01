"""Veröffentlicht das nächste Karussell aus karussell_queue.json (12:30 Uhr deutsche Zeit)."""
import json, os, sys, time, urllib.request, urllib.parse, urllib.error
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

HOST = os.environ.get("IG_HOST", "https://graph.facebook.com")
VER = os.environ.get("IG_VERSION", "v21.0")
TOKEN = os.environ["IG_TOKEN"]
UID = os.environ["IG_USER_ID"]
REPO = os.environ["GITHUB_REPOSITORY"]
BRANCH = os.environ.get("GITHUB_REF_NAME", "main")
DRY = os.environ.get("DRY_RUN") == "1"
TZ = ZoneInfo("Europe/Berlin")
START = datetime(2026, 12, 1, 12, 30, tzinfo=TZ)   # erster Slot
SLOT = (12, 30)
MIN_GAP = timedelta(hours=12)


def call(method, path, params, fatal=True):
    params = dict(params, access_token=TOKEN)
    url = f"{HOST}/{VER}/{path}"
    data = urllib.parse.urlencode(params).encode() if method == "POST" else None
    if method == "GET": url += "?" + urllib.parse.urlencode(params)
    try:
        with urllib.request.urlopen(urllib.request.Request(url, data=data, method=method), timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        msg = e.read().decode()[:500]; print("API-Fehler:", msg)
        if fatal: sys.exit(1)
        return {"error": msg}


def wait(cid):
    for _ in range(30):
        s = call("GET", cid, {"fields": "status_code,status"})
        if s.get("status_code") == "FINISHED": return
        if s.get("status_code") in ("ERROR", "EXPIRED"): sys.exit(f"Verarbeitung fehlgeschlagen: {s}")
        time.sleep(5)
    sys.exit("Zeitüberschreitung")


queue = json.load(open("karussell_queue.json", encoding="utf-8"))
try: posted = json.load(open("posted_karussell.json"))
except FileNotFoundError: posted = {}

if os.environ.get("GITHUB_EVENT_NAME") == "schedule" or os.environ.get("FORCE_SLOT_CHECK") == "1":
    now = datetime.now(TZ)
    n, d = 0, START.date()
    while d <= now.date():
        sl = datetime(d.year, d.month, d.day, *SLOT, tzinfo=TZ)
        if START <= sl <= now: n += 1
        d += timedelta(days=1)
    if len(posted) >= n:
        print(f"Kein Slot fällig (gepostet {len(posted)}, erwartet {n}, jetzt {now:%d.%m. %H:%M})."); sys.exit(0)
    last = max((datetime.fromisoformat(v) for v in posted.values()), default=None)
    if last and now - last < MIN_GAP:
        print(f"Slot fällig, aber letztes Karussell erst vor {now - last}. Warte."); sys.exit(0)
todo = [x for x in queue if x["id"] not in posted]
if not todo:
    print("Karussell-Warteschlange leer."); sys.exit(0)
item = todo[0]
base = f"https://raw.githubusercontent.com/{REPO}/{BRANCH}/"
bilder = [base + b for b in item["bilder"]]
print("Nächstes Karussell:", item["id"], len(bilder), "Folien")
if DRY: print("DRY_RUN, kein Upload."); sys.exit(0)

kids = []
for u in bilder:
    c = call("POST", f"{UID}/media", {"image_url": u, "is_carousel_item": "true"})
    kids.append(c["id"])
for k in kids: wait(k)
c = call("POST", f"{UID}/media", {"media_type": "CAROUSEL", "children": ",".join(kids), "caption": item["caption"]})
wait(c["id"])
p = call("POST", f"{UID}/media_publish", {"creation_id": c["id"]})
print("Veröffentlicht:", p)
posted[item["id"]] = datetime.now(timezone.utc).isoformat()
json.dump(posted, open("posted_karussell.json", "w"), indent=1)
