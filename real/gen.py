"""Images photoréalistes gratuites (Z-Image Turbo, Apache 2.0) sur les machines GitHub.
gen.py liste FICHIER.json -> matrice ; gen.py image FICHIER.json NOM graine -> img/NOM-graine.png"""
import json,sys,subprocess,time,os
ST=" Real candid photograph, shot on a phone at night, only the available light, high ISO grain, slight softness, muted natural colours, natural skin texture, ordinary people, documentary realism, vertical photo. No text overlay, no watermark."
d=json.load(open(sys.argv[2]))
if sys.argv[1]=='liste':print('names='+json.dumps(list(d['shots'])));sys.exit()
n=sys.argv[3];s=int(sys.argv[4]);p=d['shots'][n]
for k,v in d['cast'].items():p=p.replace('{'+k+'}',v)
os.makedirs('img',exist_ok=True);t=time.time()
subprocess.run(['bin/sd-cli','--diffusion-model','m/z.gguf','--vae','m/ae.safetensors','--llm','m/q.gguf','-p',p+ST,'--cfg-scale','1.0','--steps',os.environ.get('STEPS','8'),'-W',os.environ.get('W','720'),'-H',os.environ.get('H','1280'),'-s',str(s),'-t','4','--diffusion-fa','--vae-tiling','-o',f'img/{n}-{s}.png'],check=True,env={**os.environ,'LD_LIBRARY_PATH':'bin'})
print('durée',round(time.time()-t),'s')
