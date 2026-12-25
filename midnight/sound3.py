# Episode 3 soundtrack. argv: voice file (or 'none' for the silent-narration preview), output wav
# Builds the soundtrack: narration + synthesized score and effects (no samples, no credits).
import numpy as np, subprocess, sys, wave
SR=48000; D=54.4; N=int(SR*D); rng=np.random.default_rng(4); L=np.zeros(N); Rr=np.zeros(N)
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

# --- same cues as episode 1, moved to episode 2's scenes ---
add(filt(noise(20),90,420)*env(20*SR,1,1),0,.07); add(filt(noise(35),90,420)*env(35*SR,1,1),19,.07); w=filt(noise(10),250,800); add(w*(.5+.5*np.sin(2*np.pi*.23*T(10)))*env(len(w),.4,1),0,.09)
def grandpa(t,d,beats): add(pad([m(26),m(33),m(39)],d,.6,.6,420,.9),t,.42); [ (add(boom(46,.35),t+.4+i*.6,.26),add(boom(42,.3),t+.58+i*.6,.17)) for i in range(beats) ]
def theme(t): add(pad([m(38),m(45),m(53),m(57)],6.2,1.0,1.0,700),t,.2); [add(pluck(m(n)),t+.3+i*.62,.09,-.3+.08*i) for i,n in enumerate([74,77,81,77,76,72,69,72])]
def lonely(t,d,notes,gap): add(pad([m(45),m(52),m(60)],d,.8,.8,800),t,.15); [add(pluck(m(n),2.6),t+.3+i*gap,.11,-.1) for i,n in enumerate(notes)]
def fight(t,d): add(pad([m(38),m(44),m(50)],d,.4,.05,600,5),t,.24); [add(boom(55,.45),t+.1+i*.5*(1-.012*i),.1+.014*i) for i in range(int(d*2))]
lonely(0,5.4,[69,64,65,64,60,57],.75)
def zap(d): t=T(d); return filt(np.sign(np.sin(2*np.pi*(900+500*np.sign(np.sin(2*np.pi*17*t)))*t)),600,4000)*env(len(t),.01,.05)
add(tick(1500),5.2,.9); add(zap(.16),5.27,.10); add(filt(noise(2.5),900,3800)*env(int(2.5*SR),.05,.1),6.8,.035); add(zap(.1),9.2,.08)
grandpa(9.3,4.6,7); add(whoosh(1.0),11.9,.3); add(boom(42,2),12.15,.55)
for i in range(9): add(filt(noise(.12),300,1800)*np.exp(-T(.12)*40),9.4+i*.23,.25)
fight(13.7,5.9)
k=14.0
while k<19.4: add(tick(2600 if round(k*2)%2 else 2100),k,.36,.15); k+=.5
add(bell(130.8,5),19.45,.34); add(boom(42,2.2),19.45,.55)
rv=bell(130.8,2.6)[::-1]*np.linspace(0,1,int(2.6*SR))**2; add(rv,20.0,.2)
add(pad([m(38),m(44),m(50),m(56)],12.2,1.0,1.0,520,.5),20,.26)
_n=[72,69,72,76,77,81,77,74]
for i,n in enumerate(_n): p=pluck(m(n-12),1.5)[::-1]; add(p*np.linspace(.2,1,len(p)),20.6+i*.95,.10,.3-.08*i)
q=22.6; g=.5
while q<25.0: add(tick(2100),q,.42,-.2); q+=g; g=max(.07,g*.86)
for i in range(13): add(boom(46,.35),25.1+i*.6,.22); add(boom(42,.3),25.28+i*.6,.14)
add(pad([m(45),m(52),m(57),m(60)],5.6,1.4,1.2,900),32,.19)
for t0,n in [(32.6,69),(33.5,72),(34.4,76),(35.9,81),(36.5,79)]: add(pluck(m(n),2.8),t0,.10)
add(pad([m(48),m(55),m(64),m(67),m(72)],5.0,.5,.5,1800),37.1,.22)
for t0,n in [(37.3,72),(37.6,76),(37.95,79),(38.3,84),(38.9,88),(39.6,84),(40.2,79)]: add(pluck(m(n),1.7),t0,.10,.05)
for i in range(6): add(boom(50,.35),39.8+i*.42,.14+.03*i)
r=filt(noise(2.4),500,5200)*np.linspace(0,1,int(2.4*SR))**3; add(r,40.2,.22)
add(bell(130.8,5),42.57,.36); add(boom(42,2.2),42.57,.6)
lonely(43.0,4.0,[72,69,67,65],.8)
cr=T(.9); add(filt(np.sign(np.sin(2*np.pi*np.cumsum(70+50*np.sin(cr*6)+18*rng.standard_normal(len(cr)))/SR)),350,1900)*env(len(cr),.1,.3),43.6,.05,-.2)
grandpa(46.8,4.0,6); add(boom(38,2.4),48.3,.6); add(boom(36,2),49.45,.7)
ch=T(3.9); add(filt(sum(np.sin(2*np.pi*f*(1+.03*(ch/3.9)**2)*ch+i) for i,f in enumerate([m(62),m(63),m(68),m(69),m(75)])),300,2600)*(ch/3.9)**2.2*np.clip((3.9-ch)/.02,0,1),46.9,.08)
for k,g in [(4.0,.13),(13.6,.18),(15.5,.16),(25.0,.2),(27.3,.13),(29.8,.13),(37.0,.18),(46.8,.22)]: add(whoosh(),k-.25,g,rng.uniform(-.4,.4))
def verb(x): n=int(2.2*SR); ir=rng.standard_normal(n)*np.exp(-np.arange(n)/SR*3.1); ir=filt(ir,150,5200); ir/=np.sqrt((ir**2).sum()); M=len(x)+n; return np.fft.irfft(np.fft.rfft(x,M)*np.fft.rfft(ir,M),M)[:len(x)]
L=.68*(L+.32*verb(L)); Rr=.68*(Rr+.32*verb(Rr))
v=np.zeros(N); v[:min(N,len(voice))]=voice[:N]; pk=np.abs(v).max(); v=v/pk if pk else v; e=np.convolve(np.abs(v),np.ones(4800)/4800,'same'); duck=1-.5*np.clip(e/.07,0,1); 
cut=np.ones(N); i=int(50.8*SR); k=int(.05*SR); cut[i:]=0; cut[i:i+k]=np.linspace(1,0,k); tk=np.zeros(N); q=tick(2100); tk[int(51.05*SR):int(51.05*SR)+len(q)]=q*.6; eb=(bell(130.8,2.9)*.2+boom(42,2.9)*.3)*env(int(2.9*SR),.004,.9); j=int(51.45*SR); tk[j:j+len(eb)]+=eb[:N-j]
wet=verb(v)*.05 if pk else 0; out=np.tanh(np.stack([L*duck*cut+v*.92+wet+tk,Rr*duck*cut+v*.92+wet+tk],1)*1.05)*.93
with wave.open(sys.argv[2],'wb') as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((np.clip(out,-1,1)*32767).astype('<i2').tobytes())
print('ok',round(N/SR,2))
