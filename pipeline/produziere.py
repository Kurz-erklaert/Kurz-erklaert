#!/usr/bin/env python3
"""Automatische Produktion: hält den Vorrat an Reels in queue.json auf VORRAT Videos (2 Tage bei 2 Reels am Tag).
Nimmt geprüfte Skripte (status geprueft), erzeugt Stimme (ElevenLabs, Umgebungsvariable XI), Video (Stil text mit Bildern),
Tonnormalisierung, Cover und Eintrag in queue.json. Aufruf im Repo-Hauptordner: python3 pipeline/produziere.py [--dry]"""
import glob, json, os, subprocess, sys

VORRAT = int(os.environ.get('VORRAT') or 4)
dry = '--dry' in sys.argv


def sh(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


q = json.load(open('queue.json', encoding='utf-8'))
posted = json.load(open('posted.json', encoding='utf-8'))
offen = [e for e in q if e['video'] not in posted]
bedarf = VORRAT - len(offen)
print(f'offen {len(offen)}, Bedarf {bedarf}')
if bedarf <= 0:
    sys.exit(0)

kand = []
for f in glob.glob('plan/skripte/*.json'):
    d = json.load(open(f, encoding='utf-8'))
    if d.get('status') == 'geprueft':
        kand.append((d.get('erstellt_am', ''), d['id']))
kand.sort(key=lambda x: (x[0], x[1]), reverse=True)     # neueste zuerst
ids = [i for _, i in kand][:bedarf]
print('Kandidaten', ids)
if not ids or dry:
    sys.exit(0 if ids or dry else 0)

fertig = []
for sid in ids:
    s = json.load(open(f'plan/skripte/{sid}.json', encoding='utf-8'))
    if not os.path.exists(f'audio/{sid}.mp3'):
        if not os.environ.get('XI'):
            print('Secret XI fehlt'); sys.exit(1)
        r = sh(['python3', 'pipeline/genvoice3.py', sid]); print(r.stdout.strip(), r.stderr.strip()[-200:])
    if not os.path.exists(f'audio/{sid}.mp3'):
        print(sid, 'keine Stimme, übersprungen'); continue
    r = sh(['python3', 'pipeline/genvid_text.py', sid]); print(r.stdout.strip(), r.stderr.strip()[-300:])
    v = f'videos/{sid}.mp4'
    if not os.path.exists(v):
        print(sid, 'Video fehlt'); continue
    sh(['python3', 'agenten/normalisiere_ton.py', v])
    chk = sh(['python3', 'agenten/pruefe_video.py', v]).stdout
    if 'FEHLER' in chk:
        print(sid, 'Prüfung fehlgeschlagen:', chk[-300:]); os.remove(v); continue
    cov = f'covers/{sid}.jpg'
    sh(['python3', 'pipeline/cover.py', v, cov, s['thema'], 'darkill', '2.9'])
    q.append({'video': v, 'caption': s['caption'], 'staffel': 3, 'variante': s['variante'], 'thema': s['thema'], 'stil': 'text',
              'cover': cov, 'name': s['thema'], 'hook': 'fehler' if s['variante'] == 'A' else 'versprechen'})
    s['status'] = 'produziert'
    json.dump(s, open(f'plan/skripte/{sid}.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    fertig.append(sid)
json.dump(q, open('queue.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('produziert:', fertig)
if ids and not fertig:
    print('FEHLER: Bedarf vorhanden, aber nichts produziert'); sys.exit(1)
