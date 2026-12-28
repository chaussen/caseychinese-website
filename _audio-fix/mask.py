import numpy as np,wave
from scipy.signal import stft,istft
sr=44100; F0=292.0
w=wave.open('orig.wav');o=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2).astype(float)
a,b=int(100.95*sr),int(101.70*sr); seg=o[a:b].T
f,t,Z=stft(seg,sr,nperseg=4096,noverlap=3072)
mask=np.zeros_like(f)
for k in range(1,16):
    c=F0*k; hw=14+3*k
    mask+=np.clip(1-np.abs(f-c)/hw,0,1)   # triangular lobe on every D harmonic
mask=np.clip(mask,0,1)**0.7
_,y=istft(Z*mask[None,:,None],sr,nperseg=4096,noverlap=3072)
y=y.T[:b-a]; 
out=o.copy(); out[a:a+len(y)]=y
f2=int(0.03*sr)   # fade in/out of the masked region
wt=np.ones(b-a); wt[:f2]=np.linspace(0,1,f2); wt[-f2:]=np.linspace(1,0,f2)
out[a:b]=o[a:b]*(1-wt[:,None])+out[a:b]*wt[:,None]
w=wave.open('donor_masked.wav','w');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes(np.clip(out,-32768,32767).astype(np.int16).tobytes());w.close()
# report: energy near A (440, 1320) vs D (292, 876) before/after, in vowel
def pk(x):
    x=x[int(101.30*sr):int(101.55*sr)].mean(1);F=np.abs(np.fft.rfft(x*np.hanning(len(x)),1<<17));fr=np.fft.rfftfreq(1<<17,1/sr)
    g=lambda c:F[(abs(fr-c)<12)].max()
    return {n:round(20*np.log10(g(c)+1),1) for n,c in [('D 292',292),('A 440',440),('D2 584',584),('A2 880',880),('D4 1168',1168),('A3 1320',1320)]}
print('before',pk(o));print('after ',pk(out))
