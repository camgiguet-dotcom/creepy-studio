"""Contrôle anti-répétition (Camille, 2026-12-20 : « c'est toujours le même début »).
Les Nacht 51 à 59 commençaient au mot près par la même phrase et la même image, et 36-42 % des images étaient le même visage.
Chaque nouvelle histoire est comparée à TOUTES les précédentes. Utilisé par validate.py (format linear, hors stories/done)."""
import json, glob, re, difflib, collections
OPENINGS = {  # champ obligatoire "opening" de l'histoire ; détail et exemples dans GUIDE.md
    'klopfen', 'stimme', 'gegenstand', 'kamera', 'heimweg', 'arbeit', 'treppenhaus', 'fenster', 'morgen', 'geraeusch', 'behauptung', 'handy'}
FACE = {'face', 'mute', 'profile'}
PHONE = {'chat', 'phone', 'lockscreen', 'bigNotif', 'lock', 'call'}
def X(b): return b[3] if len(b) > 3 else {}
def images(d): return [s for b in d['beats'] for s in [b[2]] + [c[0] for c in X(b).get('cuts', [])] if s != 'end2']
def words(t): return re.findall(r'[a-zäöüß]+', re.sub(r'\{[^}]*\}', '', t).lower())
def handy(d): return bool(re.search(r'handy \*?(vibriert|klingelt|leuchtet|brummt)', ' '.join(b[1] for b in d['beats'][:2]), re.I))
def uhr(d): return bool(re.match(r'\W*es ist\W', d['beats'][0][1], re.I))
def opening(d): return d.get('opening') or ('handy' if handy(d) else 'alt')
def place(d): return X(d['beats'][0]).get('place', '')
def history(d, path):
    H = []
    for f in glob.glob('stories/done/*.json') + glob.glob('stories/queue/*.json'):
        if f.split('/')[-1] == path.split('/')[-1]: continue
        try: o = json.load(open(f))
        except Exception: continue
        if o.get('night', 0) < d['night']: H.append(o)
    return sorted(H, key=lambda o: -o['night'])          # la plus récente d'abord
def check(d, path):
    e = []; H = history(d, path); B = d['beats']; im = images(d); n = len(im)
    op = d.get('opening')
    if op not in OPENINGS: e.append(f'"opening" manquant ou inconnu ({op}) : un de {sorted(OPENINGS)}')
    elif op in [opening(o) for o in H[:5]]: e.append(f'opening « {op} » déjà utilisé dans les 5 dernières histoires : {[opening(o) for o in H[:5]]}')
    if op != 'handy' and handy(d): e.append('« Dein Handy vibriert » interdit au début sauf opening handy')
    if uhr(d) and any(uhr(o) for o in H[:4]): e.append('« Es ist … » au début : déjà dans une des 4 dernières histoires, commence autrement')
    w = words(B[0][1])
    for o in H[:60]:
        r = difflib.SequenceMatcher(None, w, words(o['beats'][0][1])).ratio()
        if r > .6: e.append(f"1re phrase trop proche de la Nacht {o['night']} ({r:.0%}) : réécris-la"); break
    if len(w) > 12: e.append(f'1re phrase : {len(w)} mots (12 max)')
    last = [o['beats'][0][2] for o in H[:5]]
    if B[0][2] in last: e.append(f'1re image « {B[0][2]} » déjà en ouverture des 5 dernières histoires : {last}')
    if B[0][2] in FACE | {'bigNotif', 'black'}: e.append('1re image : une scène ou un objet, pas un visage, pas bigNotif, pas du noir')
    if not place(d): e.append('1er beat : "place" manquant')
    elif place(d) in [place(o) for o in H[:2]]: e.append(f'lieu de départ {place(d)} déjà utilisé dans les 2 dernières histoires')
    pl = {X(b)['place'] for b in B if X(b).get('place')}
    if len(pl) < 2: e.append(f'un seul lieu {pl} : l\'histoire doit se déplacer (2 lieux minimum, change "place" quand on change de pièce)')
    hm = d.get('clock', '')[:5]
    if hm in [o.get('clock', '')[:5] for o in H[:25]]: e.append(f'heure {hm} déjà utilisée dans les 25 dernières histoires')
    c = collections.Counter(im); f = sum(c[k] for k in FACE); p = sum(c[k] for k in PHONE)
    if f > .2 * n: e.append(f'visage en gros plan : {f}/{n} images ({f/n:.0%}), maximum 20 % -> montre le lieu, l\'objet, la menace')
    if p > .25 * n: e.append(f'téléphone : {p}/{n} images ({p/n:.0%}), maximum 25 %')
    if any(a == b for a, b in zip(im, im[1:]) if a in FACE): e.append('deux visages à la suite')
    if len(c) < 14: e.append(f'{len(c)} plans différents, minimum 14')
    if H:
        o = H[0]; a, b = set(im), set(images(o)); j = len(a & b) / len(a | b)
        if j > .6: e.append(f"mêmes images que la Nacht {o['night']} ({j:.0%} en commun, 60 % maximum)")
    if 'bedTop' in c and any('bedTop' in images(o) for o in H[:8]): e.append('bedTop déjà vu dans les 8 dernières histoires : prends bed2, lie, bed…')
    txt = ' '.join(b[1] for b in B).replace('*', '').lower()
    for k, b in enumerate(B):
        for s, x in [(b[2], X(b))] + [(q[0], {**X(b), **(q[1] if len(q) > 1 else {})}) for q in X(b).get('cuts', [])]:
            if s == 'lockscreen' and not (x.get('who') and x.get('msg')): e.append(f'{k} lockscreen sans who/msg (notification vide)')
            if re.search(r'(wohnst|bist|schläfst) (ganz )?allein', txt) and (s == 'sleeper' or s == 'bedTop' and not x.get('solo') or s == 'bed2' and not x.get('empty')):
                e.append(f'{k} {s} montre quelqu\'un à côté alors que tu es seul (bed2 empty:1, bedTop solo:1)')
    q = words(B[-1][1])[:4]
    if q in [words(o['beats'][-1][1])[:4] for o in H[:6]]: e.append(f"question de fin « {' '.join(q)}… » déjà posée dans les 6 dernières histoires")
    return e
