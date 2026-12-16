# uso: python transcribir.py <wav> [<wav> ...]  -> <wav>.words.json (palabras con tiempo, español)
import sys, json, os, subprocess, numpy as np
from faster_whisper import WhisperModel
os.environ.setdefault('HF_HOME', os.path.join(os.path.dirname(os.path.abspath(__file__)),'modelos'))
m=WhisperModel('large-v3-turbo',device='cpu',compute_type='int8',download_root=os.path.join(os.path.dirname(os.path.abspath(__file__)),'modelos'))
for f in sys.argv[1:]:
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(np.float32)/32768
    segs,_=m.transcribe(a,language='es',word_timestamps=True,vad_filter=False,beam_size=5,condition_on_previous_text=False)
    w=[{'text':x.word.strip(),'start':round(x.start,3),'end':round(x.end,3)} for s in segs for x in s.words]
    json.dump(w,open(f+'.words.json','w',encoding='utf8'),ensure_ascii=False)
    print(os.path.basename(f),len(w),flush=True)
