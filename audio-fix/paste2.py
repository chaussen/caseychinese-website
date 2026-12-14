import wave,numpy as np
sr=44100
def rd(p):
    w=wave.open(p);return np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2).astype(float)
o=rd('orig.wav');f=rd('b.wav');S=lambda t:int(round(t*sr))
SH=51.600; T0,T1=S(10.13),S(11.645); n=T1-T0; d=S(SH)
E=S(0.08); ew=np.ones(n); ew[:E]=np.linspace(0,1,E); ew[-E:]=np.linspace(1,0,E)
out=f.copy(); out[T0+d:T1+d]=o[T0+d:T1+d]*(1-ew[:,None])+f[T0:T1]*ew[:,None]
assert np.array_equal(out[:T0],f[:T0])
w=wave.open('final.wav','w');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes(np.clip(out,-32768,32767).astype(np.int16).tobytes());w.close()
# check: patch region vs first patch
a=out[T0+d:T1+d];b=f[T0:T1];print('rms diff/rms',np.sqrt(((a-b)**2).mean())/np.sqrt((b**2).mean()))
