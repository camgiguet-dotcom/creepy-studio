from faster_whisper import WhisperModel;import soundfile as sf,scipy.signal as ss,json
n=json.load(open('src/timeline.json'))['name'];a,_=sf.read(f'public/{n}.wav');a=ss.resample_poly(a.mean(1),160,441).astype('float32')
for s in WhisperModel('small',compute_type='int8',cpu_threads=2).transcribe(a,language='de')[0]:print(round(s.start,1),s.text)
