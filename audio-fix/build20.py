# keep the chord/backing; notch out only the old lead's C#5 harmonics, add TTS 笔 at C#5.   usage: build16.py out.wav
import wave,subprocess,sys,os,numpy as np
from scipy.signal import stft,istft
sr=44100;outp=sys.argv[1];F0=float(os.environ.get('F0','554.37'));DEPTH=float(os.environ.get('DEPTH','0.99'));CF=float(os.environ.get('CF','0.1'));VF=float(os.environ.get('VF','1.25'))
T0,T1=18.33,18.73;XF=0.03
V=dict(f='tts/zh-CN-XiaoyiNeural_slow.wav',c=(0.27,0.345),v=(0.36,0.56),f0=279.)
def rd(p):
    w=wave.open(p);return np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,w.getnchannels()).astype(float)
def wr(p,a):
    w=wave.open(p,'w');w.setnchannels(a.shape[1]);w.setsampwidth(2);w.setframerate(sr);w.writeframes(np.clip(a,-32768,32767).astype(np.int16).tobytes());w.close()
def rb(a,st,tag):
    wr(f'{tag}_i.wav',a);subprocess.run(['rubberband','-3','-F','-p',f'{st:.4f}',f'{tag}_i.wav',f'{tag}_o.wav'],check=True,capture_output=True);return rd(f'{tag}_o.wav')
S=lambda t:int(round(t*sr));o=rd('final.wav');a,b=S(T0),S(T1);n=b-a
# --- notch the old lead (harmonics of F0) in this window only
P=S(0.15);seg=o[a-P:b+P].T
f_,t_,Z=stft(seg,sr,nperseg=4096,noverlap=3072)
g=np.ones_like(f_)
for hk in sorted(set([F0*k for k in range(1,9)]+[F0/2*k for k in range(1,17) if k%2])):
    sig=max(14.0,0.022*hk);g-=DEPTH*np.exp(-0.5*((f_-hk)/sig)**4)
g=np.clip(g,0,1)
ratio=np.abs(Z[0]-Z[1])/(np.abs(Z[0])+np.abs(Z[1])+1e-9);mk=np.clip((ratio-0.25)/0.35,0,1)
hf=np.clip((f_-380)/150,0,1)[:,None];mk=1-hf*(1-(CF+(1-CF)*mk))     # above ~2-3 kHz drop centre-panned (the old x/i formants)
_,y=istft(Z*g[None,:,None]*mk[None],sr,nperseg=4096,noverlap=3072);y=y.T[P:P+n]
removed=o[a:b]-y;rm=np.sqrt((removed**2).mean())
# --- TTS 笔 at C#5
tt=rd(V['f']).mean(1,keepdims=True);tt=np.repeat(tt,2,1)
def voice(F,tag):
    st=12*np.log2(F/V['f0']);cons=rb(tt[S(V['c'][0]):S(V['c'][1])],st,'c'+tag);v=rb(tt[S(V['v'][0]):S(V['v'][1])],st,'v'+tag);need=n-len(cons)+S(0.02);X=S(0.04);sus=v
    while len(sus)<need+X: v=v[::-1]; w=np.linspace(0,1,X)[:,None]; sus=np.vstack([sus[:-X],sus[-X:]*(1-w)+v[:X]*w,v[X:]])
    sus=sus[:need].copy();w=np.linspace(0,1,S(0.02))[:,None]
    r=np.vstack([cons[:-len(w)],cons[-len(w):]*(1-w)+sus[:len(w)]*w,sus[len(w):]])[:n];r[-S(0.05):]*=np.linspace(1,0,S(0.05))[:,None];return r/np.sqrt((r**2).mean())
HI_W=float(os.environ.get('HI_W','1.4'))
LO_W=float(os.environ.get('LO_W','0.35'));BL=float(os.environ.get('BL','0.8'));PRE=S(float(os.environ.get('PRE','0.07')))
bw=rd('tts/xy_一笔一画.wav').mean(1,keepdims=True);bw=np.repeat(bw,2,1);bur=bw[S(0.328):S(0.347)].copy()   # the "b": closure release + first formant transition
bur*=np.linspace(0,1,S(0.002))[:,None].clip(0,1).repeat(1,0)[:1].mean() if False else 1
from scipy.signal import butter as _b,sosfiltfilt as _sf
bur=_sf(_b(4,float(os.environ.get('BLP','3500')),'low',fs=sr,output='sos'),bur,axis=0)   # soften the pop: no harsh top end
bur[:S(0.005)]*=np.linspace(0,1,S(0.005))[:,None];bur[-S(0.008):]*=np.linspace(1,0,S(0.008))[:,None]
bur/=np.sqrt((bur**2).mean())
def delayed(r,d,fade):   # silence d, then voice fades in over `fade`
    r=np.vstack([np.zeros((d,2)),r])[:n].copy();r[d:d+fade]*=np.linspace(0,1,fade)[:,None];return r
hv=delayed(voice(F0,'h'),PRE,S(0.03));lv_=delayed(voice(F0/2,'l'),PRE,S(0.03))
fx=rm*(HI_W*hv+LO_W*lv_)
bz=np.zeros((n,2));bz[PRE-S(0.004):PRE-S(0.004)+len(bur)]=bur*rm*BL;fx+=bz;st=0
patch=y+fx
E=S(XF);ew=np.ones(n);ew[:E]=np.linspace(0,1,E);ew[-E:]=np.linspace(1,0,E)
np.save(outp+'.patch.npy',patch)
out=o.copy()
for d in (0,S(51.6)): out[a+d:b+d]=o[a+d:b+d]*(1-ew[:,None])+patch*ew[:,None]
wr(outp,out);print('removed rms',round(rm),'orig rms',round(np.sqrt((o[a:b]**2).mean())),'st',round(st,2))
# diagnostics: band levels before/after (mid)
def lv(x,f):
    x=x.mean(1)*np.hanning(n);N=1<<16;X=np.abs(np.fft.rfft(x,N));fr=np.fft.rfftfreq(N,1/sr);return 20*np.log10(X[(fr>f-6)&(fr<f+6)].max()+1)
for nm,f in (('F#4',370),('A4',440),('C#5',554.4),('D5',583),('2xC#5',1108.7)):
    print(nm,round(lv(o[a:b],f)),'->',round(lv(patch,f)))
