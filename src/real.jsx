import React from 'react';
import {cl,ez,rnd} from './kit.jsx';
// FORMAT 2 (2026-12-07) : scènes réalistes, style 2D cinéma (nuit, lumière de téléphone, silhouettes sans visage).
// Chaque plan : ({t,T,x,clock,hist}) => <g> dans 1080x1920. Sujets au-dessus de y=1250 (sous-titres en bas).
const F='Inter';
// date du jour de fabrication (= jour de publication), avant : « 9. Dezember » figé sur toutes les vidéos
export const today=()=>new Intl.DateTimeFormat('de-DE',{weekday:'long',day:'numeric',month:'long',timeZone:'Europe/Berlin'}).format(new Date());
let uid=0;const U=p=>p+(++uid%100000);
const Grad=({id,stops,x2=0,y2=1,r})=>r?<radialGradient id={id} cx=".5" cy=".5" r=".5">{stops.map(([o,c,a=1],i)=><stop key={i} offset={o} stopColor={c} stopOpacity={a}/>)}</radialGradient>:<linearGradient id={id} x1="0" y1="0" x2={x2} y2={y2}>{stops.map(([o,c,a=1],i)=><stop key={i} offset={o} stopColor={c} stopOpacity={a}/>)}</linearGradient>;
export const Light=({x,y,rx,ry=rx,c,o=1})=>{const id=U('l');return <g opacity={o}><defs><Grad id={id} r stops={[[0,c,.9],[.35,c,.35],[1,c,0]]}/></defs><ellipse cx={x} cy={y} rx={rx} ry={ry} fill={`url(#${id})`}/></g>};
const Blur=({s=8,children})=>{const id=U('b');return <g><defs><filter id={id} x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation={s}/></filter></defs><g filter={`url(#${id})`}>{children}</g></g>};
const Shake=({t,a=0,children})=>a?<g transform={`translate(${a*Math.sin(t*90)} ${a*Math.cos(t*77)})`}>{children}</g>:children;
const vibA=(x,t)=>x.fx==='vib'||x.vib?14*Math.max(0,1-t/.6):0;

/* ---------- Téléphone : messagerie réaliste ---------- */
const wrap=s=>(s||'').split('|');
const Bubble=({y,lines,me,o=1,s=1})=>{const w=Math.min(700,Math.max(...lines.map(l=>l.length))*25+72),h=lines.length*56+44,x=me?842-w:118;
 return <g opacity={o} transform={`translate(${me?842:118} ${y}) scale(${s}) translate(${-(me?842:118)} ${-y})`}><rect x={x} y={y} width={w} height={h} rx={30} fill={me?'#1f6f5c':'#262833'}/><path d={me?`M${x+w-8} ${y+h-30} q14 22 30 30 q-30 0 -44 -14z`:`M${x+8} ${y+h-30} q-14 22 -30 30 q30 0 44 -14z`} fill={me?'#1f6f5c':'#262833'}/>{lines.map((l,i)=><text key={i} x={x+34} y={y+64+i*56} fontFamily={F} fontWeight={500} fontSize={46} fill="#f2f3f7">{l}</text>)}<text x={x+w-24} y={y+h-12} fontFamily={F} fontSize={20} fill="#9aa3b5" textAnchor="end">{me?'✓✓':''}</text></g>};
