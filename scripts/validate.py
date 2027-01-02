import json,re,sys,glob
src=open('src/shots.jsx').read();S=set(re.findall(r'(\w+)(?::\w+)?(?=[,}])',src[src.rindex('export const SHOTS'):]));ex=open('src/extra.jsx').read();i=ex.index('EXTRA={');S|=set(re.findall(r'(\w+)(?=[,:}])',ex[i+7:]));rl=open('src/real.jsx').read();S|=set(re.findall(r'(\w+)(?=[,:}])',rl[rl.index('REAL={')+6:]))
FX=set(re.findall(r'(\w+)=\(\w+,',[l for l in open('scripts/mix.py') if l.startswith('FX=')][0]));V=set(re.findall(r"'(\w)':\(",open('scripts/tts.py').read()));bad=0
for f in sys.argv[1:]:
    e=[];d=json.load(open(f));B=d['beats'];w=sum(len(b[1].split()) for b in B);ids=set()
    if d.get('night',0)>=96 and d.get('format')!='dilemma':  # verrou (Camille, 2027-01-02) : plus aucune vidéo dans un ancien style
        print(f,['format dilemma obligatoire depuis la Nacht 96 (GUIDE.md)']);bad=1;continue
    if d.get('format')=='dilemma':  # format 3 (Camille, 2027-01-01) : tueur à l'image 1, compte à rebours, règles
        import difflib
        pl=open('src/plans.jsx').read();PL=set(re.findall(r'^ (\w+):\(',pl,re.M));used=[];xs=[b[3] if len(b)>3 else {} for b in B]
        if not 125<=w<=185:e.append(f'{w} mots (125-185)')
        for k,(b,x) in enumerate(zip(B,xs)):
            if b[0] not in V or b[0]=='C':e.append(f'{k} voix {b[0]}')
            for n,o in [(b[2],x)]+[tuple(c) for c in x.get('cuts',[])]:
                used.append(n)
                if n not in PL:e.append(f'{k} plan {n}')
                if o.get('fx') and o['fx'] not in FX:e.append(f"{k} fx {o['fx']}")
            if x.get('gap',0)>.5:e.append(f'{k} silence trop long')
            if len(b[1].split())>=9 and not x.get('cuts'):e.append(f'{k} phrase longue sans cuts')
        import collections
        from variety import words
        W=open('src/welt.jsx').read();PE=open('src/perso.jsx').read()
        keys=lambda t,a,b:set(re.findall(r'^ (\w+):',t[t.index(a):t.index(b)],re.M))
        ORT=keys(W,'export const ORTE','export const Ort=');DG=set(re.findall(r'^ (\w+):\(',W[W.index('export const DINGE'):],re.M));KI=keys(PE,'export const KILLER','export const Mann=');LE=keys(PE,'export const LEUTE','const Haar')
        kl,du=d.get('killer'),d.get('du')
        if kl not in KI:e.append(f'killer {kl} : un de {sorted(KI)}')
        if du not in LE:e.append(f'du {du} : un de {sorted(LE)}')
        orte=[]
        for k,(b,x) in enumerate(zip(B,xs)):
            for n,o in [(b[2],x)]+[(c[0],{**x,**c[1]}) for c in x.get('cuts',[])]:
                if o.get('ort'):orte.append(o['ort'])
                if o.get('ort') and o['ort'] not in ORT:e.append(f"{k} ort {o['ort']}")
                if o.get('wer') and o['wer'] not in LE:e.append(f"{k} wer {o['wer']}")
                if o.get('zweite') and o['zweite'] not in LE:e.append(f"{k} zweite {o['zweite']}")
                if o.get('killer') and o['killer'] not in KI:e.append(f"{k} killer {o['killer']}")
                if n=='ding' and o.get('was') not in DG:e.append(f"{k} was {o.get('was')}")
                if n=='person' and not o.get('wer'):e.append(f'{k} person sans wer')
                if n=='handy' and not o.get('msg'):e.append(f'{k} handy sans msg')
                if n=='zettel' and not o.get('txt'):e.append(f'{k} zettel sans txt')
                if max(map(len,(o.get('msg','')+'|'+o.get('txt','')).split('|')))>22:e.append(f'{k} ligne de texte trop longue (22)')
        if len(set(used))<14:e.append(f'{len(set(used))} plans différents (14 minimum)')
        if used[0] not in ('mann','fern','spion','fenster','lift','rueckspiegel','spiegel','bett','schrank','nacken','schacht'):e.append(f'1re image {used[0]} : le tueur doit être visible')
        if used[0]=='spion' and not xs[0].get('killer'):e.append('1re image spion : option killer obligatoire')
        if used[0]=='lift' and not xs[0].get('auf'):e.append('1re image lift : auf:1 obligatoire')
        if not xs[0].get('ort'):e.append('1er beat : ort obligatoire')
        if len(set(orte))<2:e.append('2 lieux (ort) minimum')
        e+=[f'plan {a} utilisé {c} fois (4 max)' for a,c in collections.Counter(used).items() if c>4 and a not in ('person','du')]
        if sum(b[0]!='N' for b in B)<3:e.append('3 répliques minimum dites par quelqu\'un d\'autre que N')
        if len(words(B[0][1]))>12:e.append('1re phrase : 12 mots maximum')
        if 'morgen' in B[-1][1].lower():e.append('pas de morgen à la fin')
        if 'stories/done/' not in f:
            H=[]
            for q in glob.glob('stories/done/*.json')+glob.glob('stories/queue/*.json')+glob.glob('stories/bereit/*.json'):
                o=json.load(open(q))
                if o['night']<d['night']:H.append(o)
            H.sort(key=lambda o:-o['night']);Q=[o for o in H if o.get('format')=='dilemma'];g=lambda o:(o['beats'][0][3] if len(o['beats'][0])>3 else {})
            if kl in [o.get('killer') for o in Q[:3]]:e.append(f'killer {kl} déjà dans les 3 dernières histoires')
            if du in [o.get('du') for o in Q[:2]]:e.append(f'du {du} déjà dans les 2 dernières histoires')
            if xs[0].get('ort') in [g(o).get('ort') for o in Q[:3]]:e.append('lieu de départ déjà dans les 3 dernières histoires')
            if used[0] in [o['beats'][0][2] for o in Q[:2]]:e.append(f'1re image {used[0]} déjà dans les 2 dernières histoires')
            if d['clock'][:5] in [o.get('clock','')[:5] for o in H[:25]]:e.append('heure déjà utilisée')
            if words(B[-1][1])[:2] in [words(o['beats'][-1][1])[:2] for o in Q[:3]]:e.append('question de fin : mêmes premiers mots que dans les 3 dernières histoires')
            if Q:
                a=set(used);b_={n for b in Q[0]['beats'] for n in [b[2]]+[c[0] for c in (b[3] if len(b)>3 else {}).get('cuts',[])]};r=len(a&b_)/len(a|b_)
                if r>.6:e.append(f"mêmes plans que la Nacht {Q[0]['night']} ({r:.0%}, 60 % max)")
        if sum('zeitAn' in x for x in xs)!=1 or sum('zeitAus' in x for x in xs)!=1:e.append('zeitAn et zeitAus : une fois chacun')
        if not xs[0].get('fx'):e.append('un son fort dans le 1er beat')
        if not xs[-1].get('cta'):e.append('cta au dernier beat')
        if not re.match(r'\s*nacht %s: '%d.get('night'),d.get('caption',''),re.I):e.append(f"caption : commence par « Nacht {d.get('night')}: »")
        if len(re.findall(r'#\S+',d.get('caption','')))!=5:e.append('caption : 5 hashtags')
        if 'stories/done/' not in f:
            for q in sorted(glob.glob('stories/done/*.json')+glob.glob('stories/queue/*.json')+glob.glob('stories/bereit/*.json'))[-60:]:
                o=json.load(open(q))
                if o['night']>=d['night']:continue
                if difflib.SequenceMatcher(None,o['beats'][0][1].lower(),B[0][1].lower()).ratio()>.72:e.append(f'1re phrase trop proche de {q}')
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
