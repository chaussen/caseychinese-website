# usage: venv/bin/python build15.py VOICE_KEY OUT.wav
import wave,subprocess,sys,numpy as np
from scipy.signal import butter,sosfiltfilt,stft,istft
from scipy.ndimage import uniform_filter
sr=44100;key,outp=sys.argv[1],sys.argv[2]
V={'xiaoyi':dict(f='tts/zh-CN-XiaoyiNeural_slow.wav',c=(0.27,0.345),v=(0.36,0.56),f0=279.),
   'yunxi':dict(f='tts/zh-CN-YunxiNeural_slow.wav',c=(0.34,0.435),v=(0.47,1.00),f0=128.)}[key]
import os;TGT=float(os.environ.get("TGT","370"))
T0,T1=17.74,18.31   # sung 笔 (first phrase)
FLOOR=float(os.environ.get("FLOOR","0.15"));LO,HI,SIDE_GAIN,BASS_HZ,HF0,HF1,XF,FRAC=0.25,0.6,1.6,260,3000,6000,0.08,0.8
def rd(p):
    w=wave.open(p);return np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,w.getnchannels()).astype(float)
def wr(p,a):
    w=wave.open(p,'w');w.setnchannels(a.shape[1]);w.setsampwidth(2);w.setframerate(sr);w.writeframes(np.clip(a,-32768,32767).astype(np.int16).tobytes());w.close()
def rb(a,ratio,st,tag):
    wr(f'{tag}_i.wav',a);subprocess.run(['rubberband','-3','-F','-t',f'{ratio:.5f}','-p',f'{st:.4f}',f'{tag}_i.wav',f'{tag}_o.wav'],check=True,capture_output=True);return rd(f'{tag}_o.wav')
S=lambda t:int(round(t*sr));o=rd('orig.wav')
tt=rd(V['f']).mean(1,keepdims=True);tt=np.repeat(tt,2,1)
st=12*np.log2(TGT/V['f0']);n=S(T1-T0)
cons=tt[S(V['c'][0]):S(V['c'][1])];vow=tt[S(V['v'][0]):S(V['v'][1])]
cons=rb(cons,1.0,st,'c15')   # keep burst length, same pitch move
need=n-len(cons)+S(0.02)
v=rb(vow,1.0,st,'v15');X=S(0.04);sus=v
while len(sus)<need+X: v=v[::-1]; w=np.linspace(0,1,X)[:,None]; sus=np.vstack([sus[:-X],sus[-X:]*(1-w)+v[:X]*w,v[X:]])
sus=sus[:need].copy()
# onset blend cons->vowel, release fade
w=np.linspace(0,1,S(0.02))[:,None];fx=np.vstack([cons[:-len(w)],cons[-len(w):]*(1-w)+sus[:len(w)]*w,sus[len(w):]])[:n]
fx[-S(0.05):]*=np.linspace(1,0,S(0.05))[:,None]
a,b=S(T0),S(T1)
seg=o[a-S(0.1):b+S(0.1)].T
f_,t_,Z=stft(seg,sr,nperseg=4096,noverlap=3072);Lz,Rz=Z[0],Z[1]
ratio=np.abs(Lz-Rz)/(np.abs(Lz)+np.abs(Rz)+1e-9);mask=uniform_filter(np.clip((ratio-LO)/(HI-LO),0,1),size=(3,5))
fl=np.clip(FLOOR+(1-FLOOR)*np.clip((f_-HF0)/(HF1-HF0),0,1),0,1)[:,None];mask=fl+(1-fl)*mask
_,yb=istft(Z*mask[None],sr,nperseg=4096,noverlap=3072);yb=yb.T[S(0.1):S(0.1)+(b-a)]
lp=np.stack([sosfiltfilt(butter(4,BASS_HZ,'low',fs=sr,output='sos'),o[a:b,c]) for c in(0,1)],1)
bk=yb*SIDE_GAIN+lp
fx=fx*FRAC*np.sqrt((o[a:b]**2).mean()/(fx**2).mean())+bk
E=S(XF);ew=np.ones(b-a);ew[:E]=np.linspace(0,1,E);ew[-E:]=np.linspace(1,0,E)
out=o.copy();out[a:b]=o[a:b]*(1-ew[:,None])+fx*ew[:,None]
wr(outp,out);np.save(outp+'.patch.npy',fx);print('st',round(st,2),'done')