export const Phone=({t,T,x,clock,hist=[],children})=>{const ring=x.n===0;const items=[...hist.slice(-3)];const cur=x.msg?{msg:x.msg,me:x.me}:null;
 const tilt=-4+1.5*Math.sin(T*.7);const sh=vibA(x,t);
 let y=1180;const laid=[];const all=cur?[...items,cur]:items;for(let i=all.length-1;i>=0;i--){const L=wrap(all[i].msg);y-=L.length*56+44+26;laid.unshift([all[i],L,y])}
 return <g><rect width={1080} height={1920} fill="#07080d"/><Light x={540} y={760} rx={760} c="#5d7fd8" o={.35}/>
  <Shake t={T} a={sh}><g transform={`rotate(${tilt} 540 900)`}>
  <rect x={150} y={170} width={780} height={1500} rx={96} fill="#0c0c10" stroke="#2b2d36" strokeWidth={10}/>
  <rect x={176} y={196} width={728} height={1448} rx={74} fill="#0f1116"/>
  {/* barre d'état */}
  <text x={238} y={262} fontFamily={F} fontWeight={700} fontSize={32} fill="#fff">{(clock||'02:47').slice(0,5)}</text>
  <g fill="#fff"><rect x={760} y={240} width={8} height={18} rx={2}/><rect x={772} y={234} width={8} height={24} rx={2}/><rect x={784} y={228} width={8} height={30} rx={2}/><rect x={808} y={236} width={50} height={24} rx={7} fill="none" stroke="#fff" strokeWidth={3}/><rect x={812} y={240} width={24} height={16} rx={3}/></g>
  <rect x={480} y={214} width={120} height={36} rx={18} fill="#000"/>
  {/* en-tête */}
  <rect x={176} y={290} width={728} height={130} fill="#161821"/>
  <path d="M222 355 l20 -20 M222 355 l20 20" stroke="#5aa9ff" strokeWidth={6} strokeLinecap="round"/>
  <circle cx={310} cy={355} r={40} fill={x.avatar||'#6b5a8e'}/><text x={310} y={369} fontFamily={F} fontWeight={700} fontSize={36} fill="#fff" textAnchor="middle">{(x.who||'?').replace(/[^A-Za-zÄÖÜäöü0-9]/g,'').slice(0,1)}</text>
  <text x={372} y={346} fontFamily={F} fontWeight={700} fontSize={36} fill="#fff">{x.who||'Unbekannt'}</text>
  <text x={372} y={388} fontFamily={F} fontSize={26} fill={ring?'#5ee08a':'#9aa3b5'}>{ring?'schreibt …':x.status||'online'}</text>
  {/* fond */}
  <rect x={176} y={420} width={728} height={1100} fill="#0d0f14"/>
  {Array.from({length:40},(_,i)=><circle key={i} cx={200+rnd(i)*680} cy={440+rnd(i+9)*1060} r={3} fill="#1a1d26"/>)}
  {x.info&&<g><text x={540} y={500} fontFamily={F} fontWeight={700} fontSize={34} fill="#9aa3b5" textAnchor="middle">{x.head||'VERKNÜPFTE GERÄTE'}</text>{x.info.map((row,i)=>{const hot=/aktiv/i.test(row);const a=cl((t-.15*i)/.2);return <g key={i} opacity={a}><rect x={210} y={560+i*150} width={660} height={120} rx={24} fill={hot?'#3a1418':'#1b1e28'} stroke={hot?'#e8283c':'none'} strokeWidth={4}/><text x={250} y={634+i*150} fontFamily={F} fontSize={36} fill={hot?'#ff6b78':'#e8eaf2'}>{row}</text></g>})}{x.since&&<text x={540} y={620+x.info.length*150} fontFamily={F} fontWeight={700} fontSize={44} fill="#ff6b78" textAnchor="middle" opacity={cl(t/.2)}>{x.since}</text>}</g>}
  {!x.info&&laid.map(([m,L,yy],i)=><Bubble key={i} y={yy} lines={L} me={m.me} o={i===laid.length-1&&cur?cl(t/.12):.85} s={i===laid.length-1&&cur?.85+.15*ez(t/.18):1}/>)}
  {ring&&<g transform="translate(118 1150)"><rect width={150} height={80} rx={40} fill="#262833"/>{[0,1,2].map(i=><circle key={i} cx={42+i*34} cy={40} r={10} fill="#c9cdd8" opacity={.35+.65*Math.max(0,Math.sin(T*9-i*.9))}/>)}</g>}
  <rect x={200} y={1530} width={600} height={74} rx={37} fill="#1d2029"/><text x={240} y={1578} fontFamily={F} fontSize={30} fill="#6c7385">Nachricht</text><circle cx={850} cy={1567} r={37} fill="#1f6f5c"/>
  <rect x={176} y={196} width={728} height={1448} rx={74} fill="url(#glass)" opacity={.5}/>
  </g></Shake>
  {/* main */}
  <g transform={`rotate(${tilt} 540 900)`}><path d="M110 1720 Q120 1400 190 1250 Q215 1205 240 1260 L250 1460 Q300 1420 360 1450 L380 1920 H90Z" fill="#c99a7c"/><path d="M110 1720 Q120 1400 190 1250 Q215 1205 240 1260 L250 1460" fill="none" stroke="#7e5a46" strokeWidth={6}/><path d="M880 1360 Q960 1330 990 1420 L1000 1920 H850 Z" fill="#b98b6e"/></g>
  <defs><linearGradient id="glass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#fff" stopOpacity=".08"/><stop offset=".4" stopColor="#fff" stopOpacity="0"/></linearGradient></defs>
 </g>};
