import wave,numpy as np
from scipy.signal import fftconvolve,stft
w=wave.open('orig.wav');sr=w.getframerate()
x=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2).astype(float)
L,R=x[:,0],x[:,1]
def feat(ch):
    f,t,Z=stft(ch,sr,nperseg=4096,noverlap=3072); M=np.log1p(np.abs(Z[(f>100)&(f<4000)]));return t,M
t,M=feat((L+R)/2)
hop=t[1]-t[0]
a,b=int(9.6/hop),int(11.8/hop)   # template: 校园阳光 start through 园
T=M[:,a:b]; T=T-T.mean(); n=T.shape[1]
sc=[]
for i in range(M.shape[1]-n):
    S=M[:,i:i+n]; S=S-S.mean(); sc.append((S*T).sum()/np.sqrt((S**2).sum()*(T**2).sum()))
sc=np.array(sc)
idx=[i for i in np.argsort(-sc) if abs(i-a)>n//2][:40]
seen=[]
for i in idx:
    tt=t[i]
    if all(abs(tt-s)>3 for s in seen): seen.append(tt); print(round(tt,2),'shift',round(tt-t[a],2),'corr',round(sc[i],3))
print('self',sc[a])
