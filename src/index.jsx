import {registerRoot,Composition} from 'remotion';import React from 'react';import {Video} from './Video.jsx';import {Dilemma,Planche} from './Dilemma.jsx';import tl from './timeline.json';
const V=tl.dilemma?Dilemma:Video;
registerRoot(()=><><Composition id="Nacht" component={V} width={1080} height={1920} fps={30} durationInFrames={Math.round(tl.dur*30)}/><Composition id="Planche" component={Planche} width={2160} height={3072} fps={30} durationInFrames={60}/></>);