const phone=p=><Phone {...p}/>;

/* ---------- Écran verrouillé avec notification ---------- */
const lockscreen=({t,T,x,clock})=>{const sh=vibA(x,t);const a=ez(t/.25);return <g><rect width={1080} height={1920} fill="#06070b"/><Light x={540} y={900} rx={800} c="#4b6bd0" o={.3}/>
 <Shake t={T} a={sh}><g transform={`rotate(${-3+Math.sin(T*.6)} 540 900)`}><rect x={150} y={170} width={780} height={1500} rx={96} fill="#0c0c10" stroke="#2b2d36" strokeWidth={10}/>
 <defs><linearGradient id="wp" x1="0" y1="0" x2=".6" y2="1"><stop offset="0" stopColor="#1b2350"/><stop offset=".6" stopColor="#3a1f4d"/><stop offset="1" stopColor="#0d0f1c"/></linearGradient></defs>
 <rect x={176} y={196} width={728} height={1448} rx={74} fill="url(#wp)"/>
 <text x={540} y={420} fontFamily={F} fontSize={34} fill="#dfe3ff" textAnchor="middle">{x.day||today()}</text>
 <text x={540} y={600} fontFamily={F} fontWeight={700} fontSize={190} fill="#f4f5ff" textAnchor="middle">{(clock||'02:47').slice(0,5)}</text>
 <g opacity={a} transform={`translate(0 ${30*(1-a)})`}><rect x={208} y={700} width={664} height={170+wrap(x.msg).length*44} rx={40} fill="#ffffff" opacity={.16}/><rect x={240} y={732} width={56} height={56} rx={14} fill={x.avatar||'#3aa35b'}/><text x={318} y={772} fontFamily={F} fontWeight={700} fontSize={32} fill="#fff">{x.who||'Nachricht'}</text><text x={840} y={772} fontFamily={F} fontSize={26} fill="#dfe3ff" textAnchor="end">jetzt</text>{wrap(x.msg).map((l,i)=><text key={i} x={244} y={840+i*44} fontFamily={F} fontSize={36} fill="#fff">{l}</text>)}</g>
 </g></Shake>
 <g transform={`rotate(${-3+Math.sin(T*.6)} 540 900)`}><path d="M110 1720 Q120 1400 190 1250 Q215 1205 240 1260 L250 1460 Q300 1420 360 1450 L380 1920 H90Z" fill="#c99a7c"/><path d="M880 1360 Q960 1330 990 1420 L1000 1920 H850 Z" fill="#b98b6e"/></g></g>};

/* ---------- Appel en cours ---------- */
const call=({t,T,x,clock})=>{const s=Math.floor(T*1)%60;return <g><rect width={1080} height={1920} fill="#05060a"/><Light x={540} y={800} rx={700} c="#3f5fc0" o={.35}/>
 <g transform={`rotate(${2*Math.sin(T*.5)} 540 900)`}><rect x={150} y={170} width={780} height={1500} rx={96} fill="#0c0c10" stroke="#2b2d36" strokeWidth={10}/><rect x={176} y={196} width={728} height={1448} rx={74} fill="#141722"/>
 <circle cx={540} cy={520} r={110} fill="#2c3550"/><text x={540} y={560} fontFamily={F} fontWeight={700} fontSize={100} fill="#fff" textAnchor="middle">{x.icon||'☎'}</text>
 <text x={540} y={730} fontFamily={F} fontWeight={700} fontSize={64} fill="#fff" textAnchor="middle">{x.who||'110'}</text>
 <text x={540} y={800} fontFamily={F} fontSize={36} fill="#9fb0d8" textAnchor="middle">{x.status||`00:${String(8+Math.floor(t)).padStart(2,'0')}`}</text>
 {[0,1,2].map(r=>[0,1,2].map(c=><g key={r+'_'+c}><circle cx={360+c*180} cy={1000+r*170} r={66} fill="#232838"/><text x={360+c*180} y={1016+r*170} fontFamily={F} fontSize={44} fill="#dfe3ff" textAnchor="middle">{['🔇','⌨','🔊','＋','📹','👤'][r*3+c]||''}</text></g>))}
 <circle cx={540} cy={1470} r={80} fill="#e5363f"/><path d="M500 1478 q40 -30 80 0" stroke="#fff" strokeWidth={14} fill="none" strokeLinecap="round"/></g>
 {x.whisper&&<g opacity={.5+.5*Math.sin(T*6)}><text x={540} y={1250} fontFamily={F} fontSize={30} fill="#9fb0d8" textAnchor="middle">🎙 leise …</text></g>}</g>};

