"""Voix + nappe sombre + bruitages 100 % synthétisés (aucun son repris). usage: mix.py NOM -> public/NOM.wav"""
import json,sys,numpy as np,soundfile as sf,scipy.signal as ss
SR=44100;rng=np.random.default_rng(7);tl=json.load(open('src/timeline.json'));n=tl['name'];D=tl['dur'];L=int(D*SR)
v,_=sf.read(f'out/tts/{n}.wav');v=v[:L];v=np.pad(v,(0,L-len(v)))
tm=lambda d:np.arange(int(d*SR))/SR
nm=lambda x:x/(np.abs(x).max()+1e-9)
def bp(x,a,b):return ss.sosfilt(ss.butter(2,[a,b],'band',fs=SR,output='sos'),x)
def lp(x,a):return ss.sosfilt(ss.butter(2,a,fs=SR,output='sos'),x)
nz=lambda d:rng.standard_normal(int(d*SR))
def rev(x,d=1.4,g=.35):
    ir=nz(d)*np.exp(-tm(d)*4.5/d);ir=lp(ir,3500);ir/=np.sqrt((ir**2).sum());w=ss.fftconvolve(x,ir);w[:len(x)]+=0;o=w*g;o[:len(x)]+=x;return o
def vib():
    t=tm(.75);g=((t%.38)<.26)*1.;g=lp(g,60);return nm((np.sign(np.sin(2*np.pi*155*t))*.4+np.sin(2*np.pi*155*t))*g+.15*bp(nz(.75),1500,3500)*g)
def ding():t=tm(.9);return nm(sum(w*np.sin(2*np.pi*f*t)*np.exp(-t*k) for f,w,k in((1174,1,6),(2349,.4,9),(1760,.6,5)))*np.minimum(1,t/.003))
def bell():
    o=np.zeros(int(2.2*SR))
    for d,f in((0,659),(.55,523)):
        t=tm(1.6);x=sum(w*np.sin(2*np.pi*f*m*t)*np.exp(-t*k) for m,w,k in((1,1,2.6),(2.01,.5,4),(3.02,.3,6),(4.2,.15,9)))*np.minimum(1,t/.002);i=int(d*SR);o[i:i+len(x)]+=x[:len(o)-i]
    return nm(rev(o,1.2,.4))
def hit():t=tm(1.3);return nm(rev(np.sin(2*np.pi*(42*t+26*(1-np.exp(-t*14))/14*6))*np.exp(-t*4)+.5*lp(nz(1.3),900)*np.exp(-t*22),1.5,.5))
def death():
    t=tm(2);x=np.sin(2*np.pi*(33*t+40*(1-np.exp(-t*9))/9*5))*np.exp(-t*2.2)*1.3+lp(nz(2),1600)*np.exp(-t*12)*.7
    x+=sum(np.sin(2*np.pi*f*t*(1-.012*t)) for f in(233,247,349,370,523,554))*.09*np.exp(-t*2.4);return nm(rev(x,2,.5))
def rew():
    t=tm(1.05);f=500+1700*(t/1.05)+350*np.sin(2*np.pi*17*t);return nm(.35*ss.sawtooth(2*np.pi*np.cumsum(f)/SR)*np.abs(np.sin(2*np.pi*11*t))+.8*bp(nz(1.05),900,5000)*(.5+.5*np.sin(2*np.pi*22*t)))*np.minimum(1,(1.05-t)/.1)
def steps(k=4,g=.36):
    o=np.zeros(int((k*g+.6)*SR))
    for j in range(k):t=tm(.3);x=np.sin(2*np.pi*68*t)*np.exp(-t*22)+.35*lp(nz(.3),700)*np.exp(-t*34);i=int(j*g*SR);o[i:i+len(x)]+=x
    return nm(rev(o,.8,.3))
def glass():
    o=lp(nz(1.6),9000)*np.exp(-tm(1.6)*26)*.8
    for _ in range(46):
        d=rng.uniform(.06,.4);t=tm(d);x=np.sin(2*np.pi*rng.uniform(2300,8200)*t)*np.exp(-t*18)*rng.uniform(.1,.5);i=int(rng.exponential(.22)*SR)
        if i+len(x)<len(o):o[i:i+len(x)]+=x
    return nm(rev(o,1.2,.35))
def lock():
    o=np.zeros(int(.6*SR))
    for d,a in((0,.6),(.13,1)):t=tm(.15);x=(bp(nz(.15),900,5200)*np.exp(-t*55)+.6*np.sin(2*np.pi*190*t)*np.exp(-t*40))*a;i=int(d*SR);o[i:i+len(x)]+=x
    return nm(o)
