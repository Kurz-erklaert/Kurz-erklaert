"""Nimmt geprüfte Karussells aus plan/karussells/*.json (status geprueft, gerendert) in karussell_queue.json auf.
Aufruf: python3 karussell/einreihen.py"""
import json, glob, os
q = json.load(open('karussell_queue.json', encoding='utf-8')) if os.path.exists('karussell_queue.json') else []
have = {x['id'] for x in q}
for f in sorted(glob.glob('plan/karussells/*.json')):
    c = json.load(open(f, encoding='utf-8'))
    if c.get('status') != 'geprueft' or c['id'] in have: continue
    d = os.path.join('karussell', c['id']); n = len(c['folien'])
    bilder = [f'{d}/{i + 1:02d}.jpg' for i in range(n)]
    assert all(os.path.exists(b) for b in bilder), f'Folien fehlen: {c["id"]}'
    q.append({'id': c['id'], 'name': c['thema'], 'hook': c.get('hook', ''), 'kategorie': c.get('kategorie', ''),
              'bilder': bilder, 'caption': c['caption']})
    print('eingereiht:', c['id'])
json.dump(q, open('karussell_queue.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