/* ---------- Lit vu de dessus : toi + la personne qui dort ---------- */
const Hair=({c,len=1})=><g><ellipse rx={74} ry={86} fill={c}/>{Array.from({length:9},(_,i)=><path key={i} d={`M${-60+i*15} -70 Q${-50+i*14} 0 ${-56+i*15} ${70*len}`} stroke="#000" strokeOpacity=".18" strokeWidth={4} fill="none"/>)}<ellipse rx={74} ry={86} fill="url(#hairHi)"/></g>;
const bedTop=({t,T,x})=>{const br=Math.sin(T*1.6);const glow=x.dark?0:1;const sh=vibA(x,t);
 return <g><defs><linearGradient id="floor" x1="0" y1="0" x2="1" y2="0">{Array.from({length:12},(_,i)=><stop key={i} offset={i/11} stopColor={i%2?'#16131c':'#1b1722'}/>)}</linearGradient>
  <linearGradient id="duvet" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#3b4566"/><stop offset=".5" stopColor="#2a3150"/><stop offset="1" stopColor="#1a1f36"/></linearGradient>
  <radialGradient id="hairHi" cx=".35" cy=".3" r=".7"><stop offset="0" stopColor="#fff" stopOpacity=".18"/><stop offset="1" stopColor="#fff" stopOpacity="0"/></radialGradient></defs>
 <rect width={1080} height={1920} fill="url(#floor)"/><g transform="translate(40 200) scale(.93)">
 {/* tables de nuit */}
 <rect x={20} y={300} width={150} height={190} rx={10} fill="#2a2030"/><rect x={910} y={300} width={150} height={190} rx={10} fill="#2a2030"/>
 <g transform="translate(60 360) rotate(8)"><rect width={64} height={124} rx={12} fill="#060608" stroke="#333" strokeWidth={3}/></g>
 {/* lit */}
 <rect x={170} y={230} width={740} height={1180} rx={26} fill="#2b2233"/><rect x={170} y={230} width={740} height={70} rx={20} fill="#3a2d44"/>
 <rect x={200} y={310} width={330} height={190} rx={60} fill="#d9d6e6"/><rect x={550} y={310} width={330} height={190} rx={60} fill="#d4d1e2"/>
 <rect x={200} y={310} width={330} height={190} rx={60} fill="#5b6aa0" opacity={.45}/><rect x={550} y={310} width={330} height={190} rx={60} fill="#5b6aa0" opacity={.45}/>
 {/* lui (gauche) : dort sur le côté, dos tourné */}
 {!x.solo&&<g><g transform={`translate(360 ${420+2*br})`}><path d="M-150 120 Q-160 40 -60 20 L80 20 Q170 40 160 140 Z" fill="#4a3f57"/><g transform="translate(-10 -40) rotate(-12)"><ellipse rx={66} ry={78} fill="#c28f72"/><g transform="translate(6 -8)"><Hair c="#2a1d17"/></g><path d="M-60 30 q-14 22 4 34" stroke="#a87660" strokeWidth={10} fill="none"/></g></g></g>}
 {/* toi (droite) : tête + bras qui tient le téléphone */}
 <g transform="translate(720 420)"><path d="M-150 130 Q-150 40 -60 26 L70 26 Q160 40 160 140 Z" fill="#5a4a6e"/><g transform="translate(0 -40) rotate(6)"><ellipse rx={64} ry={76} fill="#d3a487"/><g transform="translate(-4 -14)"><Hair c="#6b3f26" len={1.4}/></g></g></g>
 {/* couette */}
 <path d={`M170 ${560+3*br} Q360 ${520+4*br} 540 560 Q720 600 910 548 L910 1410 L170 1410Z`} fill="url(#duvet)"/>
 {Array.from({length:5},(_,i)=><path key={i} d={`M${230+i*150} ${640+40*rnd(i)} Q${300+i*140} 900 ${250+i*150} 1180 T${270+i*150} 1390`} stroke="#0e1124" strokeOpacity=".28" strokeWidth={26} fill="none" strokeLinecap="round"/>)}{Array.from({length:4},(_,i)=><path key={'h'+i} d={`M${300+i*150} ${700+40*rnd(i+3)} Q${360+i*140} 950 ${310+i*150} 1250`} stroke="#6a78a8" strokeOpacity=".12" strokeWidth={14} fill="none" strokeLinecap="round"/>)}
 <path d="M170 560 Q360 520 540 560 Q720 600 910 548" stroke="#4e5b86" strokeWidth={10} fill="none"/>
 {/* bras + téléphone allumé */}
 <Shake t={T} a={sh}><g transform="translate(640 560) rotate(-8)"><path d="M70 0 Q110 70 90 170" stroke="#5a4a6e" strokeWidth={70} strokeLinecap="round" fill="none"/><path d="M90 150 Q86 200 70 240" stroke="#c99677" strokeWidth={52} strokeLinecap="round" fill="none"/><g transform="translate(-10 230) rotate(-10)"><rect width={120} height={220} rx={22} fill="#0b0b10" stroke="#30323c" strokeWidth={4}/><rect x={8} y={8} width={104} height={204} rx={16} fill={glow?'#cfe0ff':'#111'}/>{glow&&[0,1,2].map(i=><rect key={i} x={20} y={40+i*40} width={60+20*(i%2)} height={22} rx={10} fill={i===1?'#1f6f5c':'#9aa8c8'} opacity={.8}/>)}</g><path d="M40 250 q-30 20 -20 60 M120 260 q30 30 14 70" stroke="#c99677" strokeWidth={26} strokeLinecap="round" fill="none"/></g></Shake>
 {glow&&<Light x={720} y={760} rx={360} c="#9fbaff" o={.55+.1*Math.sin(T*20)}/>}
 {/* lumière de lune par les stores */}
 <g opacity={.16}>{Array.from({length:6},(_,i)=><path key={i} d={`M${-200+i*130} 1920 L${400+i*130} 0 L${450+i*130} 0 L${-150+i*130} 1920Z`} fill="#9fb4ff"/>)}</g>
 {x.empty&&<g><rect x={210} y={340} width={300} height={260} fill="url(#duvet)"/></g>}
 </g></g>};