def creak():t=tm(1.3);f=180+90*np.sin(2*np.pi*.8*t)+50*np.sin(2*np.pi*3.1*t);return nm(rev(bp(ss.sawtooth(2*np.pi*np.cumsum(f*.35)/SR),300,2600)*np.sin(np.pi*t/1.3)*(.6+.4*np.sin(2*np.pi*23*t)),1,.4))
def rule():t=tm(.6);return nm(np.sin(2*np.pi*95*t)*np.exp(-t*12)+.5*bp(nz(.6),700,4000)*np.exp(-t*45))
def whoosh(d=.28):x=nz(d);t=np.linspace(0,1,len(x));return nm(bp(x,300,2600)*np.sin(np.pi*t)**2)
def tick():t=tm(.06);return nm(np.sin(2*np.pi*1900*t)*np.exp(-t*90)+.5*bp(nz(.06),2500,8000)*np.exp(-t*130))
def riser(d):t=tm(d);k=t/d;return nm((sum(np.sin(2*np.pi*np.cumsum(f*(1+.5*k))/SR) for f in(110,116.5,165))*.4+bp(nz(d),600,4500)*.6*k)*k**2)
def heart():
    o=np.zeros(int(.9*SR))
    for d,a in((0,1),(.23,.7)):t=tm(.3);x=np.sin(2*np.pi*(48*t))*np.exp(-t*15)*a*np.minimum(1,t/.008);i=int(d*SR);o[i:i+len(x)]+=x
    return nm(o)
def breath():
    t=tm(1.7);return nm(bp(nz(1.7),350,2200)*(np.sin(np.pi*np.clip(t/.75,0,1))**2+.8*np.sin(np.pi*np.clip((t-.85)/.8,0,1))**2))
def static():t=tm(.5);return nm(bp(nz(.5),800,6000)*(.4+.6*(rng.random(len(t))>.5))*np.exp(-t*3)+.5*np.sin(2*np.pi*1400*t)*np.exp(-t*14))
def lull():   # boîte à musique originale, mineur, légèrement fausse
    o=np.zeros(int(3.4*SR))
    for j,(f,d) in enumerate(((587,0),(698,.36),(659,.72),(554,1.08),(587,1.5),(440,1.98))):
        t=tm(1.3);f*=1+.006*np.sin(j*2.3);x=sum(w*np.sin(2*np.pi*f*m*t)*np.exp(-t*k) for m,w,k in((1,1,4),(3.01,.35,8),(5.4,.12,14)));i=int(d*SR);e=min(len(o),i+len(x));o[i:e]+=x[:e-i]
    return nm(rev(o,1.6,.6))
def lamp():t=tm(.9);return nm(bp(nz(.9),1500,7000)*np.exp(-t*60)+.8*np.sin(2*np.pi*120*t)*np.exp(-t*45)+.28*np.sign(np.sin(2*np.pi*100*t))*np.exp(-t*3)*(.5+.5*(rng.random(len(t))>.3)))
def chain():
    o=np.zeros(int(1.7*SR))
    for j in range(13):
        t=tm(.22);f=rng.uniform(1700,4200);x=sum(np.sin(2*np.pi*f*m*t)*w for m,w in((1,1),(1.47,.6),(2.13,.4)))*np.exp(-t*24)*rng.uniform(.3,1);i=int((.05+j*.11+rng.uniform(0,.04))*SR);e=min(len(o),i+len(x));o[i:e]+=x[:e-i]
    return nm(rev(o,.9,.35))
def drip():
    o=np.zeros(int(1.9*SR))
    for d in(0,.62,1.2):
        t=tm(.35);x=np.sin(2*np.pi*np.cumsum(700+900*np.exp(-t*30)+500*t)/SR)*np.exp(-t*20);i=int(d*SR);o[i:i+len(x)]+=x
    return nm(rev(o,1,.5))
def ring():t=tm(1.5);return nm(np.sin(2*np.pi*425*t)*((t%1.5)<1.0)*np.minimum(1,t/.01))
def siren():t=tm(2.4);f=435+145*(np.floor(t/.5)%2);return nm(rev(lp(np.sign(np.sin(2*np.pi*np.cumsum(f)/SR)),1500)*np.sin(np.pi*t/2.4),1.4,.6))
def knock():   # trois coups sur une porte en bois
    o=np.zeros(int(1.5*SR))
    for d,a in((0,1),(.24,.85),(.5,1)):t=tm(.3);x=(np.sin(2*np.pi*120*t)*np.exp(-t*32)+.6*np.sin(2*np.pi*265*t)*np.exp(-t*48)+.5*lp(nz(.3),1800)*np.exp(-t*80))*a;i=int(d*SR);o[i:i+len(x)]+=x
    return nm(rev(o,.9,.3))
