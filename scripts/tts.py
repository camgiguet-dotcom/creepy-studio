"""Voix multi-personnages + minutage mot à mot. usage: tts.py stories/x.json -> out/tts/NOM.wav + src/timeline.json"""
import sys,json,re,asyncio,edge_tts,subprocess,os,numpy as np,soundfile as sf,scipy.signal as ss
FF=os.environ.get('FF','ffmpeg');SR=44100
st=json.load(open(sys.argv[1]));name=os.path.basename(sys.argv[1])[:-5]
V={'P':('de-DE-KillianNeural','+2%','-6Hz'),'F':('de-DE-KatjaNeural','+4%','+0Hz'),'N':('de-DE-FlorianMultilingualNeural',st['rate'],'-4Hz'),'C':('en-US-AvaMultilingualNeural','+8%','+0Hz'),'K':('de-DE-TanjaNeural','+4%','-14Hz'),'O':('de-DE-TanjaNeural','+2%','-16Hz'),'V':('de-DE-ChristophNeural','+10%','+0Hz'),'R':('de-DE-ChristophNeural','+14%','+0Hz'),'L':('en-US-EmmaMultilingualNeural','+12%','+0Hz'),'M':('de-DE-TanjaNeural','-14%','-6Hz'),'D':('de-DE-FlorianMultilingualNeural','-12%','-4Hz')}
n=lambda x:re.sub(r'[^a-zäöüß0-9]','',x.lower())
def toks(t):
    o=[]
    for m in re.finditer(r'(\*?)([^\s{]+)(?:\{([^}]*)\})?(\S*)',t):
        red,w,say,tail=m.groups();o.append(dict(w=(w+(tail if say else '')),say=(say+tail) if say else w,red=bool(red)))
    return o
async def synth(v,t):
    a=b'';W=[]
    for k in range(4):
        try:
            async for c in edge_tts.Communicate(t,V[v][0],rate=V[v][1],pitch=V[v][2],boundary='WordBoundary').stream():
                if c['type']=='audio':a+=c['data']
                elif c['type']=='WordBoundary':W.append([c['text'],c['offset']/1e7,(c['offset']+c['duration'])/1e7])
            return a,W
        except Exception as e:print('retry',e);a=b'';W=[];await asyncio.sleep(2)
def fx(x,v):
    if v in 'CR':
        b=ss.butter(3,[350,3800],'band',fs=SR,output='sos');x=ss.sosfilt(b,x);return x/np.abs(x).max()*.7
    if v in 'KO':
        b=ss.butter(2,[160,6500],'band',fs=SR,output='sos');x=ss.sosfilt(b,x);return x/np.abs(x).max()*.75
    if v in 'DM':
        sf.write('out/tts/_d.wav',x,SR);y=[]
        for r in((.80,.84) if v=='D' else (.92,.945)):
            subprocess.run([FF,'-v','error','-y','-i','out/tts/_d.wav','-af',f'asetrate={int(SR*r)},aresample={SR},atempo={1/r}','out/tts/_e.wav']);y.append(sf.read('out/tts/_e.wav')[0])
        L=min(len(x),*(len(i) for i in y));z=.3*x[:L]+.7*y[0][:L]+.55*y[1][:L];e=np.zeros(L+int(.8*SR));e[:L]+=z
        for d,g in((.09,.3),(.17,.22),(.29,.16),(.45,.1)):k=int(d*SR);e[k:k+L]+=z*g
        e=e[:L+int(.15*SR)];return e/np.abs(e).max()*.8
    return x/np.abs(x).max()*.82
B=[dict(v=b[0],toks=toks(b[1]),shot=b[2],**({'x':b[3]} if len(b)>3 else {'x':{}})) for b in st['beats']]
takes=[]
for b in B:
    if takes and takes[-1][0]['v']==b['v'] and 'gap' not in b['x'] and not b['x'].get('choice') and not takes[-1][0]['x'].get('choice'):takes[-1].append(b)
    else:takes.append([b])
