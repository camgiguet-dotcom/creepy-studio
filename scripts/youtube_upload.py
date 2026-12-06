"""Met une Nacht finie en ligne sur YouTube (Short), programmée le soir à une heure de pointe allemande.
python scripts/youtube_upload.py out/NOM.mp4 out/NOM.txt STORY.json     secrets YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN
python scripts/youtube_upload.py --check                                vérifie juste l'accès
Créneaux (heure de Berlin) : 2 vidéos/jour -> 18:00, 21:00 (même compte Google que les autres chaînes : pas plus de 2 par jour). Chaque vidéo prend le premier créneau libre
APRÈS la dernière vidéo déjà programmée sur la chaîne (file d'attente continue, jamais 2 sur le même créneau).
YT_AT=now : publie tout de suite."""
import datetime as dt,json,os,sys,time,urllib.parse,urllib.request
from zoneinfo import ZoneInfo
SLOTS=[(18,0),(21,0)]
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
title=f"Nacht {n}: {S['title']} 🌙 Überlebst du? #shorts"[:100]
tags=[t.lstrip('#') for t in cap.split() if t.startswith('#')]+['grusel','horror deutsch','interaktiv','shorts']
desc=cap+'\n\nJede Nacht eine neue Geschichte. Folge Die letzte Nacht, wenn du wissen willst, wie es weitergeht. 🌙'
status={'selfDeclaredMadeForKids':False,'containsSyntheticMedia':True}
berlin=ZoneInfo('Europe/Berlin');now=dt.datetime.now(berlin)
def last_scheduled():
    _,_,b=http('GET','https://www.googleapis.com/youtube/v3/channels?part=contentDetails&mine=true',h=AUTH)
    up=json.loads(b)['items'][0]['contentDetails']['relatedPlaylists']['uploads'];ids=[];tok=''
    for _ in range(4):
        _,_,b=http('GET','https://www.googleapis.com/youtube/v3/playlistItems?part=contentDetails&maxResults=50&playlistId='+up+('&pageToken='+tok if tok else ''),h=AUTH)
        j=json.loads(b);ids+=[i['contentDetails']['videoId'] for i in j.get('items',[])];tok=j.get('nextPageToken')
        if not tok:break
    best=None
    for k in range(0,len(ids),50):
        _,_,b=http('GET','https://www.googleapis.com/youtube/v3/videos?part=status&id='+','.join(ids[k:k+50]),h=AUTH)
        for v in json.loads(b).get('items',[]):
            p=v['status'].get('publishAt')
            if p:
                t=dt.datetime.fromisoformat(p.replace('Z','+00:00')).astimezone(berlin)
                if best is None or t>best:best=t
    return best
last=last_scheduled() or now
if os.environ.get('YT_AFTER'):last=max(last,dt.datetime.fromisoformat(os.environ['YT_AFTER']).astimezone(berlin))
floor=max(now+dt.timedelta(minutes=20),last+dt.timedelta(minutes=1))
when=None;d=floor.date()
while when is None:
    for h,mi in SLOTS:
        c=dt.datetime(d.year,d.month,d.day,h,mi,tzinfo=berlin)
        if c>=floor:when=c;break
    d+=dt.timedelta(days=1)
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
if when:open('out/yt_last.txt','w').write(when.isoformat())
print(f"YouTube ✓ « {title} » -> https://youtube.com/shorts/{v.get('id')} | {v.get('status',{}).get('privacyStatus')}"+(f" | en ligne le {when:%d/%m à %H:%M} (Berlin)" if when else ''))
