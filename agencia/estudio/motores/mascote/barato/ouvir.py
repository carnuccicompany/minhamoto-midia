import sys,subprocess,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel("small",device="cpu",compute_type="int8")
for f in sys.argv[1:]:
    x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",f,"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout,dtype=np.float32)
    s,_=m.transcribe(x,language="pt",word_timestamps=True,beam_size=5,condition_on_previous_text=False)
    print(f,round(len(x)/16000,2)," ".join(f"{w.word.strip()}[{w.start:.2f}-{w.end:.2f}]" for a in s for w in a.words))
