# Level One soundtrack. argv: voice file (or 'none' for the silent-narration preview), output wav
# Builds the soundtrack: narration + synthesized score and effects (no samples, no credits).
import numpy as np, subprocess, sys, wave
SR=48000; D=97.2; N=int(SR*D); rng=np.random.default_rng(4); L=np.zeros(N); Rr=np.zeros(N)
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
Z=41.1
def song(name): pass
# rain bed: soft at home, frozen while he powers up, gone after the victory, back for the ending
rain=filt(noise(92.5),900,7000)*.55+filt(noise(92.5),200,900)*.3; tt=np.arange(len(rain))/SR; e=np.ones(len(rain))
for a,b0,g in [(5.4,13,.5),(22.3,27.7,.45),(39.7,41.9,.12),(53.1,57.5,.4),(57.5,65,.14),(68.6,71,.3),(71,80.6,0),(80.6,86.6,.45)]: e[(tt>a)&(tt<b0)]=g
e=np.convolve(e,np.ones(9600)/9600,'same'); add(rain*e*env(len(rain),.3,.05),0,.055)
# 0 city
for i in range(12): add(saw(m([38,38,41,36][i//3%4]-12),.44,420),i*.46,.24); add(hat(),.23+i*.46,.05,.3)
add(pad([m(50),m(57),m(62),m(65)],5.8,.5,.6,1300),0,.2)
for i,n in enumerate([74,81,77,84,81,86,81,77]): add(pluck(m(n),1.2),.5+i*.6,.06,(-1)**i*.4)
# 5.4 home + shoes
add(pad([m(43),m(50),m(58)],7.8,.8,.8,700),5.3,.14)
for t0,n in [(5.6,74),(6.6,70),(7.7,69),(8.9,67),(10.1,65),(11.2,62),(12.2,65)]: add(pluck(m(n),3),t0,.13,-.1)
for i in range(8): add(zing(1900+rng.random()*500,.25),5.8+i*.9,.035,.4)
# 13 push: impact at 14.15
add(pad([m(38),m(45),m(53)],9.4,.6,.8,620),13,.2); add(whoosh(.5),13.8,.32); add(boom(46,1.5),14.13,.85); add(filt(noise(1.0),300,3500)*np.exp(-T(1.0)*5),16.4,.34)
for i,n in enumerate([62,65,69,74,77]): add(pluck(m(n),2.2),19.7+i*.5,.10,.05)
# 22.3 tremble: silence, three distant footsteps
for k,g in [(22.65,.7),(23.45,.85),(24.25,1.0)]: add(boom(30,1.5),k,g); add(filt(noise(.8),30,160)*np.exp(-T(.8)*5),k,.9); [add(zing(1500+rng.random()*1200,.3),k+.05+j*.05,.02,rng.uniform(-.6,.6)) for j in range(5)]
# 24.9 dark: electric buzz dying, held breath, eyes
t=T(1.0); add(filt(np.sign(np.sin(2*np.pi*60*t))*(rng.random(len(t))>.35),100,1800)*env(len(t),.02,.3),24.9,.06)
add(pad([m(26),m(32)],2.9,.6,.2,300,1.1),24.9,.4); hbt=[25.1,25.75,26.0+.35]
for k in hbt: add(boom(46,.35),k,.45); add(boom(42,.3),k+.18,.3)
add(boom(28,2.2),26.42,1.3); t=T(1.6); add(filt(sum(np.sin(2*np.pi*f*t+i) for i,f in enumerate([m(74),m(75),m(80)])),300,4000)*np.clip(t/.01,0,1)*np.exp(-t*1.6),26.42,.09)
# 27.7 giant + run
add(filt(noise(12),25,130)*env(int(12*SR),.4,.4),27.7,.9)
for k,g in [(27.9,1),(29.3,.8),(30.6,1),(31.6,.7),(32.4,.7),(33.2,.7),(34.2,.8),(35.4,.8),(36.6,.9)]: add(boom(34,1.6),k,g)
t=T(2.6); add(filt(sum(((f*(1-.12*t/2.6)*t)%1)*2-1 for f in (55,58.5,82)),60,900)*env(len(t),.25,1.0),29.6,.26)
for i in range(12): add(saw(m(26+[0,0,1,0][i%4]),.4,360),27.8+i*.5,.3); add(kick(),27.8+i*.5,.35)
# 33.9 alone: the music thins to a heartbeat and a rising tone
i=0; k=34.0
while k<37.3: add(boom(46,.35),k,.5); add(boom(42,.3),k+.18,.33); k+=.72-.04*i; i+=1
rs=np.linspace(0,1,int(3.4*SR)); add(filt(noise(3.4),400,5000)*rs**3,34.2,.3); add(filt(sum(np.sin(2*np.pi*f*(1+.12*rs)*T(3.4)) for f in (m(50),m(51),m(57))),200,2500)*rs**2,34.2,.05)
# 37.72 hit, then nothing
add(whoosh(.6),37.25,.5); add(boom(40,2.0),37.72,1.3); add(filt(noise(1.4),80,2600)*np.exp(-T(1.4)*3),37.72,.65); t=T(3.6); add(np.sin(2*np.pi*3100*t)*np.exp(-t*1.0),37.8,.028)
for k in (41.15,41.57): add(boom(46,.4),k,.75); add(boom(42,.35),k+.17,.5)
# 41.9 he stands
add(pad([m(38),m(45),m(53),m(57)],3.8,1.2,.4,800),41.9,.18)
for i in range(4): add(boom(46,.35),42.2+i*.8,.35); add(boom(42,.3),42.38+i*.8,.22)
for i,n in enumerate([62,65,69,74]): add(pluck(m(n),2.4),43.2+i*.55,.10,.05)
# 45.5 screen
for i,n in enumerate([81,88,93]): add(zing(m(n)),45.95+i*.07,.14)
add(pad([m(50),m(57),m(64),m(69)],4.6,.5,.2,1500),45.6,.16)
# 49.9 montage: six rising hits, counter racing
for i in range(6):
    k=49.9+i*.533; add(boom(44,.7),k,.55+.07*i); add(filt(noise(.25),1500,9000)*np.exp(-T(.25)*16),k,.22); add(sum(saw(m(n+[0,2,3,5,7,9][i]),.5,1000+350*i,.01,.12) for n in (50,57,62))/3,k,.32)
k=49.95; g=.12
while k<52.9: add(tick(3000+300*(k-49.9)),k,.10,.2); k+=g; g=max(.032,g*.965)
add(zing(m(93),2.6),52.9,.3); add(zing(m(98),2.6),52.95,.22); add(boom(40,1.4),52.9,.7)
# 53.1 the offer: almost silent, waiting
add(pad([m(50),m(57)],4.2,.4,.1,600),53.3,.09); k=54.0; g=.8
while k<57.2: add(boom(46,.35),k,.42); add(boom(42,.3),k+.18,.28); k+=g; g*=.9
rs=np.linspace(0,1,int(1.5*SR)); add(filt(noise(1.5),500,7000)*rs**3,55.98,.4); add(zing(m(98)),56.75,.2)
# 57.5 power up to 65
add(boom(38,2.6),57.53,1.1)
for i in range(15): b0=57.55+i*.5; add(kick(),b0,.72); add(snare(),b0+.25,.10+.015*i) if i%2 else None; [add(hat(),b0+k*.125,.05+.003*i,.3) for k in range(4)]; add(saw(m([38,38,38,41,41,43,45,45,48,48,50,50,50,50,50][i]-12),.46,700+75*i),b0,.33)
for i,(t0,ns) in enumerate([(57.5,[50,57,62,65]),(59.9,[53,60,65,69]),(62.1,[55,62,67,71]),(63.52,[57,62,66,69,74,81])]): add(sum(saw(m(n),2.3 if i<3 else 1.8,1500+500*i,.02,.25) for n in ns)/len(ns),t0,.42)
for i in range(58): add(pluck(m([62,65,69,74,77,81,86,89][i%8]+(12 if i>38 else 0)),.5),57.6+i*.127,.045+.001*i,(-1)**i*.4)
for i in range(30): add(filt(noise(.09),1200,9000)*np.exp(-T(.09)*45),57.6+rng.random()*7,.18*rng.random()+.05,rng.uniform(-.7,.7))
add(boom(40,2.4),63.52,1.2); add(filt(noise(1.2),200,6000)*np.exp(-T(1.2)*4),63.52,.4)
# 65 one finger, 68.2 shatter
add(whoosh(1.1),65.0,.5); add(zing(m(86),2.2),66.5,.4); add(boom(36,1),66.5,.6)
rs=np.linspace(0,1,int(1.0*SR)); add(filt(noise(1.0),200,3000)*rs**4,67.1,.3)
add(boom(34,3.2),68.2,1.5); add(filt(noise(2.6),40,3000)*np.exp(-T(2.6)*2),68.2,.9)
for i in range(28): add(filt(noise(.16),80,900)*np.exp(-T(.16)*26),68.5+rng.random()*2,.5*rng.random(),rng.uniform(-.8,.8))
# 71 the reward: warm, wide, finally major
add(pad([m(38),m(50),m(57),m(62),m(66)],4.6,1.0,1.0,1500),70.9,.26); add(pad([m(43),m(50),m(59),m(62),m(67)],3.6,.7,.8,1700),75.0,.26); add(pad([m(45),m(57),m(61),m(64),m(69)],2.8,.6,1.0,1700),78.2,.24)
for t0,n in [(71.3,74),(71.9,78),(72.5,81),(73.3,86),(74.1,85),(74.7,81),(75.3,79),(75.9,83)]: add(pluck(m(n),2.8),t0,.12,.1)
for i in range(9): add(zing(m([86,90,93,98][i%4]),.9),71.4+i*.42,.03,rng.uniform(-.6,.6))
for i,n in enumerate([81,86,90]): add(zing(m(n)),75.4+i*.07,.13)
add(boom(44,1.4),76.76,.5); [add(zing(m(n),2.6),76.76+i*.05,.16) for i,n in enumerate([86,90,93,98,102])]
for t0,n in [(77.4,83),(78.0,86),(78.7,85),(79.3,81),(79.9,86)]: add(pluck(m(n),2.6),t0,.12)
# 80.6 Blaze: back into the minor
add(pad([m(38),m(45),m(52),m(57)],6.2,.7,.6,900),80.6,.22)
for t0,n in [(80.9,62),(82.0,65),(83.0,64),(84.0,69),(85.0,74),(86.0,72)]: add(pluck(m(n),2.6),t0,.11,.05)
for i in range(3): add(zing(m(70)*(1 if i%2 else .94),.5),86.75+i*.24,.2)
add(pad([m(26),m(32),m(39),m(44)],5.8,.3,.05,480,4),86.7,.42); add(boom(32,3),89.68,1.2)
t=T(3.8); add(filt(sum(np.sin(2*np.pi*f*(1+.05*(t/3.8)**2)*t+i) for i,f in enumerate([m(62),m(63),m(68),m(69),m(75)])),300,3000)*(t/3.8)**2*np.clip((3.8-t)/.02,0,1),88.6,.12)
for i in range(4): add(boom(46,.35),90.0+i*.56,.4)
for k,g in [(5.4,.2),(13.0,.15),(27.7,.2),(45.4,.16),(80.6,.12),(86.5,.2)]: add(whoosh(),k-.2,g,rng.uniform(-.4,.4))
def verb(x): n=int(2.2*SR); ir=rng.standard_normal(n)*np.exp(-np.arange(n)/SR*3.1); ir=filt(ir,150,5200); ir/=np.sqrt((ir**2).sum()); M=len(x)+n; return np.fft.irfft(np.fft.rfft(x,M)*np.fft.rfft(ir,M),M)[:len(x)]
L=.68*(L+.32*verb(L)); Rr=.68*(Rr+.32*verb(Rr))
v=np.zeros(N); v[:min(N,len(voice))]=voice[:N]; pk=np.abs(v).max(); v=v/pk if pk else v; e=np.convolve(np.abs(v),np.ones(4800)/4800,'same'); duck=1-.5*np.clip(e/.07,0,1); 
cut=np.ones(N); i=int(92.4*SR); k=int(.05*SR); cut[i:]=0; cut[i:i+k]=np.linspace(1,0,k); tk=np.zeros(N); q=tick(2100);  
# quest screen, then a countdown into a blackout
def put(x,t,g):
    k=int(t*SR); x=x[:max(0,N-k)]; tk[k:k+len(x)]+=x*g
rn=(filt(noise(3.3),900,7000)*.55+filt(noise(3.3),200,900)*.3)*env(int(3.3*SR),.25,.05); put(rn,51.4+Z,.04)
for i,n in enumerate([81,88,93]): put(zing(m(n),2.0),51.68+Z+i*.07,.18)
put(boom(42,2),51.68+Z,.5); put(pad([m(26),m(32),m(39)],3.0,.3,.04,480,4),51.7+Z,.45)
for i,t0 in enumerate([52.35+Z,53.15+Z,53.95+Z]): put(tick(1500),t0,1.0); put(zing(m(93-i),.5),t0,.22); put(boom(50,.8),t0,.45+.15*i)
def down(d): t=T(d); return filt(((np.cumsum(260*np.exp(-t*3.2)+28)/SR)%1)*2-1,40,900)*env(len(t),.01,d*.6)
for t0,g in [(53.15+Z,.3),(53.95+Z,.38)]: put(down(.8),t0,g); put(filt(noise(.3),2500,9000)*np.exp(-T(.3)*14)*(rng.random(int(.3*SR))>.5),t0,.18)
hb=52.0+Z; gp=.56
while hb<54.55+Z: put(boom(46,.32),hb,.42); put(boom(42,.28),hb+gp*.3,.28); hb+=gp; gp*=.88
rs=np.linspace(0,1,int(1.5*SR)); put(filt(noise(1.5),400,6000)*rs**3,53.1+Z,.22)
put(boom(30,.8),54.74+Z,1.5); put(filt(noise(.75),60,2400)*np.exp(-T(.75)*4),54.74+Z,.55); t=T(.75); put(filt(sum(np.sin(2*np.pi*f*t*(1-.06*t)+i) for i,f in enumerate([m(74),m(75),m(80),m(81),m(87)])),400,5000)*np.clip(t/.01,0,1),54.74+Z,.10)
tt=np.arange(N)/SR; tk*=np.where(tt>55.48+Z,np.clip((55.51+Z-tt)/.03,0,1),1); tk*=np.where((tt>54.6+Z)&(tt<54.73+Z),.08,1)
wet=verb(v)*.05 if pk else 0; out=np.tanh(np.stack([L*duck*cut+v*.92+wet+tk,Rr*duck*cut+v*.92+wet+tk],1)*1.05)*.93
with wave.open(sys.argv[2],'wb') as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((np.clip(out,-1,1)*32767).astype('<i2').tobytes())
print('ok',round(N/SR,2))
