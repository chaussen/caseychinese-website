import wave,numpy as np
from scipy.signal import fftconvolve
w=wave.open('orig.wav');sr=44100
x=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2).astype(float)
m=x.mean(1);S=lambda t:int(round(t*sr))
a=m[S(10.13):S(11.7)]
lo=S(61.18+0.0)-S(2.5)+S(10.13)-S(10.13)
c0=S(10.13+51.59-0.2); seg=m[c0:c0+len(a)+S(0.4)]
cc=fftconvolve(seg,a[::-1],'valid'); cc/= (np.sqrt(np.convolve(seg**2,np.ones(len(a)),'valid'))*np.sqrt((a**2).sum())+1e-9)
i=cc.argmax(); sh=(c0+i-S(10.13))/sr
print('shift',sh,'corr',cc[i])
# sample-level check on bass-removed diff, and residual energy
b=m[c0+i:c0+i+len(a)]; print('residual/orig rms',np.sqrt(((b-a)**2).mean())/np.sqrt((a**2).mean()))
