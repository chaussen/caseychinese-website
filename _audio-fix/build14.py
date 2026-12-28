import wave,subprocess,sys,numpy as np
sr=44100; LO=0.25;HI=0.6;BASS_HZ=200;SIDE_GAIN=1.0;VOICE_RMS_FRAC=0.8;FLOOR=0.3;HF0=3000;HF1=6000;XFADE=0.08;exec(open(sys.argv[1]).read()); NAME=sys.argv[2]
def rd(p):
    w=wave.open(p);return np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,w.getnchannels()).astype(float)
def wr(p,a):
    w=wave.open(p,'w');w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes(np.clip(a,-32768,32767).astype(np.int16).tobytes());w.close()
def rb(a,ratio,st,tag):
    wr(f'{tag}_i.wav',a);subprocess.run(['rubberband','-3','-F','-t',f'{ratio:.5f}','-p',f'{st}',f'{tag}_i.wav',f'{tag}_o.wav'],check=True,capture_output=True);return rd(f'{tag}_o.wav')
S=lambda t:int(round(t*sr)); o=rd('orig.wav'); m=rd('donor_masked.wav')
END=NOTES[-1][0]; T0,T1=S(START),S(END)
def xf(a,b,n): # crossfade-append b onto a
    w=np.linspace(0,1,n)[:,None]; return np.vstack([a[:-n],a[-n:]*(1-w)+b[:n]*w,b[n:]])
# glide (compressed), shifted like note 1
glide=rb(m[S(101.02):S(101.27)],(T_VOWEL-START)/0.25,NOTES[0][1],'g')
# ONE continuous sustained vowel: stretch, then ping-pong loop until long enough
need=END-T_VOWEL; v=rb(m[S(101.27):S(101.55)],2.5,0.0,'v'); X=S(0.04)
sus=v
while len(sus)<S(need)+X: v=v[::-1]; sus=xf(sus,v,X)
sus=sus[:S(need)]
# cut sustain into notes, pitch each by its own constant shift
pieces=[];t=T_VOWEL
for end,st in NOTES:
    a,b=S(t-T_VOWEL),S(end-T_VOWEL); pieces.append(rb(sus[a:b],1.0,st,'n%d'%len(pieces))); t=end
body=pieces[0]
for p in pieces[1:]: body=xf(body,p,S(0.03))
fx=np.vstack([glide[:S(T_VOWEL-START)],body]); n=T1-T0
fx=fx[:n] if len(fx)>=n else np.vstack([fx,np.zeros((n-len(fx),2))])

from scipy.signal import butter,sosfiltfilt,stft,istft
seg=o[T0-S(0.1):T1+S(0.1)].T
f_,t_,Z=stft(seg,sr,nperseg=4096,noverlap=3072)
Lz,Rz=Z[0],Z[1]
ratio=np.abs(Lz-Rz)/(np.abs(Lz)+np.abs(Rz)+1e-9)          # 0 = centre-panned (vocal-like), larger = off-centre
mask=np.clip((ratio-LO)/(HI-LO),0,1)
from scipy.ndimage import uniform_filter
mask=uniform_filter(mask,size=(3,5))
fl=np.clip(FLOOR+(1-FLOOR)*np.clip((f_-HF0)/(HF1-HF0),0,1),0,1)[:,None]   # keep more centre content, all of it in the highs
mask=fl+(1-fl)*mask
_,yb=istft(Z*mask[None],sr,nperseg=4096,noverlap=3072); yb=yb.T[S(0.1):S(0.1)+(T1-T0)]
lp=np.stack([sosfiltfilt(butter(4,BASS_HZ,'low',fs=sr,output='sos'),o[T0:T1,c]) for c in(0,1)],1)
bk=(yb*SIDE_GAIN+lp)
print('rms orig',round(np.sqrt((o[T0:T1]**2).mean())),'bk',round(np.sqrt((bk**2).mean())))
fx*=VOICE_RMS_FRAC*np.sqrt((o[T0:T1]**2).mean()/(fx**2).mean()); fx=fx+bk
E=S(XFADE); ew=np.ones(n); ew[:E]=np.linspace(0,1,E); ew[-E:]=np.linspace(1,0,E)
out=o.copy(); out[T0:T1]=o[T0:T1]*(1-ew[:,None])+fx*ew[:,None]
wr(f'fixed_{NAME}.wav',out)
