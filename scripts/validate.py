import json,re,sys,glob
src=open('src/shots.jsx').read();S=set(re.findall(r'(\w+)(?::\w+)?(?=[,}])',src[src.rindex('export const SHOTS'):]));ex=open('src/extra.jsx').read();i=ex.index('EXTRA={');S|=set(re.findall(r'(\w+)(?=[,:}])',ex[i+7:]));rl=open('src/real.jsx').read();S|=set(re.findall(r'(\w+)(?=[,:}])',rl[rl.index('REAL={')+6:]))
FX=set(re.findall(r'(\w+)=\(\w+,',[l for l in open('scripts/mix.py') if l.startswith('FX=')][0]));V=set(re.findall(r"'(\w)':\(",open('scripts/tts.py').read()));bad=0
IMG='--images' in sys.argv
for f in [a for a in sys.argv[1:] if a!='--images']:
    e=[];d=json.load(open(f));B=d['beats'];w=sum(len(b[1].split()) for b in B);ids=set()
    if d.get('format')=='real':  # format réaliste (Camille, 2027-01-01) : images photo
        import os,difflib
        if not 105<=w<=150:e.append(f'{w} mots (105-150)')
        sp='real/shots/%s.json'%d.get('images','');sh=json.load(open(sp))['shots'] if os.path.exists(sp) else {}
        if not sh:e.append('images : fichier introuvable '+sp)
        used=[]
        for k,b in enumerate(B):
            x=b[3] if len(b)>3 else {}
            if b[0] not in V:e.append(f'{k} voix {b[0]}')
            if b[0]=='C':e.append(f'{k} voix C interdite (anglais)')
            for n,o in [(b[2],x)]+[(c,{}) if isinstance(c,str) else c for c in x.get('cuts',[])]:
                used.append(n)
                if n not in sh:e.append(f'{k} image {n} absente de {sp}')
                if IMG and not os.path.exists(f'public/img/{n}.jpg'):e.append(f'{k} image {n} pas fabriquée')
                if o.get('fx') and o['fx'] not in FX:e.append(f"{k} fx {o['fx']}")
                if o.get('f') and (len(o['f'])!=4 or not 1<=o['f'][2]<=2.2 or not 1<=o['f'][3]<=2.2):e.append(f'{k} cadrage f:[x%,y%,zoom,zoom] zoom entre 1 et 2.2')
            if x.get('gap',0)>.4:e.append(f'{k} silence trop long')
            if len(b[1].split())>=12 and not x.get('cuts'):e.append(f'{k} phrase longue sans cuts')
        if len(set(used))<12:e.append(f'{len(set(used))} images différentes (12 minimum)')
        if not (B[0][3] if len(B[0])>3 else {}).get('fx'):e.append('un son fort dans le 1er beat')
        if not (B[-1][3] if len(B[-1])>3 else {}).get('cta'):e.append('cta au dernier beat')
        if not re.match(r'\s*nacht %s: '%d.get('night'),d.get('caption',''),re.I):e.append(f"caption : commence par « Nacht {d.get('night')}: »")
        if len(re.findall(r'#\S+',d.get('caption','')))!=5:e.append('caption : 5 hashtags')
        if 'stories/done/' not in f:
            for q in sorted(glob.glob('stories/done/*.json')+glob.glob('stories/queue/*.json'))[-60:]:
                if q==f:continue
                o=json.load(open(q));r=difflib.SequenceMatcher(None,o['beats'][0][1].lower(),B[0][1].lower()).ratio()
                if r>.72:e.append(f'1re phrase trop proche de {q}')
                if o['title'].lower()==d['title'].lower():e.append(f'titre déjà pris {q}')
        print(f,'OK' if not e else e);bad|=bool(e);continue
    if d.get('format')=='linear':  # format réaliste sans choix (Camille, 2026-12-07)
        if not 135<=w<=165:e.append(f'{w} mots (135-165)')
        # 2026-12-20 : ouvertures variées obligatoires + anti-répétition (scripts/variety.py). L'ouverture figée bigNotif reste interdite (rétention 17-29 %).
        x0=B[0][3] if len(B[0])>3 else {}
        if 'bigNotif' in (B[0][2],B[1][2]):e.append('jamais bigNotif dans les 2 premiers beats')
        if len(B[0][1].split())>=5 and not x0.get('cuts'):e.append('1er beat : cuts obligatoires (2 images dans la 1re phrase)')
        if 'stories/done/' not in f:
            import variety;e+=variety.check(d,f)
        if not re.match(r'\s*nacht %s: '%d.get('night'),d.get('caption',''),re.I):e.append(f"caption : commence par « Nacht {d.get('night')}: »")
        if not any((b[3] if len(b)>3 else {}).get('fx') in ('vib','ding','ring','hit','creak','steps','static','lock','breath') for b in B[:2]):e.append('un son fort (fx hit, creak, steps, ring, static, lock, breath, vib ou ding) dans les 2 premiers beats')
        if B[-1][2]!='end2' or 'cta' not in (B[-1][3] if len(B[-1])>3 else {}):e.append('fin : end2 + cta')
        for k,b in enumerate(B):
            x=b[3] if len(b)>3 else {}
            if b[2] in ('death','end1') or any(o in x for o in ('choice','chip','rule','rewind')):e.append(f'{k} pas de choix/mort/règle')
            if b[0] not in V:e.append(f'{k} voix {b[0]}')
            if b[2] not in S:e.append(f'{k} plan {b[2]}')
            if x.get('fx') and x['fx'] not in FX:e.append(f"{k} fx {x['fx']}")
            if x.get('gap',0)>.35:e.append(f'{k} silence trop long')
            if x.get('msg') and max(map(len,x['msg'].split('|')))>30:e.append(f'{k} msg trop long (30 max par ligne)')
            if b[2]=='chat' and x.get('n')==2 and x.get('who') and not x.get('msg'):e.append(f'{k} msg')
            if len(b[1].split())>=6 and b[2]!='end2' and not x.get('cuts'):e.append(f'{k} beat long sans cuts (1 image max par seconde)')
            for c in x.get('cuts',[]):
                if c[0] not in S:e.append(f'{k} cut plan {c[0]}')
        import collections
        e+=[f'plan {a} utilisé {n} fois' for a,n in collections.Counter(b[2] for b in B).items() if n>(12 if a in ('chat','phone') else 5)]
        if len(re.findall(r'#\S+',d.get('caption','')))!=5:e.append('caption : 5 hashtags')
        if 'morgen' in B[-1][1].lower():e.append('pas de morgen à la fin')
        print(f,'OK' if not e else e);bad|=bool(e);continue
    if not 195<=w<=240:e.append(f'{w} mots (195-240)')
    if not re.search(r'\{.+\}',B[0][1]):e.append("1er beat : l'heure avec {prononciation}")
    if d.get('deaths')!=sum(b[2]=='death' for b in B) or d['deaths']!=2:e.append('2 morts exactement')
    if [b[2] for b in B[-2:]]!=['end1','end2']:e.append('fin end1 + end2')
    if 'cta' not in (B[-1][3] if len(B[-1])>3 else {}):e.append('cta manquant')
    if 'morgen' in (B[-1][1]+B[-2][1]).lower():e.append('pas de morgen à la fin')
    if len(re.findall(r'#\S+',d.get('caption','')))!=5:e.append('caption : 5 hashtags')
    import collections
    cn=collections.Counter(b[2] for b in B)
    e+=[f'plan {a} utilisé {n} fois (max {14 if a=="chat" else 6})' for a,n in cn.items() if a!='death' and n>(14 if a=='chat' else 8)]
    if d['night']>7 and cn['hall']+cn['intruder']+cn['bed']>11:e.append('trop de hall/intruder/bed : varier les plans')
    for k,b in enumerate(B):
        x=b[3] if len(b)>3 else {}
        if b[0] not in V:e.append(f'{k} voix {b[0]}')
        if b[2] not in S:e.append(f'{k} plan {b[2]}')
        if x.get('fx') and x['fx'] not in FX:e.append(f"{k} fx {x['fx']}")
        if x.get('gap',0)>.35:e.append(f'{k} silence trop long')
        if 'choice' in x:
            ids.add(x.get('id'))
            if len(x['choice'])!=4 or ' oder ' not in b[1] or len(b[1].split())<3:e.append(f'{k} choice')
        if x.get('msg') and max(map(len,x['msg'].split('|')))>30:e.append(f'{k} msg trop long (30 max par ligne)')
        if 'rewind' in x and x['rewind'] not in ids:e.append(f'{k} rewind')
        if 'rule' in x and len(x['rule'])!=3:e.append(f'{k} rule')
        if b[2]=='chat' and x.get('n')==2 and x.get('who') and not x.get('msg'):e.append(f'{k} msg')
    if ids!={1,2}:e.append('choix 1 et 2')
    if sum('rule' in (b[3] if len(b)>3 else {}) for b in B)!=1:e.append('1 règle')
    print(f,'OK' if not e else e);bad|=bool(e)
sys.exit(bad)