def door():   # porte qui claque dans une cage d'escalier
    t=tm(1.1);return nm(rev(np.sin(2*np.pi*62*t)*np.exp(-t*13)+.9*lp(nz(1.1),1300)*np.exp(-t*30),1.8,.6))
FX=dict(heart=(heart,.5),knock=(knock,.6),door=(door,.6),drip=(drip,.24),ring=(ring,.13),siren=(siren,.12),lamp=(lamp,.26),chain=(chain,.17),static=(static,.2),lull=(lull,.2),breath=(breath,.26),vib=(vib,.20),ding=(ding,.13),bell=(bell,.34),hit=(hit,.42),death=(death,.75),rew=(rew,.2),steps=(steps,.5),glass=(glass,.4),lock=(lock,.4),creak=(creak,.28),rule=(rule,.4))
bus=np.zeros((L,2));ev=[]
def put(x,t,g,pan=0):
    i=max(0,int(t*SR));j=min(L,i+len(x))
    if j>i:bus[i:j,0]+=x[:j-i]*g*(1-max(0,pan));bus[i:j,1]+=x[:j-i]*g*(1+min(0,pan))
prev=None
for k,b in enumerate(tl['beats']):
    x=b['x'];s=b['start']
    if 'fx' in x:
        f,g=FX[x['fx']];put(f(),s-(.05 if x['fx'] in('bell','glass','vib')else 0),g,rng.uniform(-.25,.25) if x['fx']=='glass' else 0);ev.append((s,x['fx']))
    elif tl.get('dilemma') and b['shot']=='zeit':put(rule(),s,.4)
    elif prev!=(b['shot'],x.get('z'),x.get('m')) and k:put(whoosh(),s-.12,.055,rng.uniform(-.4,.4))
    if x.get('choice'):
        d=b['end']-s;put(riser(d),s,.17)
        for h in range(int(d/.5)):put(tick(),s+.25+h*.5,.16)
        for h in range(int(d/.95)):put(heart(),s+h*.95,.5)
    if b['shot']=='end1':
        for q in range(tl['deaths']+1):put(tick(),s+.4+q*.18,.2)
    prev=(b['shot'],x.get('z'),x.get('m'))
if tl.get('dilemma'):   # compte à rebours : tic-tac puis coeur qui accélère, montée avant la fin
    a=next((b['start'] for b in tl['beats'] if b['x'].get('zeitAn')),None);z=next((b['start'] for b in tl['beats'] if b['x'].get('zeitAus')),D)
    if a is not None:
        q=a
        while q<z:put(tick(),q,.10,.3 if int(q*2)%2 else -.3);q+=1-.5*(q-a)/(z-a)
        q=a+.45*(z-a)
        while q<z:put(heart(),q,.34);q+=1.05-.45*(q-a)/(z-a)
        put(riser(4),z-4,.15)
# nappe : drone grave + souffle + grappe dissonante lente
t=np.arange(L)/SR;dr=np.zeros((L,2))
for ch,de in((0,0),(1,.11)):
    dr[:,ch]=.5*np.sin(2*np.pi*(41.2+de)*t)+.35*np.sin(2*np.pi*(61.7+de)*t+1)*(.6+.4*np.sin(2*np.pi*.07*t))+.12*np.sin(2*np.pi*(146.8+de)*t)*(.5+.5*np.sin(2*np.pi*.05*t))+.10*np.sin(2*np.pi*(155.6-de)*t)*(.5+.5*np.sin(2*np.pi*.063*t+2))+.5*lp(rng.standard_normal(L),260)
dr/=np.abs(dr).max();day=next((b['start'] for b in tl['beats'] if 'jump' in b['x']),D);dead=[(b['start'],b['end']) for b in tl['beats'] if b['shot'] in('death','end1')];env=np.ones(L)
for a,b_ in dead:env[int((a-.15)*SR):int(a*SR)]=.1
env=ss.sosfiltfilt(ss.butter(1,6,fs=SR,output='sos'),env)
duck=lp(np.abs(v),8);duck=1-.35*np.clip(duck/(np.percentile(duck,95)+1e-9),0,1)
mix=np.c_[v,v]*.95+dr*env[:,None]*.20*duck[:,None]+bus*(.6+.4*duck[:,None])
f=int(.6*SR);mix[-f:]*=np.linspace(1,0,f)[:,None];mix=np.tanh(mix*1.15)*.94
sf.write(f'public/{n}.wav',mix,SR)
rms=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);print('niveau mix',round(rms(mix),1),'dB · crête',round(np.abs(mix).max(),2),'· bruitages',len(ev))
