# Episode 2 soundtrack. argv: voice file (or 'none' for the silent-narration preview), output wav
# Builds the soundtrack: narration + synthesized score and effects (no samples, no credits).
import numpy as np, subprocess, sys, wave
SR=48000; D=49.6; N=int(SR*D); rng=np.random.default_rng(4); L=np.zeros(N); Rr=np.zeros(N)
voice=np.zeros(SR) if sys.argv[1]=='none' else np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',sys.argv[1],'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
def add(x,t,g=1,pan=0):
    i=int(t*SR); x=x[:max(0,N-i)]; L[i:i+len(x)]+=x*g*np.cos((pan+1)*np.pi/4)*1.414; Rr[i:i+len(x)]+=x*g*np.sin((pan+1)*np.pi/4)*1.414
T=lambda d: np.arange(int(d*SR))/SR
def filt(x,lo=None,hi=None):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR)
    if lo: X*=1/(1+(lo/np.maximum(f,1e-3))**4)
    if hi: X*=1/(1+(f/hi)**4)
    return np.fft.irfft(X,len(x))
noise=lambda d: rng.standard_normal(int(d*SR))
def env(n,a,r): t=np.arange(n)/SR; d=n/SR; return np.clip(t/a,0,1)*np.clip((d-t)/r,0,1)
def tick(f=2600): t=T(.06); return (np.sin(2*np.pi*f*t)*.5+filt(noise(.06),1500,7000)*.5)*np.exp(-t*95)
def bell(f=196,d=5):
    t=T(d); return sum(a*np.sin(2*np.pi*f*r*t+i)*np.exp(-t*k) for i,(r,a,k) in enumerate([(.5,.6,.7),(1,1,.9),(1.19,.55,1.3),(1.5,.4,1.7),(2,.5,2.1),(2.74,.25,3),(3.76,.15,4.5)]))*np.clip(t/.003,0,1)
def boom(f=48,d=1.8): t=T(d); return np.sin(2*np.pi*(f*t+14*(1-np.exp(-t*9))/9*2))*np.exp(-t*2.6)
def whoosh(d=.6): n=noise(d); t=np.linspace(0,1,len(n)); return filt(n,300,2600)*np.sin(np.pi*t**1.6)**2
def knock():
    t=T(.35); return np.sin(2*np.pi*105*t)*np.exp(-t*28)+.6*np.sin(2*np.pi*231*t)*np.exp(-t*42)+filt(noise(.35),200,1400)*np.exp(-t*60)*.7
def pad(notes,d,a=1.2,r=1.5,b=900,trem=0):
    t=T(d); x=np.zeros(len(t))
    for f in notes:
        for det in (-.0035,0,.004): p=2*np.pi*f*(1+det)*t+rng.random()*6; x+=np.sin(p)+.35*np.sin(2*p)+.18*np.sin(3*p)
    if trem: x*=.75+.25*np.sin(2*np.pi*trem*t)
    return filt(x,None,b)*env(len(t),a,r)/len(notes)/4
def pluck(f,d=1.8): t=T(d); return (np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t)*np.exp(-t*3)+.15*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*9))*np.exp(-t*2.6)*np.clip(t/.004,0,1)
m=lambda n:440*2**((n-69)/12)

