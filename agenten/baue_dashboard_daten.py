"""Baut die Datendatei für die Handy-Auswertung (Artifact) aus insights.json und queue.json.
Aufruf: python3 agenten/baue_dashboard_daten.py ausgabe.json"""
import json, sys, datetime as dt
out_path = sys.argv[1] if len(sys.argv) > 1 else 'reels.json'
ins = json.load(open('insights.json')); q = json.load(open('queue.json'))
HM = {'A': 'Fehler', 'B': 'Versprechen', 'M': 'Mythos', 'S1': 'Frage'}
STIL = {'flat': 'Flat hell', 'flat-dunkel': 'Flat dunkel', '3d': '3D'}
rows = []
for r in sorted(ins['reels'], key=lambda r: r['timestamp']):
    if r['timestamp'] < '2026-11-26': continue
    e = next((x for x in q if x['caption'][:40] == r.get('caption_anfang', '')[:40]), {})
    i = r['insights']
    t = dt.datetime.strptime(r['timestamp'], '%Y-%m-%dT%H:%M:%S%z').astimezone(dt.timezone(dt.timedelta(hours=1)))
    hook = (e.get('hook') or HM.get(e.get('variante'), 'ohne')).capitalize() if e else 'ohne'
    rows.append({'zeit': t.strftime('%Y-%m-%d %H:%M'), 'reel': e.get('name') or 'Test-Reel (ohne Zuordnung)', 'stil': STIL.get(e.get('stil'), 'ohne'), 'hook': hook,
                 'aufrufe': i.get('views') or 0, 'reichweite': i.get('reach') or 0, 'likes': i.get('likes') or 0, 'shares': i.get('shares') or 0,
                 'gespeichert': i.get('saved') or 0, 'wiedergabe_s': round((i.get('ig_reels_avg_watch_time') or 0) / 1000, 1), 'link': r['permalink']})
json.dump({'rows': rows, 'meta': [{'label': 'Quelle', 'value': 'Instagram Graph API, Stand ' + ins.get('abgerufen', '')[:16].replace('T', ' ') + ' UTC'}]}, open(out_path, 'w', encoding='utf-8'), ensure_ascii=False)
print(len(rows), 'Reels,', ins.get('abgerufen'))
