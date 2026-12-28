import wave,numpy as np,sys
from scipy.signal import stft
def rd(p):
    w=wave.open(p);return np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2).astype(float)
sr=44100
for nm in ('final.wav','s17.wav'):
    x=rd(nm)[int(18.2*sr):int(18.95*sr)]
    f,t,Z=stft(x.T,sr,nperseg=4096,noverlap=3584);M=np.abs(Z[0]+Z[1])/2
    print(nm)
    for j in range(0,len(t),1):
        col=M[:,j];row=[]
        for k in (1,2,3,4,6):
            lo,hi=554.4*k*0.94,554.4*k*1.06;sel=(f>lo)&(f<hi);i=np.argmax(col[sel]);row.append(f'{f[sel][i]/k:.0f}:{20*np.log10(col[sel][i]+1):.0f}')
        print(f'{18.2+t[j]:.2f}',' '.join(row))
