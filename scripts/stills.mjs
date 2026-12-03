// planche de contrôle légère : node scripts/stills.mjs [debut fin]  -> out/st/*.jpg (1 navigateur, basse priorité)
import {renderStill,selectComposition,openBrowser} from '@remotion/renderer';import fs from 'fs';
const fr=JSON.parse(fs.readFileSync('out/frames.json'));const [a=0,b=fr.length]=process.argv.slice(2).map(Number);fs.mkdirSync('out/st',{recursive:true});
const br=await openBrowser('chrome');const c=await selectComposition({serveUrl:'out/bundle',id:'Nacht',puppeteerInstance:br});
for(let i=a;i<Math.min(b,fr.length);i++)await renderStill({serveUrl:'out/bundle',composition:c,frame:Math.min(fr[i],c.durationInFrames-1),output:`out/st/${String(i).padStart(3,'0')}.jpg`,imageFormat:'jpeg',scale:.25,puppeteerInstance:br});
await br.close({silent:true});
