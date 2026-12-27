# One take, three gods: Voltar (storm), Gorr (stone), Solon (king). Effects are synthesised here.
import numpy as np, subprocess, sys, wave
SR=48000; OUT=sys.argv[1]; rng=np.random.default_rng(4)
def load(a,b,f=''):
    r=subprocess.run(['ffmpeg','-loglevel','error','-ss',str(a),'-t',str(b-a),'-i','voice/gods_original.mp3','-ac','1','-ar',str(SR)]+(['-af',f] if f else [])+['-f','f32le','-'],capture_output=True); return np.frombuffer(r.stdout,'<f4').astype(float).copy()
def filt(x,lo=0,hi=1e9,o=2):
    X=np.fft.rfft(x,len(x)*2); f=np.fft.rfftfreq(len(x)*2,1/SR); g=1/np.sqrt(1+(f/hi)**(2*o)); 
    if lo: g*=1/np.sqrt(1+(lo/np.maximum(f,1e-3))**(2*o))
    return np.fft.irfft(X*g)[:len(x)]
def verb(x,t,lo=120,hi=4500,pre=.03,seed=1):
    r=np.random.default_rng(seed); n=int(t*1.3*SR); o=[]
    for c in (0,1):
        ir=filt(r.standard_normal(n)*np.exp(-6.9*np.arange(n)/SR/t),lo,hi); ir/=np.sqrt((ir**2).sum()); m=len(x)+n; L=1<<int(np.ceil(np.log2(m))); y=np.fft.irfft(np.fft.rfft(x,L)*np.fft.rfft(ir,L),L)[:m]; o.append(np.concatenate([np.zeros(int(pre*SR)),y]))
    return np.stack(o,1)
def mix(L,parts):
    o=np.zeros((int(L*SR),2))
    for t,x,g in parts:
        if x.ndim==1: x=np.stack([x,x],1)
        i=int(t*SR); n=min(len(x),len(o)-i); 
        if n>0: o[i:i+n]+=x[:n]*g
    return o
nm=lambda x:x/(np.abs(x).max()+1e-9); T=lambda d:np.arange(int(d*SR))/SR
fade=lambda x,a=.01,b=.04:x*np.minimum(1,np.minimum(np.arange(len(x))/(a*SR),np.arange(len(x))[::-1]/(b*SR)))
def boom(f0=70,f1=28,d=1.4): t=T(d); return np.sin(2*np.pi*np.cumsum(f1+(f0-f1)*np.exp(-t*14))/SR)*np.exp(-t*3.2)
def thunder(d=3): t=T(d); n=rng.standard_normal(len(t)); r=filt(n,25,260)*np.exp(-t*1.5)*(1+.7*np.sin(2*np.pi*3.1*t+1)*np.exp(-t)); c=filt(rng.standard_normal(len(t)),900,9000)*np.exp(-t*16); return nm(nm(r)+.55*nm(c))
def rock(d=.9): t=T(d); o=filt(rng.standard_normal(len(t)),60,900)*np.exp(-t*9); [o.__setitem__(slice(i:=int(rng.uniform(.03,.6)*SR),min(len(o),i+2400)),o[i:i+2400]+filt(rng.standard_normal(min(2400,len(o)-i)),300,3500)*np.exp(-np.arange(min(2400,len(o)-i))/500)*rng.uniform(.2,.6)) for _ in range(9)]; return nm(o)
def save(n,x,lufs=-14):
    x=x/np.abs(x).max()*.9; w=wave.open(OUT+'/_t.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype('<i2').tobytes()); w.close()
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',OUT+'/_t.wav','-af',f'loudnorm=I={lufs}:TP=-1.5:LRA=20','-ar',str(SR),OUT+f'/{n}.wav'])
rb=lambda p,t=1:f'rubberband=pitch={p}:tempo={t}:formant=shifted'
# Voltar: hard and electric, thunder on KNEEL
a=nm(fade(load(.04,3.66,rb(.86)))); t=np.arange(len(a))/SR; gr=np.tanh(a*4); el=filt(a*np.sign(np.sin(2*np.pi*58*t)),900,7000); lo=nm(fade(load(.04,3.66,rb(.5)))); lo=lo[:len(a)]; lo=np.pad(lo,(0,len(a)-len(lo))); v=nm(a+.35*gr+.22*el+.45*filt(lo,30,400))
save('voltar',mix(6.6,[(0.5,v,.95),(0.5,verb(v,2.6),.42),(0,thunder(3.2),.35),(3.3,thunder(3.2),.8),(3.3,boom(),.8)]))
# Gorr: a slow mountain, stones on every word
a=nm(fade(load(4.93,8.52,rb(.7,.86)))); lo=nm(fade(load(4.93,8.52,rb(.42,.86)))); n=min(len(a),len(lo)); a,lo=a[:n],lo[:n]; env=np.convolve(np.abs(a),np.ones(2400)/2400,'same'); gv=filt(rng.standard_normal(n),80,1400)*env; v=nm(a+.75*filt(lo,25,500)+.5*nm(gv)*np.abs(a).max()+.25*np.tanh(a*5)); k=1/.86
W=[.5+(x-4.93)*k for x in (4.98,6.0,7.2,7.76)]; save('gorr',mix(7.4,[(.5,v,.95),(.5,verb(v,2.0,60,2200),.38)]+[(w,rock(),.34) for w in W]+[(w,boom(60,24),.5) for w in W[:2]+W[3:]]))
# Solon: calm, close and huge, a reversed swell before "Silence"
def king(x): h=nm(fade(load(*x,rb(.9)))); l=nm(fade(load(*x,rb(.45)))); n=min(len(h),len(l)); h,l=h[:n],l[:n]; d=np.concatenate([np.zeros(int(.018*SR)),h])[:n]; return nm(h+.35*filt(l,30,350)+.3*d)
v1=king((9.9,14.62)); v2=king((14.86,15.92)); r2=verb(v2,3.4,200,6000); sw=r2[:int(2.2*SR)][::-1]*np.linspace(0,1,int(2.2*SR))[:,None]**2; t=T(9.5); pad=sum(np.sin(2*np.pi*f*t+p)*(1+.2*np.sin(2*np.pi*.3*t+p)) for f,p in ((73.4,0),(110,1),(146.8,2),(174.6,3),(220.4,4)))*np.minimum(1,t/2)*np.where(t<5.9,1,np.exp(-(t-5.9)*9)); s0=.6; q=s0+(14.86-9.9)+.75
save('solon',mix(9.5,[(s0,v1,.85),(s0,verb(v1,3.6,150,6000),.4),(0,nm(pad),.13),(q-2.2,sw/np.abs(sw).max(),.3),(q,v2,1.0),(q,r2,.5)]))
def lev(n):
    x=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',OUT+f'/{n}.wav','-ac','1','-ar','8000','-f','f32le','-'],capture_output=True).stdout,'<f4'); print(n,round(len(x)/8000,2),' '.join('%.0f'%(20*np.log10(np.sqrt((x[i:i+2000]**2).mean())+1e-6)) for i in range(0,len(x),2000)))
[lev(n) for n in ('voltar','gorr','solon')]
x=load(0,16); print('raw',' '.join('%.0f'%(20*np.log10(np.sqrt((x[i:i+12000]**2).mean())+1e-6)) for i in range(0,len(x),12000)))
