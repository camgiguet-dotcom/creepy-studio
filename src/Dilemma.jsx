// Format « dilemma » (Camille, 2027-01-01) : tueur dès la 1re image, compte à rebours, règles, tension continue.
import React from 'react';import {useCurrentFrame,useVideoConfig,Audio,staticFile} from 'remotion';
import '@fontsource/montserrat/700.css';import '@fontsource/inter/500.css';import '@fontsource/inter/700.css';import '@fontsource/oswald/700.css';
import tl from './timeline.json';import {PLANS} from './plans.jsx';import {Defs,CAST,KILLER,LEUTE,cl,ez} from './perso.jsx';import {ORTE,DINGE} from './welt.jsx';
if(tl.killer)CAST.killer=tl.killer;if(tl.du)CAST.du=tl.du;
const B=tl.beats,YEL='#ffc21f',RED='#ff4a33',two=n=>String(Math.floor(n)).padStart(2,'0');
const STOP=new Set('einen einem einer einer deine deinen deiner dieser'.split(' '));
const groups=b=>{const G=[];let g=[];for(const w of b.words){const len=g.reduce((s,q)=>s+q.w.length+1,0)+w.w.length;if(g.length&&(g.length>=3||len>17)){G.push(g);g=[]}g.push(w);if(w.stop){G.push(g);g=[]}}if(g.length)G.push(g);return G};
B.forEach(b=>{b.G=groups(b);b.G.forEach(g=>{const c=[...g].filter(w=>!STOP.has(w.w.toLowerCase())).sort((a,z)=>z.w.length-a.w.length)[0];if(c&&!g.some(w=>w.red)&&c.w.length>3)c.yel=1})});
let ort;B.forEach(b=>{ort=b.x.ort||ort;if(ort&&!b.x.ort)b.x.ort0=ort});   // le lieu reste jusqu'au prochain « ort »
const P=[];B.forEach(b=>{const c=[[b.shot,{}],...(b.x.cuts||[])],L=(b.end-b.start)/c.length;c.forEach(([n,o],k)=>{const {cuts,fx,...x}=b.x;P.push({n,b,fx:k?o.fx:fx,x:{uhr:two(b.c0/3600%24)+':'+two(b.c0/60%60),ort:x.ort||x.ort0,...(k?{}:x),...o},s:b.start+k*L,e:b.start+(k+1)*L})})});
P.forEach((p,i)=>{if(i&&p.x.suite)p.join=1});
// compte à rebours : du beat x.zeitAn au beat x.zeitAus
const secs=(z=>z>1?z:60)(B.find(b=>b.x.zeitAn)?.x.zeitAn);const z0=B.find(b=>b.x.zeitAn)?.start,z1=B.find(b=>b.x.zeitAus)?.start;
export const Textur=()=><svg width={1080} height={1920} style={{position:'absolute',inset:0,opacity:.34,mixBlendMode:'multiply'}}><filter id="papier"><feTurbulence type="fractalNoise" baseFrequency=".55 .09" numOctaves="3" seed="4"/><feColorMatrix values="0 0 0 0 .45 0 0 0 0 .42 0 0 0 0 .38 0 0 0 1.5 -.45"/></filter><rect width={1080} height={1920} filter="url(#papier)"/></svg>;
export const Bild=({p,t,T,k=.5,m=0})=>{const S=PLANS[p.n];return <svg width="100%" height="100%" viewBox="0 0 1080 1920" style={{position:'absolute',inset:0}}><Defs/><S t={t} T={T} k={k} x={p.x} m={m}/></svg>};
export const Dilemma=()=>{const f=useCurrentFrame(),{fps}=useVideoConfig(),T=f/fps;let i=P.findLastIndex(p=>T>=p.s);if(i<0)i=0;let a=i;while(P[a].join)a--;const p=P[a],t=T-p.s;let e=a;while(P[e+1]?.join)e++;const k=cl(t/(P[e].e-p.s));
 let bi=B.findLastIndex(b=>T>=b.start);if(bi<0)bi=0;const b=B[bi],gi=b.G.findLastIndex(g=>T>=g[0].s-.04),g=b.G[gi],last=bi===B.length-1;
 const sp=b.v!=='N'&&b.words.some(w=>T>=w.s&&T<=w.e),m=sp?.25+.75*Math.abs(Math.sin(T*17)*Math.cos(T*7.3)):0;
 const hit=P[i].fx==='hit'?T-P[i].s:9,j=hit<.4?1-hit/.4:0,zo=(1+.07*k)*(1+.10*(1-ez(t/.16)))*(1+.05*j);
 const red=z0!=null&&T>z0&&T<(z1??1e9)?cl((T-z0)/((z1||tl.dur)-z0)):0,rest=Math.max(0,Math.ceil(secs*(1-red)));const clock=b.c0+(b.c1-b.c0)*cl((T-b.start)/(b.end-b.start));
 const voll=['zeit','regel'].includes(p.n);
 return <div style={{position:'absolute',inset:0,background:'#000',overflow:'hidden'}}><Audio src={staticFile(tl.name+'.wav')}/>
  <div style={{position:'absolute',inset:0,transformOrigin:'50% 44%',transform:`translate(${Math.sin(T*1.1)*5+j*18*Math.sin(T*95)}px,${Math.cos(T*.9)*6+j*18*Math.cos(T*83)}px) rotate(${Math.sin(T*.6)*.35}deg) scale(${zo})`}}><Bild p={p} t={t} T={T} k={k} m={m}/></div>
  <Textur/>
  {red>0&&<div style={{position:'absolute',inset:0,background:`radial-gradient(ellipse at 50% 45%,rgba(0,0,0,0) 50%,rgba(190,20,10,${.18+.34*red*(0.6+.4*Math.sin(T*(4+6*red)))}) 100%)`}}/>}
  {j>0&&T>.6&&<div style={{position:'absolute',inset:0,background:'#ff2a1a',mixBlendMode:'multiply',opacity:.5*j}}/>}
  <div style={{position:'absolute',left:0,right:0,top:0,height:420,background:'linear-gradient(180deg,rgba(0,0,0,.6),rgba(0,0,0,0))'}}/><div style={{position:'absolute',left:0,right:0,bottom:0,height:900,background:'linear-gradient(0deg,rgba(0,0,0,.82) 20%,rgba(0,0,0,0))'}}/>
  {!voll&&<div style={{position:'absolute',left:70,top:180,color:'#ff5a3c',fontFamily:'Courier New,monospace',fontWeight:700,fontSize:62,textShadow:'0 0 18px rgba(255,70,40,.7)'}}>{two(clock/3600%24)}:{two(clock/60%60)}</div>}
  {red>0&&!voll&&<div style={{position:'absolute',right:70,top:176,color:'#ff5a3c',border:'4px solid #ff5a3c',borderRadius:8,padding:'6px 18px',textAlign:'center',background:'rgba(20,4,2,.7)',transform:`scale(${1+.06*(1-(T%1))})`}}><div style={{fontFamily:'Inter',fontWeight:700,fontSize:20,color:'#f3d9cc',letterSpacing:3}}>NOCH</div><div style={{fontFamily:'Courier New,monospace',fontWeight:700,fontSize:56,lineHeight:1}}>{two(rest/60)}:{two(rest%60)}</div></div>}
  {g&&<div style={{position:'absolute',top:1300,left:50,right:50,textAlign:'center',fontFamily:'Montserrat',fontWeight:700,fontSize:g.reduce((s,w)=>s+w.w.length+1,0)>17?70:84,lineHeight:1.12,textTransform:'uppercase',color:'#fff',WebkitTextStroke:'10px #000',paintOrder:'stroke fill',textShadow:'0 8px 14px rgba(0,0,0,.8)'}}>{g.map((w,q)=><span key={q} style={{display:'inline-block',margin:'0 17px',color:w.red?RED:w.yel?YEL:'#fff',opacity:T>=w.s-.05?1:0,transform:`scale(${1+.25*(1-ez((T-w.s+.05)/.12))})`}}>{w.w}</span>)}</div>}
  {last&&b.x.cta&&<div style={{position:'absolute',top:1500,width:1080,textAlign:'center',opacity:cl((t-.5)/.3)}}><span style={{fontFamily:'Inter',fontWeight:700,fontSize:38,color:'#fff',background:'#c9281b',borderRadius:50,padding:'18px 42px'}}>{b.x.cta}</span></div>}
 </div>};