/* ---------- Visage éclairé par le téléphone (profil) ---------- */
const profile=({t,T,x})=>{const sc=x.scared?1:0;return <g><rect width={1080} height={1920} fill="#05060a"/><Light x={760} y={900} rx={560} c="#86a6ff" o={.55+.08*Math.sin(T*15)}/>
 <g transform={`translate(${470+6*Math.sin(T*.8)} 980) scale(1.25)`}>
  {/* cheveux arrière */}<path d="M-260 -340 Q-120 -470 90 -420 Q250 -360 250 -150 Q250 40 150 120 L-330 180 Q-380 -150 -260 -340Z" fill="#1a1210"/>
  {/* profil (regarde vers la droite) */}
  <path d="M-200 -300 Q20 -400 170 -260 Q205 -200 200 -120 L232 -60 Q250 -40 226 -26 L205 -12 Q215 20 200 40 Q215 60 196 78 Q180 92 186 120 Q190 170 120 186 L40 190 Q20 260 30 330 L-240 360 Q-230 200 -260 60 Q-300 -150 -200 -300Z" fill="#0c0c12"/>
  <path d="M170 -260 Q205 -200 200 -120 L232 -60 Q250 -40 226 -26 L205 -12 Q215 20 200 40 Q215 60 196 78 Q180 92 186 120 Q190 170 120 186" fill="none" stroke="#a9c4ff" strokeWidth={9} strokeLinejoin="round"/>
  <path d="M150 -110 q22 -8 34 6" stroke="#a9c4ff" strokeWidth={6} fill="none" opacity={.9}/>
  <ellipse cx={156} cy={-92} rx={sc?13:10} ry={sc?13:7} fill="#e8eeff"/><circle cx={160} cy={-92} r={5} fill="#05060a"/>
  {/* mèches devant */}<path d="M-120 -380 Q120 -440 190 -250 Q120 -330 -40 -320Z" fill="#1a1210"/>
  <path d="M190 -250 Q160 -330 60 -360" stroke="#7d8fc0" strokeWidth={4} fill="none" opacity={.6}/>
 </g>
 {/* téléphone au premier plan, flou */}
 <Blur s={10}><rect x={860} y={980} width={260} height={480} rx={40} fill="#cfe0ff" opacity={.9}/></Blur>
 </g>};

