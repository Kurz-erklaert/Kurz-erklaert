"""Prüft Karussell-JSONs: python3 karussell/pruefe.py plan/karussells/<id>.json [...]"""
import sys, json, re
ok = True
for p in sys.argv[1:]:
    c = json.load(open(p, encoding='utf-8')); err = []
    fo = c.get('folien', [])
    if not 4 <= len(fo) <= 7: err.append('Folienzahl muss 4 bis 7 sein')
    if fo and fo[0].get('typ') != 'cover': err.append('erste Folie muss cover sein')
    if fo and fo[-1].get('typ') != 'schluss': err.append('letzte Folie muss schluss sein')
    for i, f in enumerate(fo):
        if len(f.get('titel', '')) > 75: err.append(f'Folie {i+1}: Titel länger als 75 Zeichen')
        if len(f.get('text', '')) > 190: err.append(f'Folie {i+1}: Text länger als 190 Zeichen')
        if re.search(r'[\U0001F300-\U0001FAFF☀-➿]', f.get('titel', '') + f.get('text', '')): err.append(f'Folie {i+1}: Emoji nicht erlaubt')
    cap = c.get('caption', '')
    if len(re.findall(r'#\w+', cap)) != 5: err.append('Caption braucht genau 5 Hashtags')
    if len(cap) > 1500: err.append('Caption zu lang')
    if not c.get('quellen'): err.append('quellen fehlen')
    if c.get('status') not in ('skript', 'geprueft', 'abgelehnt'): err.append('status ungültig')
    print(p, 'OK' if not err else 'FEHLER: ' + '; '.join(err)); ok &= not err
sys.exit(0 if ok else 1)
