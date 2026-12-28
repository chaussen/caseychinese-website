import wave,numpy as np
from scipy.signal import stft
w=wave.open('orig.wav');sr=44100
x=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2).astype(float)
f,t,Z=stft(x[17.0*sr.__int__() if False else int(17.2*sr):int(19.0*sr)].T,sr,nperseg=4096,noverlap=3584)
L,R=Z[0],Z[1];ratio=np.abs(L-R)/(np.abs(L)+np.abs(R)+1e-9);cen=np.abs(L+R)/2*(ratio<0.3)
cands=np.arange(200,800,2.0)
def sal(col,f0):
    s=0
    for k in range(1,9):
        i=int(round(f0*k/(f[1])));
        if i+1<len(col): s+=col[i-1:i+2].max()
    return s
names=['C','C#','D','D#','E','F','F#','G','G#','A','A#','B']
def nm(q):
    n=int(round(69+12*np.log2(q/440)));return names[n%12]+str(n//12-1)
for j in range(0,len(t),2):
    col=cen[:,j];sc=np.array([sal(col,c) for c in cands]);o=np.argsort(-sc)
    top=[];
    for i in o:
        if all(abs(cands[i]-p)>25 for p in top): top.append(cands[i])
        if len(top)==3:break
    print(f'{17.2+t[j]:.2f}',' '.join(f'{p:.0f}{nm(p)}' for p in top),' rmsCentre',round(np.sqrt((cen[:,j]**2).sum())/100))
