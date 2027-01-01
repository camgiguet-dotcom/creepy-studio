"""Met une Nacht finie en ligne sur YouTube (Short), programmée le soir à une heure de pointe allemande.
python scripts/youtube_upload.py out/NOM.mp4 out/NOM.txt STORY.json     secrets YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN
python scripts/youtube_upload.py --check                                vérifie juste l'accès
Calé sur la fabrication (Camille, 2026-12-07) : les vidéos fabriquées la nuit sortent LE JOUR MÊME, dans l'ordre :
1re -> 18:00, 2e -> 20:30, 3e -> 22:30 (heure de Berlin). Instagram suit exactement le même calendrier.
YT_AT=now : publie tout de suite."""
import datetime as dt,json,os,re,sys,time,urllib.parse,urllib.request
from zoneinfo import ZoneInfo
SLOTS=[(18,0),(20,30),(22,30)]
def http(m,u,data=None,h=None,tries=5):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(u,data=data,method=m,headers=h or {}),timeout=900) as r:return r.status,dict(r.headers),r.read()
        except urllib.error.HTTPError as e:
            b=e.read().decode()[:800]
            if e.code<500 or i==tries-1:sys.exit(f'Erreur YouTube {e.code} : {b}')
        except Exception:
            if i==tries-1:raise
        time.sleep(10*(i+1))
_,_,b=http('POST','https://oauth2.googleapis.com/token',urllib.parse.urlencode({'client_id':os.environ['YT_CLIENT_ID'],'client_secret':os.environ['YT_CLIENT_SECRET'],'refresh_token':os.environ['YT_REFRESH_TOKEN'],'grant_type':'refresh_token'}).encode())
AUTH={'Authorization':'Bearer '+json.loads(b)['access_token']}
if '--check' in sys.argv:
    _,_,b=http('GET','https://www.googleapis.com/youtube/v3/channels?part=snippet,statistics&mine=true',h=AUTH)
    it=json.loads(b)['items'][0];print('Accès OK ->',it['snippet']['title'],it['statistics']);sys.exit(0)
mp4,txt,story=sys.argv[1:4]
S=json.load(open(story))
cap=open(txt).read().strip() if os.path.exists(txt) else S['caption']
n=int(S['night'])
hk=re.sub(r'#\S+','',cap.split('\n')[0]).strip() if not re.match(r'\s*nacht\s*\d',cap,re.I) else ''
title=(f"{hk[:90]} #shorts" if hk else f"Nacht {n}: {S['title']} 🌙 Überlebst du? #shorts")[:100]   # 2026-12-15 : retour à « Nacht N: Titre » (les titres-citations ont fait chuter les vues)
if S.get('format')=='dilemma':title=f"Nacht {n}: {S['title'][:78]} #shorts"
tags=[t.lstrip('#') for t in cap.split() if t.startswith('#')]+['grusel','horror deutsch','interaktiv','shorts']
desc=cap+'\n\nJede Nacht eine neue Geschichte. Folge Die letzte Nacht, wenn du wissen willst, wie es weitergeht. 🌙'
if S.get('format')=='dilemma':desc=cap+'\n\nFiktive Geschichte, animiert. Folge Die letzte Nacht für neue Geschichten.'
status={'selfDeclaredMadeForKids':False,'containsSyntheticMedia':True}
berlin=ZoneInfo('Europe/Berlin');now=dt.datetime.now(berlin)
def rank_today():  # rang de cette vidéo parmi celles fabriquées aujourd'hui (date de Berlin), d'après les Releases
    import subprocess
    try:rel=json.loads(subprocess.run(['gh','release','list','-L','50','--json','name,createdAt'],capture_output=True,text=True,check=True).stdout)
    except Exception:return 0
    today=[r['name'] for r in rel if dt.datetime.fromisoformat(r['createdAt'].replace('Z','+00:00')).astimezone(berlin).date()==now.date()]
    today=sorted(set(today));me=os.path.basename(mp4)[:-4]
    return today.index(me) if me in today else len(today)
k=rank_today();h,mi=SLOTS[k%3];d=now.date()+dt.timedelta(days=k//3)
when=dt.datetime(d.year,d.month,d.day,h,mi,tzinfo=berlin)
if when<now+dt.timedelta(minutes=20):when=None   # créneau déjà passé : tout de suite
if os.environ.get('YT_AT')=='now':when=None
if when:status.update(privacyStatus='private',publishAt=when.astimezone(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'))
else:status['privacyStatus']='public'
meta=json.dumps({'snippet':{'title':title,'description':desc,'tags':tags[:20],'categoryId':'24','defaultLanguage':'de','defaultAudioLanguage':'de'},'status':status}).encode()
size=os.path.getsize(mp4)
_,hd,_=http('POST','https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status',data=meta,
            h={**AUTH,'Content-Type':'application/json; charset=UTF-8','X-Upload-Content-Type':'video/mp4','X-Upload-Content-Length':str(size)})
loc=hd.get('Location') or hd.get('location')
with open(mp4,'rb') as f:_,_,b=http('PUT',loc,data=f.read(),h={**AUTH,'Content-Type':'video/mp4'},tries=3)
v=json.loads(b)
print(f"YouTube ✓ « {title} » -> https://youtube.com/shorts/{v.get('id')} | {v.get('status',{}).get('privacyStatus')}"+(f" | en ligne le {when:%d/%m à %H:%M} (Berlin)" if when else ''))