w=filt(noise(16),200,800); add(w*(.5+.5*np.sin(2*np.pi*.21*T(16)))*env(len(w),.6,.6),0,.13); add(filt(noise(30),90,420)*env(30*SR,1,1),16,.07)
add(pad([m(26),m(33),m(38),m(44)],10.2,.4,1,460,.8),0,.42); add(boom(38,2.4),.05,.6); add(boom(42,2),7.4,.45)
for i in range(9): add(boom(46,.35),.8+i*1.0,.2); add(boom(42,.3),1.0+i*1.0,.13)
add(pad([m(45),m(52),m(57),m(60)],6.4,.8,.8,700),9.8,.2)
for t0,n in [(10.2,69),(11.1,72),(12,71),(12.9,64),(13.8,65),(14.8,60)]: add(pluck(m(n),2.6),t0,.11,-.1)
for i in range(6): add(filt(noise(.2),200,1500)*np.exp(-T(.2)*32),10.2+i*.58,.3)
add(pad([m(41),m(48),m(56),m(60)],5.4,.6,.6,850),15.9,.2)
for t0,n in [(16.2,72),(17.2,68),(18.6,67),(19.6,65),(20.4,60)]: add(pluck(m(n),2.4),t0,.1,.1)
for k in (21.3,21.55,21.8,22.6,22.85,23.1,23.8,24.4,24.65,25.4): add(knock(),k,.9,-.1)
add(pad([m(26),m(32),m(39)],5.2,.3,.3,520,3),20.9,.36)
for i in range(18): add(tick(2600 if i%2 else 2100),26+i*.3*(1-.006*i),.34,.15)
for i in range(26): add(boom(52,.35),21+i*.55*(1-.008*i),.12+.012*i)
W=np.zeros(int(5*SR)); 
for i in range(60): n=noise(rng.uniform(.25,.6)); n=filt(n,rng.uniform(900,2200),rng.uniform(3000,6500))*np.hanning(len(n)); p=int(rng.uniform(0,1)**.6*4.3*SR); W[p:p+len(n)]+=n[:len(W)-p]
add(W,26.2,.16)
r=filt(noise(4.6),500,5200)*np.linspace(0,1,int(4.6*SR))**3; add(r,31.1,.26)
ch=T(3.4); add(filt(sum(np.sin(2*np.pi*f*(1+.05*(ch/3.4)**2)*ch+i) for i,f in enumerate([m(62),m(63),m(68),m(69)])),300,2600)*(ch/3.4)**2*np.clip((3.4-ch)/.02,0,1),32.2,.06)
add(bell(130.8,6),35.72,.42); add(boom(42,2.4),35.72,.7)
add(pad([m(48),m(55),m(64),m(67)],4.4,1.4,.9,1300),37.4,.17)
for t0,n in [(38.4,76),(39.4,79),(40.4,84),(41.1,83)]: add(pluck(m(n),2.2),t0,.1)
add(pad([m(38),m(45),m(53),m(56)],4.5,.8,.1,520),41.6,.24)
for t0,n in [(42.2,68),(43.1,65),(44.0,62),(44.9,56)]: add(pluck(m(n)*.997,3),t0,.12)
for k,g in [(3.9,.15),(9.9,.25),(15.9,.2),(20.9,.22),(25.9,.2),(27.05,.18),(27.85,.18),(28.55,.18),(29.45,.2),(30.95,.25)]: add(whoosh(),k-.3,g,rng.uniform(-.4,.4))
def verb(x): n=int(2.2*SR); ir=rng.standard_normal(n)*np.exp(-np.arange(n)/SR*3.1); ir=filt(ir,150,5200); ir/=np.sqrt((ir**2).sum()); M=len(x)+n; return np.fft.irfft(np.fft.rfft(x,M)*np.fft.rfft(ir,M),M)[:len(x)]
L=.68*(L+.32*verb(L)); Rr=.68*(Rr+.32*verb(Rr))
v=np.zeros(N); v[:min(N,len(voice))]=voice[:N]; pk=np.abs(v).max(); v=v/pk if pk else v; e=np.convolve(np.abs(v),np.ones(4800)/4800,'same'); duck=1-.5*np.clip(e/.07,0,1); 
cut=np.ones(N); i=int(46*SR); k=int(.05*SR); cut[i:]=0; cut[i:i+k]=np.linspace(1,0,k); tk=np.zeros(N); q=tick(2100); tk[int(46.25*SR):int(46.25*SR)+len(q)]=q*.6; eb=(bell(130.8,2.9)*.2+boom(42,2.9)*.3)*env(int(2.9*SR),.004,.9); j=int(46.65*SR); tk[j:j+len(eb)]+=eb[:N-j]
wet=verb(v)*.05 if pk else 0; out=np.tanh(np.stack([L*duck*cut+v*.92+wet+tk,Rr*duck*cut+v*.92+wet+tk],1)*1.05)*.93
with wave.open(sys.argv[2],'wb') as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((np.clip(out,-1,1)*32767).astype('<i2').tobytes())
print('ok',round(N/SR,2))
