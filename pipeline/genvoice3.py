"""Erzeugt Stimme + Wortzeiten für Skripte aus plan/skripte/<id>.json (Stimme Jones, eleven_v4).
Aufruf: python3 pipeline/genvoice3.py <id> [<id> ...]   Schlüssel nur per Umgebungsvariable XI."""
import json, os, sys, base64, urllib.request, urllib.error

VOICE = "ZS4LV6KFpS6qQd2D5m9U"
for sid in sys.argv[1:]:
    out = f"audio/{sid}"
    if os.path.exists(out + ".mp3"):
        print(sid, "schon vorhanden"); continue
    s = json.load(open(f"plan/skripte/{sid}.json", encoding="utf-8"))
    sc = [" ".join(x["zeilen"]) for x in s["scenes"]]
    text = "[excited] " + sc[0] + " [short pause] " + sc[1] + " " + sc[2] + " [short pause] " + " ".join(sc[3:6]) + " [warmly] " + sc[6]
    req = urllib.request.Request(
        f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}/with-timestamps?output_format=mp3_44100_128",
        data=json.dumps({"text": text, "model_id": "eleven_v4", "language_code": "de"}).encode(),
        headers={"xi-api-key": os.environ["XI"], "Content-Type": "application/json"})
    try:
        r = json.load(urllib.request.urlopen(req, timeout=180))
    except urllib.error.HTTPError as e:
        print(sid, "HTTP", e.code, e.read()[:200].decode()); continue
    open(out + ".mp3", "wb").write(base64.b64decode(r["audio_base64"]))
    json.dump({"text": text, "alignment": r["alignment"]}, open(out + ".json", "w"))
    print(sid, "ok", len(text), "Zeichen", flush=True)
