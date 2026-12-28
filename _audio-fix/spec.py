import wave,numpy as np
def rd(p):
    w=wave.open(p);return np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,w.getnchannels()).astype(float).mean(1)
sr=44100
o=rd('orig.wav');f=rd('fixed_n.wav')
edges=[100,200,400,800,1600,3200,6400,12000,20000]
def bands(x):
    X=np.abs(np.fft.rfft(x*np.hanning(len(x))))**2;fr=np.fft.rfftfreq(len(x),1/sr)
    return [10*np.log10(X[(fr>=a)&(fr<b)].sum()+1) for a,b in zip(edges,edges[1:])]
S=lambda t:int(t*sr)
for nm,x,a,b in [('orig old',o,10.2,11.6),('v13 patch',f,10.2,11.6),('orig before',o,8.6,10.0),('orig after',o,11.7,13.1)]:
    print(nm,[round(v) for v in bands(x[S(a):S(b)])])
