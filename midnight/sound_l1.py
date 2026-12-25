# Level One soundtrack. argv: voice file (or 'none' for the silent-narration preview), output wav
# Builds the soundtrack: narration + synthesized score and effects (no samples, no credits).
import numpy as np, subprocess, sys, wave
SR=48000; D=54.9; N=int(SR*D); rng=np.random.default_rng(4); L=np.zeros(N); Rr=np.zeros(N)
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

def saw(f,d,b=900,a=.01,r=.1,det=.006): t=T(d); return filt(sum(((f*(1+k*det)*t+rng.random())%1)*2-1 for k in (-1,0,1)),None,b)*env(len(t),a,r)/3
def kick(g=1): t=T(.5); return np.sin(2*np.pi*(46*t+9*(1-np.exp(-t*34))))*np.exp(-t*7.5)*g
def snare(): t=T(.35); return (filt(noise(.35),700,8000)*.7+np.sin(2*np.pi*185*t)*.4)*np.exp(-t*15)
def hat(): return filt(noise(.07),6000,None)*np.exp(-T(.07)*70)
def zing(f,d=1.4): t=T(d); return sum(np.sin(2*np.pi*f*r*t)*np.exp(-t*(2.5+r)) for r in (1,2.01,3.02))*np.clip(t/.002,0,1)/3
rain=filt(noise(51.4),900,7000)*.55+filt(noise(51.4),200,900)*.3; e=np.ones(len(rain)); tt=np.arange(len(rain))/SR; e[(tt>31.1)&(tt<37.3)]=.18; e[(tt>4.2)&(tt<9.05)]=.5; e=np.convolve(e,np.ones(4800)/4800,'same'); add(rain*e*env(len(rain),.3,.05),0,.055)
# city: slow neon pulse
for i in range(9): add(saw(m([38,38,41,36][i//2%4]-12),.44,420),i*.46,.24); add(hat(),.23+i*.46,.05,.3)
add(pad([m(50),m(57),m(62),m(65)],4.6,.4,.5,1300),0,.2)
for i,n in enumerate([74,81,77,84,81,86]): add(pluck(m(n),1.2),.4+i*.6,.06,(-1)**i*.4)
# home: a small lonely piano
add(pad([m(43),m(50),m(58)],5.0,.7,.5,700),4.2,.14)
for t0,n in [(4.4,74),(5.1,70),(5.9,69),(6.8,67),(7.6,65),(8.3,62)]: add(pluck(m(n),2.8),t0,.13,-.1)
for i in range(6): add(zing(1900+rng.random()*500,.25),4.5+i*.78,.035,.4)
# pushed down
add(boom(46,1.4),9.72,.8); add(whoosh(.5),9.45,.3); add(filt(noise(.9),300,3500)*np.exp(-T(.9)*5),11.1,.32)
add(pad([m(38),m(45),m(53)],6,.6,.5,620),9.1,.2)
for i,n in enumerate([62,65,69,74,77]): add(pluck(m(n),2),12.9+i*.42,.10,.05)
# the giant
rum=filt(noise(10.6),25,130)*env(int(10.6*SR),.4,.6); add(rum,14.9,.9)
for k,g in [(15.3,1),(16.3,.7),(17.4,.9),(18.3,.7),(19.1,.7),(20.0,.8),(20.9,.8)]: add(boom(34,1.6),k,g)
t=T(2.2); add(filt(sum(((f*(1-.12*t/2.2)*t)%1)*2-1 for f in (55,58.5,82)),60,900)*env(len(t),.25,.9),16.3,.26)
for i in range(13): add(saw(m(26+[0,0,1,0][i%4]),.4,360),15.2+i*.5,.3); add(kick(),15.2+i*.5,.35)
add(whoosh(.7),21.4,.5); add(boom(40,2.6),21.95,1.2); add(filt(noise(1.6),80,2600)*np.exp(-T(1.6)*3),21.95,.6)
t=T(1.6); add(np.sin(2*np.pi*3200*t)*np.exp(-t*2.2),22.05,.03)
for i in range(4): add(boom(46,.35),23.5+i*.75,.35); add(boom(42,.3),23.68+i*.75,.22)
# the screen
for i,n in enumerate([81,88,93]): add(zing(m(n)),25.8+i*.07,.14)
add(pad([m(50),m(57),m(64),m(69)],5.4,.4,.1,1700),25.8,.16)
for i in range(18): add(tick(3400),27.6+i*.115,.05,.2)
add(zing(m(98)),30.55,.2)
rs=np.linspace(0,1,int(1.6*SR)); add(filt(noise(1.6),500,7000)*rs**3,29.5,.35)
# power up
add(boom(38,2.6),31.08,1.1)
for i in range(12): b0=31.1+i*.5; add(kick(),b0,.75); add(snare(),b0+.25,.10+.02*i) if i%2 else None; [add(hat(),b0+k*.125,.05+.004*i,.3) for k in range(4)]; add(saw(m([38,38,41,43,45,45,48,48,50,50,50,50][i]-12),.46,700+90*i),b0,.34)
for i,(t0,ns) in enumerate([(31.1,[50,57,62,65]),(33.1,[53,60,65,69]),(35.0,[55,62,67,71]),(36.15,[57,62,66,69,74,81])]): add(sum(saw(m(n),2.0 if i<3 else 1.6,1500+500*i,.02,.25) for n in ns)/len(ns),t0,.42)
for i in range(48): add(pluck(m([62,65,69,74,77,81,86,89][i%8]+(12 if i>31 else 0)),.5),31.2+i*.103,.045+.001*i,(-1)**i*.4)
for i in range(26): add(filt(noise(.09),1200,9000)*np.exp(-T(.09)*45),31.2+rng.random()*6,.18*rng.random()+.05,rng.uniform(-.7,.7))
add(boom(40,2.4),36.15,1.2); add(filt(noise(1.2),200,6000)*np.exp(-T(1.2)*4),36.15,.4)
# one finger
add(whoosh(1.0),37.35,.5); add(zing(m(86),2.2),38.28,.4); add(boom(36,1),38.28,.6)
add(boom(34,3.2),39.4,1.5); add(filt(noise(2.6),40,3000)*np.exp(-T(2.6)*2),39.4,.9)
for i in range(26): add(filt(noise(.16),80,900)*np.exp(-T(.16)*26),39.7+rng.random()*1.6,.5*rng.random(),rng.uniform(-.8,.8))
# after
add(pad([m(38),m(45),m(52),m(57)],5,.6,.6,900),41.4,.22)
for t0,n in [(41.6,62),(42.4,65),(43.2,64),(44.1,69),(45.1,74),(45.9,72)]: add(pluck(m(n),2.6),t0,.11,.05)
for i in range(3): add(zing(m(70)*(1 if i%2 else .94),.5),46.4+i*.22,.2)
add(pad([m(26),m(32),m(39),m(44)],5.1,.3,.05,480,4),46.3,.42)
add(boom(32,3),49.0,1.2)
t=T(3.4); add(filt(sum(np.sin(2*np.pi*f*(1+.05*(t/3.4)**2)*t+i) for i,f in enumerate([m(62),m(63),m(68),m(69),m(75)])),300,3000)*(t/3.4)**2*np.clip((3.4-t)/.02,0,1),47.9,.12)
for i in range(4): add(boom(46,.35),49.2+i*.52,.4)
for k,g in [(4.0,.2),(8.9,.2),(15.0,.2),(25.4,.16),(43.7,.12),(46.2,.2)]: add(whoosh(),k-.2,g,rng.uniform(-.4,.4))
def verb(x): n=int(2.2*SR); ir=rng.standard_normal(n)*np.exp(-np.arange(n)/SR*3.1); ir=filt(ir,150,5200); ir/=np.sqrt((ir**2).sum()); M=len(x)+n; return np.fft.irfft(np.fft.rfft(x,M)*np.fft.rfft(ir,M),M)[:len(x)]
L=.68*(L+.32*verb(L)); Rr=.68*(Rr+.32*verb(Rr))
v=np.zeros(N); v[:min(N,len(voice))]=voice[:N]; pk=np.abs(v).max(); v=v/pk if pk else v; e=np.convolve(np.abs(v),np.ones(4800)/4800,'same'); duck=1-.5*np.clip(e/.07,0,1); 
cut=np.ones(N); i=int(51.3*SR); k=int(.05*SR); cut[i:]=0; cut[i:i+k]=np.linspace(1,0,k); tk=np.zeros(N); q=tick(2100);  
# quest screen: chime, bass hit, rising arpeggio, rain
def put(x,t,g):
    k=int(t*SR); x=x[:max(0,N-k)]; tk[k:k+len(x)]+=x*g
rn=(filt(noise(3.5),900,7000)*.55+filt(noise(3.5),200,900)*.3)*env(int(3.5*SR),.25,.35); put(rn,51.4,.04)
for i,n in enumerate([81,88,93,100]): put(zing(m(n),2.2),51.68+i*.07,.20)
put(boom(42,2),51.68,.55); put(sum(saw(m(n),2.6,1500,.03,.9) for n in [50,57,62,66,69])/5,51.75,.42)
for i,n in enumerate([74,78,81,86,90,93]): put(pluck(m(n),1.4),52.35+i*.16,.13)
put(zing(m(98),1.6),53.4,.12)
tk*=np.where(np.arange(N)/SR>54.6,np.clip((54.88-np.arange(N)/SR)/.28,0,1),1)
wet=verb(v)*.05 if pk else 0; out=np.tanh(np.stack([L*duck*cut+v*.92+wet+tk,Rr*duck*cut+v*.92+wet+tk],1)*1.05)*.93
with wave.open(sys.argv[2],'wb') as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((np.clip(out,-1,1)*32767).astype('<i2').tobytes())
print('ok',round(N/SR,2))
