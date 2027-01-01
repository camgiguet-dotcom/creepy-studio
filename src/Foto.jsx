// Format RÉALISTE (Camille, 2027-01-01) : images photoréalistes, caméra à l'épaule, aucun dessin.
import React from 'react';import {useCurrentFrame,useVideoConfig,Audio,Img,staticFile} from 'remotion';
import '@fontsource/montserrat/700.css';import '@fontsource/inter/500.css';import '@fontsource/inter/700.css';
import tl from './timeline.json';
const cl=v=>Math.max(0,Math.min(1,v)),B=tl.beats,RED='#ff3b3b';
const groups=b=>{const G=[];let g=[];for(const w of b.words){const len=g.reduce((s,q)=>s+q.w.length+1,0)+w.w.length;if(g.length&&(g.length>=4||len>20)){G.push(g);g=[]}g.push(w);if(w.stop){G.push(g);g=[]}}if(g.length)G.push(g);return G};
B.forEach(b=>{b.G=groups(b)});
// liste des plans : chaque beat + ses cuts (parts égales) ; un plan = image + cadrage f:[x%,y%,zoom début,zoom fin] + cam
const P=[];B.forEach(b=>{const c=[[b.shot,{}],...(b.x.cuts||[]).map(q=>Array.isArray(q)?q:[q,{}])],L=(b.end-b.start)/c.length;c.forEach(([n,o],k)=>{const {cuts,fx,...x}=b.x;P.push({n,x:k?{...o}:{...x},fx:k?o.fx:fx,s:b.start+k*L,e:b.start+(k+1)*L})})});
P.forEach((p,i)=>{const q=P[i-1];if(q&&q.n===p.n&&!p.x.f&&!p.x.cam)p.join=true});
const nz=(t,s)=>Math.sin(t*1.7+s)*.5+Math.sin(t*2.9+s*2.1)*.3+Math.sin(t*6.1+s*3.7)*.12;
const Grain=({f,o=.16})=><svg width={1080} height={1920} style={{position:'absolute',inset:0,opacity:o,mixBlendMode:'overlay'}}><filter id={'g'+(f%8)}><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2" seed={f%8}/></filter><rect width={1080} height={1920} filter={`url(#g${f%8})`}/></svg>;
const two=n=>String(Math.floor(n)).padStart(2,'0');
export const Real=()=>{const f=useCurrentFrame(),{fps}=useVideoConfig(),T=f/fps;
 let pi=P.findLastIndex(p=>T>=p.s);if(pi<0)pi=0;let p0=pi;while(P[p0].join)p0--;let p1=pi;while(P[p1+1]?.join)p1++;
 const p=P[p0],end=P[p1].e,x=p.x,cam=x.cam||'hand';const t0=T-p.s,t=cam==='cctv'?Math.floor(t0*8)/8:t0,k=cl(t/Math.max(.1,end-p.s));
 const fr=x.f||[50,42,1.06,1.16],z=fr[2]+(fr[3]-fr[2])*k;
 const a=cam==='hand'?1:cam==='foto'?.55:0,sd=p0*1.37,sx=nz(T,sd)*11*a,sy=nz(T+9,sd+2)*13*a,ro=nz(T*.7,sd+4)*.55*a;
 const hit=P[pi].fx==='hit'?T-P[pi].s:9,jolt=hit<.35?(1-hit/.35):0;                  // secousse sur les coups
 const fl=x.flicker?(Math.sin(T*47)*Math.sin(T*13.7)>.55?.45:1)*(1-.06*Math.abs(Math.sin(T*31))):1-.03*Math.abs(Math.sin(T*23+sd));
 const foc=cam==='hand'&&t0<.22?5*(1-t0/.22):0;                                        // mise au point du téléphone
 const gray=cam==='cctv'?'grayscale(.85) contrast(1.15)':'saturate(.82) contrast(1.06)';
 let bi=B.findLastIndex(b=>T>=b.start);if(bi<0)bi=0;const b=B[bi],gi=b.G.findLastIndex(g=>T>=g[0].s-.03),g=b.G[gi];const last=bi===B.length-1;
 return <div style={{position:'absolute',inset:0,background:'#000',overflow:'hidden'}}><Audio src={staticFile(tl.name+'.wav')}/>
  <div style={{position:'absolute',inset:-40,transformOrigin:`${fr[0]}% ${fr[1]}%`,transform:`translate(${sx+jolt*16*Math.sin(T*90)}px,${sy+jolt*20*Math.cos(T*77)}px) rotate(${ro}deg) scale(${z+jolt*.05})`,filter:`${gray} brightness(${fl}) blur(${foc}px)`}}><Img src={staticFile(`img/${p.n}.jpg`)} style={{width:'100%',height:'100%',objectFit:'cover'}}/></div>
  <div style={{position:'absolute',inset:0,background:'radial-gradient(ellipse at 50% 45%,rgba(0,0,0,0) 40%,rgba(0,0,0,.55) 100%)'}}/>
  <div style={{position:'absolute',inset:0,background:'linear-gradient(180deg,rgba(0,0,0,0) 58%,rgba(0,0,0,.45) 76%,rgba(0,0,0,.35) 100%)'}}/>
  {cam==='cctv'&&<><div style={{position:'absolute',inset:0,background:'repeating-linear-gradient(0deg,rgba(0,0,0,.16) 0 2px,rgba(0,0,0,0) 2px 5px)'}}/><div style={{position:'absolute',left:60,top:210,color:'#fff',fontFamily:'Inter',fontWeight:500,fontSize:34,textShadow:'0 0 6px #000'}}>{x.label||'KAMERA'}&nbsp;&nbsp;{(c=>two(c/3600)+':'+two(c/60%60)+':'+two(c%60))((b.c0+(T-b.start)+86400)%86400)}</div></>}
  <Grain f={f} o={cam==='hand'?.17:.26}/>
  {g&&<div style={{position:'absolute',top:1270,left:60,right:60,textAlign:'center',fontFamily:'Montserrat',fontWeight:700,fontSize:72,lineHeight:1.18,color:'#fff',textShadow:'0 0 14px #000,0 3px 8px #000,0 0 4px #000'}}>{g.map((w,i)=><span key={i} style={{color:w.red?RED:b.v==='N'?'#fff':'#ffe9a8',opacity:cl((T-w.s+.06)/.08)}}>{w.w}{i<g.length-1?' ':''}</span>)}</div>}
  {last&&b.x.cta&&<div style={{position:'absolute',top:1480,width:1080,textAlign:'center',opacity:cl((T-b.start-.6)/.3)}}><span style={{fontFamily:'Inter',fontWeight:700,fontSize:36,color:'#fff',background:'rgba(0,0,0,.55)',border:'2px solid rgba(255,255,255,.7)',borderRadius:50,padding:'16px 38px'}}>{b.x.cta}</span></div>}
  {T<.1&&<div style={{position:'absolute',inset:0,background:'#fff',opacity:.35*(1-T/.1)}}/>}
 </div>};