const PL={plans:[['zeit',{}],['spion',{}],['spion',{killer:'nachbar'}],['polizist',{}],['augen',{}],['flur',{who:1}],['block',{}],['hinter',{}],['fuesse',{}],['funk',{}],['rad',{}],['kette',{}],['nacken',{}],['raus',{}],['tuer',{klinke:1}],['leer',{}],['fotos',{alle:1}],['handy',{msg:'Nicht umdrehen.|Ich bin noch da.'}],['bett',{}],['du',{ort:'bahn'}],['person',{ort:'laden',wer:'kollegin'}],['fern',{ort:'parkhaus'}],['fern',{ort:'wald',nah:1}],['ort',{ort:'keller',dunkel:1}],['fenster',{}],['schrank',{}],['lenkrad',{who:1}],['rueckspiegel',{}],['lift',{auf:1,nr:'7'}],['anruf',{name:'Mama'}],['kamera',{ort:'treppenhaus',who:1}],['zettel',{txt:'ER IST|NOCH DA'}],['dunkel',{smile:1}],['schatten',{}],['spiegel',{}],['schacht',{}],['rennen',{ort:'krankenhaus',who:1}],['griff',{ort:'strasse'}],['frage',{a:'Treppe',b:'Aufzug'}],['regel',{n:3}]],
 leute:[...Object.keys(KILLER).map(k=>['mann',{art:k}]),...Object.keys(LEUTE).map(w=>['person',{wer:w,ort:'treppenhaus'}])],
 orte:[...Object.keys(ORTE).map(o=>['ort',{ort:o}]),...Object.keys(DINGE).map(w=>['ding',{was:w}])]};
export const Planche=({n='plans'})=><div style={{position:'absolute',inset:0,background:'#333',display:'flex',flexWrap:'wrap',alignContent:'flex-start'}}>{PL[n].map(([p,x],i)=><div key={i} style={{position:'relative',width:270,height:480,overflow:'hidden'}}><Bild p={{n:p,x}} t={1.5} T={4.3} m={.5}/></div>)}</div>;
