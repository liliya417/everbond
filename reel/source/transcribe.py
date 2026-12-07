import sys,json
from faster_whisper import WhisperModel
m=WhisperModel(sys.argv[3] if len(sys.argv)>3 else "small",device="cpu",compute_type="int8")
src,out=sys.argv[1],sys.argv[2]
import subprocess,numpy as np
audio=np.frombuffer(subprocess.run(["ffmpeg","-v","quiet","-i",src,"-f","s16le","-ac","1","-ar","16000","-"],capture_output=True).stdout,np.int16).astype(np.float32)/32768
segs,_=m.transcribe(audio,language="ru",word_timestamps=True,beam_size=5)
words=[];text=[]
for s in segs:
    text.append(s.text)
    for w in s.words: words.append({"w":w.word.strip(),"s":round(w.start,2),"e":round(w.end,2)})
json.dump(words,open(out,"w"),ensure_ascii=False)
print("".join(text))
