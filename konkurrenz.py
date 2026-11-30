"""Liest öffentliche Beiträge fremder Business-/Creator-Konten über die offizielle Instagram-API (business_discovery)
und speichert die erfolgreichsten Reels (nach Likes und Kommentaren) in plan/konkurrenz_ergebnis.json.
Konten stehen in plan/konkurrenz.json: {"konten": ["handle1", ...]}. Es gibt über diese API KEINE Aufrufzahlen fremder Konten."""
import json, os, urllib.request, urllib.parse, urllib.error, datetime

HOST = os.environ.get("IG_HOST", "https://graph.facebook.com"); VER = os.environ.get("IG_VERSION", "v21.0")
TOKEN = os.environ["IG_TOKEN"]; UID = os.environ["IG_USER_ID"]
konten = json.load(open("plan/konkurrenz.json")).get("konten", [])

def get(path, params):
    url = f"{HOST}/{VER}/{path}?" + urllib.parse.urlencode(dict(params, access_token=TOKEN))
    try:
        with urllib.request.urlopen(url, timeout=60) as r: return json.load(r)
    except urllib.error.HTTPError as e: return {"error": e.read().decode()[:300]}

out = {"abgerufen": datetime.datetime.utcnow().isoformat() + "Z", "konten": {}}
for h in konten:
    f = ("business_discovery.username(%s){username,followers_count,media_count,"
         "media.limit(50){caption,like_count,comments_count,media_product_type,timestamp,permalink}}") % h
    r = get(UID, {"fields": f})
    if "business_discovery" not in r:
        out["konten"][h] = {"fehler": (r.get("error") or "unbekannt")[:200]}; continue
    bd = r["business_discovery"]; med = (bd.get("media") or {}).get("data", [])
    reels = [m for m in med if m.get("media_product_type") == "REELS"] or med
    foll = max(bd.get("followers_count") or 1, 1)
    for m in reels:
        m["engagement"] = (m.get("like_count") or 0) + 3 * (m.get("comments_count") or 0)
        m["engagement_je_1000_follower"] = round(m["engagement"] / foll * 1000, 1)
        m["caption"] = (m.get("caption") or "")[:220]
    reels.sort(key=lambda m: m["engagement_je_1000_follower"], reverse=True)
    out["konten"][h] = {"follower": bd.get("followers_count"), "beitraege": bd.get("media_count"), "top": reels[:10], "geprueft": len(reels)}
json.dump(out, open("plan/konkurrenz_ergebnis.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print({h: (v.get("fehler") or f"{v['geprueft']} Beiträge") for h, v in out["konten"].items()})