/* ---------- Escalier vu d'en haut, ombre qui monte ---------- */
const Person=({s=1,o=1,c='#030306'})=><g transform={`scale(${s})`} opacity={o}><path d="M-170 560 Q-178 220 -100 168 Q-128 84 -86 0 Q0 -112 86 0 Q128 84 100 168 Q178 220 170 560Z" fill={c}/></g>;
const stairsDown=({t,T,x})=>{const k=ez(t/2.5);return <g><rect width={1080} height={1920} fill="#0a090f"/>
 {Array.from({length:12},(_,i)=>{const y=380+i*i*7.5+i*40,w=520+i*44,h=40+i*6;return <g key={i}><rect x={540-w/2} y={y} width={w} height={h} fill={i%2?'#1a1622':'#1f1a29'}/><rect x={540-w/2} y={y} width={w} height={8} fill="#2d2638"/></g>})}
 <path d="M0 0 H270 L120 1920 H0Z" fill="#0f0d15"/><path d="M1080 0 H810 L960 1920 H1080Z" fill="#121019"/>
 {/* lumière d'en bas */}<Light x={540} y={1300} rx={520} ry={420} c="#ffb46a" o={.45}/>
 {/* ombre portée sur le mur qui monte */}
 {!x.empty&&<g transform={`translate(${880-40*k} ${980-180*k}) skewX(-18) scale(${1+.4*k})`} opacity={.85}><Person s={.9} c="#050408"/></g>}
 {/* rampe */}<path d="M300 300 L150 1500" stroke="#2c2434" strokeWidth={22}/><path d="M780 300 L930 1500" stroke="#2c2434" strokeWidth={22}/>
 </g>};

/* ---------- Bas de porte : lumière + ombre de pieds ---------- */
const doorGap=({t,T,x})=>{const k=ez(t/.7);return <g><rect width={1080} height={1920} fill="#0b0a10"/>
 <defs><linearGradient id="door" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stopColor="#231e2c"/><stop offset=".5" stopColor="#2c2637"/><stop offset="1" stopColor="#1e1a26"/></linearGradient></defs>
 <rect x={200} y={0} width={680} height={1080} fill="url(#door)"/>
 {[0,1].map(i=><rect key={i} x={260} y={80+i*480} width={560} height={400} rx={6} fill="none" stroke="#17131e" strokeWidth={12}/>)}
 <circle cx={810} cy={620} r={26} fill="#a08a60"/><rect x={800} y={612} width={60} height={16} rx={8} fill="#a08a60"/>
 <rect x={200} y={1080} width={680} height={16} fill="#ffcf8a"/><Light x={540} y={1120} rx={520} ry={120} c="#ffbf70" o={.75}/>
 <rect x={200} y={1096} width={680} height={400} fill="#120f17"/>
 {/* parquet */}{Array.from({length:8},(_,i)=><path key={i} d={`M${i*150-40} 1100 L${i*190-260} 1920`} stroke="#0a090d" strokeWidth={6}/>)}
 {/* ombres des pieds */}<g opacity={k}><rect x={360} y={1078} width={120} height={20} fill="#000"/><rect x={560} y={1078} width={120} height={20} fill="#000"/><path d="M360 1098 L300 1300 L470 1300 L480 1098Z" fill="#000" opacity={.35}/><path d="M560 1098 L590 1300 L740 1300 L680 1098Z" fill="#000" opacity={.35}/></g>
 {x.handle&&<g transform={`rotate(${-12*Math.max(0,Math.sin(t*3))} 810 620)`}><rect x={800} y={612} width={60} height={16} rx={8} fill="#c9b07a"/></g>}
 </g>};

