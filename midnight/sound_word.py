# The Missing Word soundtrack. argv: voice file (or 'none' for the silent-narration preview), output wav
# Builds the soundtrack: narration + synthesized score and effects (no samples, no credits).
import numpy as np, subprocess, sys, wave
SR=48000; D=117.6; N=int(SR*D); rng=np.random.default_rng(4); L=np.zeros(N); Rr=np.zeros(N)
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

# music box in D major / B minor; the tune loses its last note until his brother is found
def mb(n,t0,g=.13,pan=0): t=T(2.6); f=m(n); x=(np.sin(2*np.pi*f*t)+.42*np.sin(2*np.pi*f*2.005*t)*np.exp(-t*2)+.22*np.sin(2*np.pi*f*5.02*t)*np.exp(-t*7))*np.exp(-t*2.1)*np.clip(t/.002,0,1); add(x,t0,g,pan)
TUNE=[(0,78),(.5,81),(1,86),(1.5,85),(2,81),(3,83),(3.5,81),(4,78),(4.5,76),(5,78),(6,74)]
def tune(t0,k=1,sp=1,g=.12,drop=0,tr=0): [mb(n+tr,t0+x*sp,g*k,.25*np.sin(i)) for i,(x,n) in enumerate(TUNE[:len(TUNE)-drop])]
def warm(t0,ns,d,g=.17,b=900): add(pad([m(n) for n in ns],d,.9,1.1,b),t0,g)
def waves(t0,d,g=.07):
    x=filt(noise(d),120,1500); t=T(d); add(x*(.35+.65*np.sin(np.pi*((t*.17)%1))**2)*env(len(t),.8,.8),t0,g,.2)
def magic(t0,n=14,sp=.09,up=1,g=.035):
    for i in range(n): add(zing(m([86,88,90,93,95,98,100,102][(i if up else n-i)%8]),.8),t0+i*sp,g,rng.uniform(-.6,.6))
def zing(f,d=1.4): t=T(d); return sum(np.sin(2*np.pi*f*r*t)*np.exp(-t*(2.5+r)) for r in (1,2.01,3.02))*np.clip(t/.002,0,1)/3
def gull(t0,p): t=T(.5); add(np.sin(2*np.pi*np.cumsum(1150+350*np.sin(np.pi*t/.5)+60*np.sin(2*np.pi*9*t))/SR)*env(len(t),.05,.25),t0,.018,p)
waves(0,21.6,.085); [gull(a,p) for a,p in [(1.4,-.5),(2.1,.4),(6.8,.6),(8.0,-.4)]]
tune(.6,1,.86); warm(.2,[50,57,62,66],6.5); warm(6,[47,54,59,62],5.5); tune(6.6,.8,.8,.11,3)
warm(11,[43,50,55,59],5); magic(10.7,18,.12); add(whoosh(.6),10.2,.12)
warm(15.4,[47,54,59,62],6.6,.16); magic(16.2,34,.13,0,.04); [mb(n,16+i*.95,.08) for i,n in enumerate([83,81,78,76,74,71])]
warm(21.4,[43,50,58],4.2,.14); magic(22.9,12,.09,0); mb(74,22.2,.1); mb(70,23.9,.1)
waves(25,4.4,.07); magic(26.9,14,.1,0); warm(25,[45,52,57,60],4.6,.14); mb(76,25.6,.1); mb(72,27.6,.1)
# dinner: a clock, cutlery, and the tune missing its last notes
k=29.4
while k<51.2: add(tick(1500 if int((k-29.4)*1+.01)%2 else 1250),k,.16,-.4); k+=1.0
for c in (30.3,32.9,35.8,37.4,39.1,44.6): add(zing(2900+rng.random()*900,.35),c,.03,rng.uniform(-.5,.5))
warm(29.4,[47,54,59],6.2,.13,650); tune(30,.8,.95,.1,3); warm(35.2,[43,50,55,58],5.5,.13,650); tune(35.9,.7,.95,.09,4,-3); warm(40.2,[47,54,59],6.2,.12,600); mb(83,40.9,.09); mb(81,41.5,.09); mb(78,42.2,.09); mb(74,44.4,.08); mb(73,45.4,.08)
add(pad([m(35),m(42),m(43)],4.6,.8,.05,500,2),46.7,.24); rs=np.linspace(0,1,int(1.2*SR)); add(filt(noise(1.2),300,5000)*rs**3,50.0,.14)
# 51.25 - 54.15: total silence (cut below)
add(pad([m(35),m(41)],2.4,.4,.8,380),54.2,.22)
# night
add(filt(noise(24),60,320)*env(24*SR,1,1.5),56.4,.10); add(pad([m(35),m(42),m(47)],8.6,1.2,.6,420,.7),56.5,.28)
for i in range(9): add(filt(noise(.12),70,420)*np.exp(-T(.12)*38),56.9+i*.52,.35)
def sob(t0,g,f0=330):
    for j,(o,d) in enumerate([(0,.34),(.42,.2),(.66,.2),(1.0,.5)]):
        t=T(d); f=f0*(1.12-.28*t/d)*(1+.02*np.sin(2*np.pi*6.5*t)); p=np.cumsum(f)/SR; x=sum(np.sin(2*np.pi*k*p)*a for k,a in [(1,1),(2,.55),(3,.3),(4,.12)]); add(filt(x*env(len(t),.05,d*.6)+.35*noise(d)[:len(t)]*env(len(t),.03,d*.7),160,g[1]),t0+o,g[0],.1)
