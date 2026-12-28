import wave,numpy as np,sys
sr=44100;S=lambda t:int(round(t*sr))
def rd(p):
    w=wave.open(p);return np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2).astype(float)
base=rd('final.wav');fx=np.load(sys.argv[1]+'.patch.npy');a,b=S(17.74),S(18.31);n=b-a;E=S(0.08)
ew=np.ones(n);ew[:E]=np.linspace(0,1,E);ew[-E:]=np.linspace(1,0,E)
out=base.copy()
for d in (0,S(51.6)): out[a+d:b+d]=base[a+d:b+d]*(1-ew[:,None])+fx*ew[:,None]
w=wave.open(sys.argv[2],'w');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes(np.clip(out,-32768,32767).astype(np.int16).tobytes());w.close()
