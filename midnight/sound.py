# Builds the soundtrack: narration + synthesized score and effects (no samples, no credits).
import numpy as np, subprocess, sys, wave
SR=48000; D=47.5; N=int(SR*D); rng=np.random.default_rng(4); L=np.zeros(N); Rr=np.zeros(N)
voice=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',sys.argv[1],'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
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
# ambience
add(filt(noise(17.9),120,520)*env(int(17.9*SR),1.5,.1),0,.045); add(filt(noise(27),90,420)*env(27*SR,1,1),18.1,.07)
w=filt(noise(10),250,800); add(w*(.5+.5*np.sin(2*np.pi*.23*T(10)))*env(len(w),1.5,.4),34,.09)
# clock ticks when the clock matters
for a,b,g in [(0,5.7,.32),(13.7,15.7,.4),(25.2,29.1,.26),(43.95,44.3,.7)]:
    k=a
    while k<b: add(tick(2600 if round(k*2)%2 else 2100),k,g,.15); k+=.5
# score
add(pad([m(38),m(45),m(53),m(57)],6.2,1.5,1.2,700),0,.2)
for i,n in enumerate([74,77,81,77,76,72,69,72]): add(pluck(m(n)),.3+i*.52,.07,-.3+.08*i)
add(pad([m(41),m(48),m(57),m(60)],5.6,.6,.8,1100),5.7,.15)
for i,n in enumerate([72,76,79,84,79,76,72,76,79,84]): add(pluck(m(n),1.2),5.8+i*.5,.075,.3-.06*i)
add(pad([m(38),m(44),m(50)],7.1,.5,.05,600,5),10.9,.24)
for i in range(13): add(boom(55,.45),11+i*.5*(1-.012*i),.1+.014*i)
r=filt(noise(2.6),500,5200)*np.linspace(0,1,int(2.6*SR))**3; add(r,15.25,.22)
add(bell(130.8,6),17.86,.33); add(boom(42,2.2),17.86,.6)
add(pad([m(45),m(52),m(60)],6.2,1,1.2,800),18.4,.12)
for t0,n in [(18.7,76),(19.7,72),(20.55,71),(21.9,69),(23.0,64),(23.9,65),(24.8,64),(26.1,60)]: add(pluck(m(n),2.6),t0,.1,-.1)
add(pad([m(41),m(48),m(56),m(60)],5,1,.4,800),24.6,.14)
rv=filt(noise(1.2),400,4000)*np.linspace(0,1,int(1.2*SR))**3; add(rv,28.2,.16)
for i in range(2): add(bell(130.8,4.5),29.4+i*1.0,.26-.08*i)
add(boom(42,1.6),29.4,.45)
cr=T(.9); add(filt(np.sign(np.sin(2*np.pi*np.cumsum(70+50*np.sin(cr*6)+18*rng.standard_normal(len(cr)))/SR)),350,1900)*env(len(cr),.1,.3),30.35,.05,-.4)
add(pad([m(48),m(55),m(64),m(67),m(72)],3.4,.35,.5,1800),30.9,.2)
for i,n in enumerate([72,76,79,84,88]): add(pluck(m(n),1.6),31.36+i*.2,.09,.05*i)
for k in (34.62,34.84,35.06): add(knock(),k,.95,-.1)
add(pad([m(26),m(33),m(39)],10.4,1.2,.05,420,.9),33.6,.42)
for k in (36.52,39.12): add(boom(38,2.4),k,.5)
for i in range(8): add(boom(46,.35),39.2+i*.6,.26); add(boom(42,.3),39.38+i*.6,.17)
ch=T(3.9); add(filt(sum(np.sin(2*np.pi*f*(1+.02*(ch/3.9)**2)*ch+.4*np.sin(2*np.pi*5*ch+i)) for i,f in enumerate([m(62),m(63),m(68),m(69),m(75)])),300,2600)*(ch/3.9)**2.2*np.clip((3.9-ch)/.02,0,1),40,.07)
for k,g in [(4.3,.12),(5.65,.2),(7.6,.15),(9.3,.15),(10.9,.2),(21.85,.16),(23.65,.18),(42.35,.3)]: add(whoosh(),k-.25,g,rng.uniform(-.4,.4))
# reverb on the bed, duck under the voice
def verb(x): n=int(2.2*SR); ir=rng.standard_normal(n)*np.exp(-np.arange(n)/SR*3.1); ir=filt(ir,150,5200); ir/=np.sqrt((ir**2).sum()); M=len(x)+n; return np.fft.irfft(np.fft.rfft(x,M)*np.fft.rfft(ir,M),M)[:len(x)]
L=.68*(L+.32*verb(L)); Rr=.68*(Rr+.32*verb(Rr))
v=np.zeros(N); v[:min(N,len(voice))]=voice[:N]; v/=np.abs(v).max(); e=np.convolve(np.abs(v),np.ones(4800)/4800,'same'); duck=1-.5*np.clip(e/.07,0,1)
cut=np.ones(N); i=int(43.9*SR); cut[i:]=np.linspace(1,0,int(.05*SR)).tolist()+[0]*(N-i-int(.05*SR)); tk=np.zeros(N); q=tick(2100); tk[int(44.15*SR):int(44.15*SR)+len(q)]=q*.6; eb=(bell(130.8,2.9)*.2+boom(42,2.9)*.3)*env(int(2.9*SR),.004,.9); tk[int(44.55*SR):int(44.55*SR)+len(eb)]+=eb
wet=verb(v)*.05; out=np.stack([L*duck*cut+v*.92+wet+tk,Rr*duck*cut+v*.92+wet+tk],1); out=np.tanh(out*1.05)*.93
with wave.open(sys.argv[2],'wb') as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((np.clip(out,-1,1)*32767).astype('<i2').tobytes())
print('voice/bed rms',round(float(np.sqrt((v**2).mean())),3),round(float(np.sqrt(((L*duck)**2).mean())),3))
