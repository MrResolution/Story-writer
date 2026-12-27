# Rebuilds a soundtrack: lines cut only at real pauses, and music ducked per line so the voice always stays clear.
import numpy as np, wave, json, sys
from gaps import pauses
SR=48000
def rd(f):
    w=wave.open(f); return (np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)/32768).reshape(-1,w.getnchannels())
def remix(bedf,bg,orig,seg,voices,out,K=1,tempo=1,mute=None,end=None,extra=None):
    _,_,ps=pauses(orig); V={k:rd(f)[:,0] for k,f in voices.items()}; bed=rd(bedf)/bg; N=len(bed); vo=np.zeros(N); last=0; lines=[]
    def near(b): return min(ps,key=lambda p:(max(0,p[0]-b,b-p[1]),-(p[1]-p[0])))
    for q in seg:
        a,b,t=q[:3]; src=V[q[3] if len(q)>3 else 'kid']; pa,pb=near(a),near(b)
        s=0 if a==0 else max(pa[0],pa[1]-.12); f=min(pb[1],pb[0]+.2)
        assert f-s>.3,(q,s,f); d0=max(0,s-pa[0],0)
        x=src[int(s/tempo*SR):int(f/tempo*SR)].copy(); n=int(.018*SR); x[:n]*=np.linspace(0,1,n)**2; x[-n:]*=np.linspace(1,0,n)**2
        T=max(t/K,last+.06); k=int(T*SR); x=x[:N-k]; vo[k:k+len(x)]+=x; last=T+len(x)/SR; lines.append((k,k+len(x))); print(f"{T:.1f}-{last:.1f} [{s:.2f}-{f:.2f}]",end="  ")
    lv=[np.sqrt((vo[a:b]**2).mean()) for a,b in lines]; md=np.median(lv)
    for (a,b),l in zip(lines,lv): vo[a:b]*=min(2.4,max(1,md*.8/l))  # lift whispered lines
    vo/=np.abs(vo).max(); F=np.fft.rfftfreq(4096,1/SR); sp=(F>250)&(F<4500); H=np.hanning(4096)
    def lev(x):
        n=len(x)//2048-1; return sum((np.abs(np.fft.rfft(x[i*2048:i*2048+4096]*H))[sp]**2).sum() for i in range(max(1,n)) if len(x[i*2048:i*2048+4096])==4096)/max(1,n)+1e-9
    g=np.ones(N); r=[]
    for a,b in lines:
        d=10*np.log10(lev(vo[a:b])/lev(bed[a:b].mean(1))); k=min(.62,10**((d-15)/20)); k=max(k,.16); A=max(0,a-int(.12*SR)); g[A:b+int(.1*SR)]=np.minimum(g[A:b+int(.1*SR)],k); r.append(round(d-20*np.log10(k),1))
    c=g[::240]; w=72; c=np.convolve(np.pad(c,(w,w),'edge'),np.hanning(w)/np.hanning(w).sum(),'same')[w:-w]; g=np.interp(np.arange(N),np.arange(len(c))*240,c)
    if extra: vo=vo+extra(N,vo)
    rng=np.random.default_rng(2); m=int(1.5*SR); ir=rng.standard_normal(m)*np.exp(-np.arange(m)/SR*4.4); ir/=np.sqrt((ir**2).sum()); M=N+m; wet=np.fft.irfft(np.fft.rfft(vo,M)*np.fft.rfft(ir,M),M)[:N]*.032
    tt=np.arange(N)/SR; z=np.ones(N)
    if mute: z[(tt>mute[0]/K)&(tt<mute[1]/K)]=0; z=np.convolve(z,np.ones(480)/480,'same')
    if end: z*=np.clip((end/K-tt)/.4,0,1)
    o=(bed*.8*g[:,None]+(vo*.95+wet)[:,None])*z[:,None]; pk=np.abs(o).max(); o=o/pk*.95 if pk>.95 else o
    w=wave.open(out,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(o,-1,1)*32767).astype('<i2').tobytes()); print('\n  voice over music per line (dB):',r,'\n')
