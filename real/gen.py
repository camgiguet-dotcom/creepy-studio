"""Images photoréalistes gratuites (Z-Image Turbo, Apache 2.0) sur les machines GitHub.
gen.py liste A.json B.json     -> matrice GitHub (toutes les images, ou seulement "todo")
gen.py image A.json NOM GRAINE -> img/<fichier>/<nom>.jpg
gen.py planche A.json DOSSIER  -> ajoute les nouvelles images au dossier + real/planches/<fichier>.jpg (à regarder)"""
import glob,json,os,shutil,subprocess,sys,time,zlib
ST=" Real candid photograph, shot on a phone at night, only the available light, high ISO grain, slight softness, muted natural colours, natural skin texture, ordinary people, documentary realism, vertical photo. No text overlay, no watermark."
K=lambda f:os.path.basename(f)[:-5]
m=sys.argv[1]
if m=='liste':
    it=[]
    for f in sys.argv[2:]:
        d=json.load(open(f));g=int(os.environ.get('SEED') or d.get('seed',1));only=(os.environ.get('ONLY') or '').split() or d.get('todo') or list(d['shots'])
        it+=[dict(f=f,k=K(f),n=n,s=g) for n in only]
    print('items='+json.dumps(it));print('files='+' '.join(sys.argv[2:]))
elif m=='image':
    f,n,s=sys.argv[2],sys.argv[3],int(sys.argv[4]);d=json.load(open(f));p=d['shots'][n]
    for k,v in d.get('cast',{}).items():p=p.replace('{'+k+'}',v)
    o=f'img/{K(f)}';os.makedirs(o,exist_ok=True);t=time.time()
    subprocess.run(['bin/sd-cli','--diffusion-model','m/z.gguf','--vae','m/ae.safetensors','--llm','m/q.gguf','-p',p+ST,'--cfg-scale','1.0','--steps','8','-W','720','-H','1280','-s',str(s*1000+zlib.crc32(n.encode())%1000),'-t','4','--diffusion-fa','--vae-tiling','-o','x.png'],check=True,env={**os.environ,'LD_LIBRARY_PATH':'bin'})
    subprocess.run(['python3','-c',"import subprocess,sys;subprocess.run(['pip','install','-q','pillow'],check=True);from PIL import Image;Image.open('x.png').convert('RGB').save(sys.argv[1],quality=93)",f'{o}/{n}.jpg'],check=True)
    print('durée',round(time.time()-t),'s')
else:
    from PIL import Image,ImageDraw
    f,o=sys.argv[2],sys.argv[3]
    for j in glob.glob(f'img/{K(f)}/*.jpg'):shutil.copy(j,o)
    N=list(json.load(open(f))['shots']);W,H,c=300,533,6;r=-(-len(N)//c);S=Image.new('RGB',(W*c,(H+34)*r),'#222');D=ImageDraw.Draw(S)
    for i,n in enumerate(N):
        x,y=i%c*W,i//c*(H+34);D.text((x+6,y+6),n,fill='white',font_size=22)
        if os.path.exists(f'{o}/{n}.jpg'):S.paste(Image.open(f'{o}/{n}.jpg').resize((W,H)),(x,y+34))
        else:D.text((x+60,y+260),'MANQUE',fill='red',font_size=40)
    os.makedirs('real/planches',exist_ok=True);S.save(f'real/planches/{K(f)}.jpg',quality=86)