for a in (58.0,60.4,62.6): sob(a,(.03,620))
t=T(1.6); add(filt(np.sign(np.sin(2*np.pi*np.cumsum(62+34*np.sin(t*4)+16*rng.standard_normal(len(t)))/SR)),320,1700)*env(len(t),.15,.5),62.6,.04,-.2)
for a in (64.9,67.1): sob(a,(.03,1500))
add(pad([m(38),m(45),m(50)],5,.8,.8,520),64.4,.2)
# the hand, then the truth
add(pad([m(47),m(54),m(59),m(62)],5,1.2,.8,800),69.2,.2); magic(69.9,16,.09,1,.03); mb(78,70.2,.12); mb(81,71.3,.12); mb(86,72.4,.12)
warm(73.3,[43,50,55,59],3.8,.2,1000); warm(76.4,[45,52,57,61],4.4,.22,1300); magic(75.6,30,.09,1,.035); tune(75.4,1,.8,.12,2)
# he was there all along: the whole tune, at last
warm(80.3,[50,57,62,66,69],3.6,.28,1700); warm(83.3,[47,54,59,62,66],3.0,.28,1700); warm(85.7,[43,50,55,59,62],3.2,.28,1700); tune(80.5,1.25,1.0,.14); [add(boom(50,1),a,.4) for a in (80.4,83.0,85.4)]; [add(filt(noise(.5),1500,9000)*np.exp(-T(.5)*9),a,.12) for a in (80.4,83.0,85.4)]
waves(82.9,2.6,.05); waves(88.2,9,.09); [gull(a,p) for a,p in [(89.2,.5),(95.3,-.5)]]
warm(88.3,[45,52,57,61,64],4.0,.22,1300); magic(91.0,16,.1,1,.04); warm(92.2,[50,57,62,66,69,74],5.4,.36,2300); tune(92.3,1.35,.72,.15,0); tune(92.3,.7,.72,.12,0,-12); add(boom(48,1.4),92.3,.35)
# birthday: bright, then the bottom drops out
warm(97,[50,57,62,66],3.6,.22,1500); [mb(n,97.1+i*.3,.12) for i,n in enumerate([74,78,81,86,85,81,83,86,90,86])]; add(filt(noise(.7),300,2600)*np.sin(np.pi*np.linspace(0,1,int(.7*SR))),99.95,.3)
magic(100.7,14,.11,1,.035); add(pad([m(35),m(42),m(47)],6.4,.8,.8,500,.6),100.6,.3); add(boom(40,2),102.4,.45); magic(103,20,.13,0,.035)
for i,n in enumerate([86,85,81,78]): mb(n,102.8+i*1.0,.12)
add(pad([m(35),m(42),m(47),m(50)],5.4,.6,1.6,620),106.4,.24); mb(74,107.0,.12); mb(73,108.4,.12); mb(71,110.0,.13)
k=108.6
while k<111.3: add(tick(1300),k,.2,-.4); k+=1.0
# follow: the town takes these letters too
waves(111.6,5.9,.09); warm(111.7,[47,54,59,62],5.6,.2,1000); magic(111.8,16,.07,1,.035); [mb(n,111.9+i*.36,.12) for i,n in enumerate([78,81,86,85,81])]; magic(114.6,20,.13,0,.035); mb(78,114.8,.11); mb(76,115.6,.10); mb(74,116.5,.08)
def verb(x): n=int(2.2*SR); ir=rng.standard_normal(n)*np.exp(-np.arange(n)/SR*3.1); ir=filt(ir,150,5200); ir/=np.sqrt((ir**2).sum()); M=len(x)+n; return np.fft.irfft(np.fft.rfft(x,M)*np.fft.rfft(ir,M),M)[:len(x)]
L=.68*(L+.32*verb(L)); Rr=.68*(Rr+.32*verb(Rr))
v=np.zeros(N); v[:min(N,len(voice))]=voice[:N]; v/=np.abs(v).max(); e=np.convolve(np.abs(v),np.ones(4800)/4800,'same'); duck=1-.45*np.clip(e/.07,0,1)
import os
if os.environ.get('BED'):
    with wave.open(os.environ['BED'],'wb') as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((np.clip(np.stack([L,Rr],1)*.7,-1,1)*32767).astype('<i2').tobytes())
tt=np.arange(N)/SR; q=np.ones(N); q[(tt>51.25)&(tt<54.15)]=0; q=np.convolve(q,np.ones(480)/480,'same'); q*=np.clip((117.5-tt)/.5,0,1); wet=verb(v)*.05
out=np.tanh(np.stack([L*duck+v*.92+wet,Rr*duck+v*.92+wet],1)*q[:,None]*1.05)*.93
with wave.open(sys.argv[2],'wb') as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((np.clip(out,-1,1)*32767).astype('<i2').tobytes())
print('ok',round(N/SR,2))
