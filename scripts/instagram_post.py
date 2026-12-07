"""Publie sur Instagram (@die.letzte.nacht) la prochaine Nacht pas encore postée (ordre des numéros), en Reel, API officielle de Meta.
Secrets : IG_TOKEN (utilisateur système zodiac-publisher), IG_USER_ID ; GH_TOKEN pour lire les Releases.
  python scripts/instagram_post.py                 -> publie la suivante des vidéos fabriquées aujourd'hui
  python scripts/instagram_post.py --at 20:30      -> attend cette heure (Berlin) puis publie
  python scripts/instagram_post.py --name 003-x    -> publie cette vidéo-là
  python scripts/instagram_post.py --check         -> vérifie l'accès
4K réduite en 1080x1920. Suivi : un fichier par vidéo dans posted/instagram/."""
import datetime as dt,glob,json,os,subprocess,sys,time,urllib.parse,urllib.request
from zoneinfo import ZoneInfo
API='https://graph.facebook.com/v24.0';TOKEN=os.environ['IG_TOKEN'];IG=os.environ.get('IG_USER_ID') or '17841434408192199'
REPO=os.environ.get('GITHUB_REPOSITORY','camgiguet-dotcom/creepy-studio');POSTED='posted/instagram'
def call(m,u,p=None,data=None,h=None):
    if p:u+=('&' if '?' in u else '?')+urllib.parse.urlencode(p)
    try:
        with urllib.request.urlopen(urllib.request.Request(u,data=data,method=m,headers=h or {}),timeout=600) as r:return json.loads(r.read() or b'{}')
    except urllib.error.HTTPError as e:raise SystemExit(f'Erreur Instagram {e.code} : {e.read().decode()[:600]}')
def gh(*a):return subprocess.run(['gh',*a,'--repo',REPO],check=True,capture_output=True,text=True).stdout
if '--check' in sys.argv:
    print('Accès OK ->',call('GET',f'{API}/{IG}',{'fields':'username,followers_count,media_count','access_token':TOKEN}));sys.exit(0)
os.makedirs(POSTED,exist_ok=True);done=set(os.listdir(POSTED))
valid={os.path.basename(f)[:-5] for f in glob.glob('stories/done/*.json')}   # écarte les versions archivées
rel=json.loads(gh('release','list','--limit','200','--json','tagName,name,createdAt'))
byname={}
for r in sorted(rel,key=lambda r:r['createdAt']):
    if r['tagName'].startswith('video-') and r['name'] in valid:byname[r['name']]=r['tagName']   # garde la plus récente
if '--name' in sys.argv:todo=[sys.argv[sys.argv.index('--name')+1]]
else:
    b=ZoneInfo('Europe/Berlin');today=dt.datetime.now(b).date()
    if today<dt.date(2026,12,8):todo=sorted(n for n in byname if n not in done)   # 07/12 : on finit Nacht 2-4
    else:  # calé sur YouTube : seulement les vidéos fabriquées cette nuit (date de Berlin), dans l'ordre
        made={r['name'] for r in rel if r['name'] in valid and dt.datetime.fromisoformat(r['createdAt'].replace('Z','+00:00')).astimezone(b).date()==today}
        todo=sorted(n for n in made if n not in done)
if '--at' in sys.argv:
    b=ZoneInfo('Europe/Berlin');h,mi=map(int,sys.argv[sys.argv.index('--at')+1].split(':'))
    t=dt.datetime.now(b).replace(hour=h,minute=mi,second=0,microsecond=0);w=(t-dt.datetime.now(b)).total_seconds()
    if w>0:print(f'Attente jusqu à {h:02d}:{mi:02d} Berlin ({w/60:.0f} min)',flush=True);time.sleep(max(0,w-240))  # ~4 min de préparation
if not todo:print('Rien à publier sur Instagram.');sys.exit(0)
name=todo[0];tag=byname[name]
os.makedirs('dl',exist_ok=True);gh('release','download',tag,'-p',f'{name}.mp4','-p',f'{name}.txt','-D','dl','--clobber')
cap=open(f'dl/{name}.txt').read().strip() if os.path.exists(f'dl/{name}.txt') else name
cap+='\n\nJede Nacht eine neue Geschichte. Folge @die.letzte.nacht 🌙'
v='dl/ig.mp4'
subprocess.run(['ffmpeg','-y','-v','error','-i',f'dl/{name}.mp4','-vf','scale=1080:1920:flags=lanczos,fps=30','-c:v','libx264','-preset','slow','-crf','18',
                '-maxrate','20M','-bufsize','40M','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',v],check=True)
size=os.path.getsize(v);print(f'{name} -> {size/1e6:.1f} Mo',flush=True)
cid=None
c=call('POST',f'{API}/{IG}/media',{'media_type':'REELS','upload_type':'resumable','caption':cap,'share_to_feed':'true','thumb_offset':'1500','access_token':TOKEN})
try:
    call('POST',c.get('uri') or f'https://rupload.facebook.com/ig-api-upload/v24.0/{c["id"]}',data=open(v,'rb').read(),h={'Authorization':f'OAuth {TOKEN}','offset':'0','file_size':str(size)})
    cid=c['id']
except SystemExit as e:print('envoi direct refusé :',e)
if not cid:  # Instagram va chercher la version 1080p mise dans la Release
    os.replace(v,f'dl/{name}-ig.mp4');gh('release','upload',tag,f'dl/{name}-ig.mp4','--clobber')
    url=f'https://github.com/{REPO}/releases/download/{tag}/{name}-ig.mp4';print('Envoi par lien :',url)
    cid=call('POST',f'{API}/{IG}/media',{'media_type':'REELS','video_url':url,'caption':cap,'share_to_feed':'true','thumb_offset':'1500','access_token':TOKEN})['id']
for _ in range(90):
    st=call('GET',f'{API}/{cid}',{'fields':'status_code,status','access_token':TOKEN})
    if st.get('status_code')=='FINISHED':break
    if st.get('status_code') in('ERROR','EXPIRED'):raise SystemExit(f'Traitement refusé : {st}')
    time.sleep(10)
else:raise SystemExit('Traitement trop long.')
pub=call('POST',f'{API}/{IG}/media_publish',{'creation_id':cid,'access_token':TOKEN})
print('Instagram ✓',name,'id',pub.get('id'))
open(f'{POSTED}/{name}','w').write(str(pub.get('id')))