out=[];T=.06
for i,tk in enumerate(takes):
    v=tk[0]['v'];txt=' '.join(t['say'] for b in tk for t in b['toks'])
    if tk[0]['x'].get('choice'):txt=txt.replace(' oder ',' … oder ')
    a,W=asyncio.run(synth(v,txt));open('out/tts/_a.mp3','wb').write(a)
    subprocess.run([FF,'-v','error','-y','-i','out/tts/_a.mp3','-ar',str(SR),'-ac','1','out/tts/_a.wav']);x=sf.read('out/tts/_a.wav')[0]
    nz=np.where(np.abs(x)>.006)[0];s0=max(0,nz[0]-int(.02*SR));s1=min(len(x),nz[-1]+int(.07*SR));x=x[s0:s1];off=s0/SR
    # silences internes raccourcis à 0,24 s (rythme de la référence)
    hp=int(.01*SR);quiet=np.array([np.sqrt((x[k:k+hp]**2).mean())<.006 for k in range(0,len(x)-hp,hp)]);cuts=[];k=0
    while k<len(quiet):
        if quiet[k]:
            j=k
            while j<len(quiet) and quiet[j]:j+=1
            if j-k>26:cuts.append(((k+12)*hp,(j-12)*hp))
            k=j
        else:k+=1
    rm=lambda t:t-sum(max(0,min(t*SR,c1)-c0)/SR for c0,c1 in cuts if t*SR>c0)
    if cuts:
        keep=np.ones(len(x),bool)
        for c0,c1 in cuts:keep[c0:c1]=False
        x=x[keep]
    W=[[t_,rm(a_-off)+off,rm(b_-off)+off] for t_,a_,b_ in W]
    f=int(.008*SR);x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f)
    T+=tk[0]['x'].get('gap',.16 if i else 0)
    ch=[(c,s0_+(e0_-s0_)*j/max(1,len(n(t_))),s0_+(e0_-s0_)*(j+1)/max(1,len(n(t_)))) for t_,s0_,e0_ in W for j,c in enumerate(n(t_))];q=0
    if ''.join(c[0] for c in ch)!=n(txt):print('  ! alignement',txt,'|',' '.join(w[0] for w in W))
    for b in tk:
        ws=[]
        for t in b['toks']:
            k=len(n(t['say']))
            if not k:continue
            i0=min(q,len(ch)-1);i1=min(q+k-1,len(ch)-1);q+=k;s=ch[i0][1];e=ch[i1][2]
            ws.append(dict(w=re.sub(r'[.,:…]+$','',t['w']),s=round(T+s-off,3),e=round(T+e-off,3),red=t['red'],stop=bool(re.search(r'[.,:?!]$',t['say']))))
        b['words']=ws;b['start']=ws[0]['s']-.04
    y=fx(x,v);out.append((T,y));T+=len(y)/SR
D=T+1.6
for i,b in enumerate(B):
    b['start']=round(max(0,b['start']),3) if i else 0
    del b['toks']
for i,b in enumerate(B):b['end']=B[i+1]['start'] if i+1<len(B) else round(D,3)
# horloge
h=lambda s:sum(int(p)*k for p,k in zip(s.split(':'),(3600,60,1)))
c=h(st['clock']);mem={};pl=''
for b in B:
    x=b['x'];d=b['end']-b['start'];pl=x.get('place',pl);b['place']=pl
    if 'jump' in x:c=h(x['jump'])
    if 'rewind' in x:b['c0']=c;c=mem[x['rewind']];b['c1']=c
    else:b['c0']=c;c+=d;b['c1']=c
    if 'id' in x:mem[x['id']]=c
w=np.zeros(int(D*SR))
for t,y in out:i=int(t*SR);y=y[:len(w)-i];w[i:i+len(y)]+=y
sf.write(f'out/tts/{name}.wav',w,SR);json.dump(dict(name=name,night=st['night'],deaths=st.get('deaths',3),linear=st.get('format')=='linear',dilemma=st.get('format')=='dilemma',killer=st.get('killer','mann'),du=st.get('du','du'),dur=D,beats=B),open('src/timeline.json','w'),ensure_ascii=False,indent=0)
print('durée',round(D,1),'mots',sum(len(b['words']) for b in B));print([(b['start'],b['shot']) for b in B if b['end']-b['start']<.45])
