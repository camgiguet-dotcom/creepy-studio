import {registerRoot,Composition} from 'remotion';import {Video} from './Video.jsx';import tl from './timeline.json';
registerRoot(()=><Composition id="Nacht" component={Video} width={1080} height={1920} fps={30} durationInFrames={Math.round(tl.dur*30)}/>);