/* ---------- Salon : laptop allumé, silhouette ---------- */
const living=({t,T,x})=>{const fl=.55+.1*Math.sin(T*17)*Math.sin(T*3);return <g><rect width={1080} height={1920} fill="#08070c"/>
 <rect x={0} y={1180} width={1080} height={740} fill="#0d0b12"/>
 {/* fenêtre avec stores */}<rect x={640} y={240} width={340} height={520} fill="#1b2347"/>{Array.from({length:14},(_,i)=><rect key={i} x={640} y={250+i*37} width={340} height={22} fill="#0b0c16"/>)}
 {/* canapé */}<path d="M40 980 Q40 860 140 860 L520 860 Q600 860 600 960 L600 1180 L40 1180Z" fill="#1a1722"/>
 {/* table + laptop */}<rect x={330} y={1020} width={620} height={30} fill="#241b18"/><rect x={360} y={1050} width={22} height={200} fill="#1a1412"/><rect x={900} y={1050} width={22} height={200} fill="#1a1412"/>
 <path d="M600 1020 L630 760 H920 L900 1020Z" fill="#0b0b10"/><path d="M618 1004 L644 778 H904 L886 1004Z" fill="#bcd2ff" opacity={fl+.3}/>
 {Array.from({length:6},(_,i)=><rect key={i} x={668} y={810+i*30} width={60+130*rnd(i+Math.floor(T*5))} height={11} fill="#3a5bd8" opacity={.8}/>)}
 <Light x={760} y={900} rx={560} c="#8fb0ff" o={fl}/>
 {x.who&&<g transform={`translate(${560+4*Math.sin(T*1.2)} 700)`}><Person s={1.05}/><path d="M60 40 Q120 60 150 20" stroke="#8fb0ff" strokeWidth={5} fill="none" opacity={.7}/></g>}
 {x.lamp&&<Light x={540} y={1200} rx={900} ry={400} c="#ffc27a" o={.35*ez(t/.2)}/>}
 </g>};

/* ---------- Judas (fish-eye) : quelqu'un devant la porte ---------- */
const peephole=({t,T,x})=><g><rect width={1080} height={1920} fill="#000"/><defs><clipPath id="ph"><circle cx={540} cy={760} r={470}/></clipPath><radialGradient id="phv"><stop offset=".6" stopColor="#000" stopOpacity="0"/><stop offset="1" stopColor="#000" stopOpacity=".95"/></radialGradient></defs>
 <g clipPath="url(#ph)"><rect x={60} y={280} width={960} height={960} fill="#2a2418"/><Light x={540} y={420} rx={420} c="#ffd08a" o={.7}/>
 <path d="M60 1080 Q540 980 1020 1080 V1240 H60Z" fill="#1a160f"/>{x.who!==0&&<g transform={`translate(${540+10*Math.sin(T)} 760) scale(${1.25+.04*t})`}><Person/></g>}
 <circle cx={540} cy={760} r={470} fill="url(#phv)"/></g><circle cx={540} cy={760} r={474} fill="none" stroke="#111" strokeWidth={14}/></g>;

/* ---------- Rue / fenêtre : silhouette sous un lampadaire ---------- */
const street=({t,T,x})=><g><rect width={1080} height={1920} fill="#05060b"/><rect x={120} y={200} width={840} height={1000} fill="#0d1224"/>
 <Light x={760} y={560} rx={260} ry={520} c="#ffcf8a" o={.6}/><rect x={752} y={360} width={14} height={760} fill="#1a1a22"/><path d="M730 360 h70 l-10 30 h-50z" fill="#ffcf8a"/>
 <rect x={120} y={1060} width={840} height={140} fill="#151826"/>{x.who!==0&&<g transform="translate(700 960) scale(.35)"><Person c="#000"/></g>}
 {x.car&&<g><rect x={180} y={1010} width={360} height={110} rx={30} fill="#111421"/><Light x={190} y={1070} rx={90} c="#fff5d0" o={.9}/></g>}
 <rect x={120} y={200} width={840} height={1000} fill="none" stroke="#0a0a10" strokeWidth={40}/><path d="M540 200 V1200 M120 700 H960" stroke="#0a0a10" strokeWidth={26}/>
 <Blur s={14}><path d="M0 1300 Q300 1240 640 1320 L1080 1300 V1920 H0Z" fill="#0c0a12"/></Blur></g>;

/* ---------- Flash noir / coupure ---------- */
const black=({t})=><rect width={1080} height={1920} fill="#000"/>;

export const REAL={phone,lockscreen,call,bedTop,profile,stairsDown,doorGap,living,peephole,street,black};
