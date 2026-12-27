# brb soundtrack. argv: voice file (or 'none' for the silent-narration preview), output wav
# Builds the soundtrack: narration + synthesized score and effects (no samples, no credits).
import numpy as np, subprocess, sys, wave
SR=48000; D=92.4; N=int(SR*D); rng=np.random.default_rng(4); L=np.zeros(N); Rr=np.zeros(N)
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

def mar(n,t0,g=.13,pan=0): t=T(.9); f=m(n); add((np.sin(2*np.pi*f*t)+.5*np.sin(2*np.pi*f*3.98*t)*np.exp(-t*16)+.12*np.sin(2*np.pi*f*9.2*t)*np.exp(-t*40))*np.exp(-t*6.5)*np.clip(t/.002,0,1),t0,g,pan)
def click(t0,g=.10,p=.2): t=T(.045); add((filt(noise(.045),1800,6500)*.8+np.sin(2*np.pi*310*t)*.4)*np.exp(-t*120),t0,g*rng.uniform(.75,1.2),p)
def typ(t1,n,g=.10): # keys heard just before a bubble appears
    k=t1
    for i in range(n): k-=rng.uniform(.055,.125); click(k,g)
def popb(t0,g=.22,f=520): t=T(.13); add(np.sin(2*np.pi*(f*t+900*t*t))*np.exp(-t*24)*np.clip(t/.002,0,1),t0,g); add(zing(f*2.4,.4),t0+.02,g*.22)
def bub(t0,n,g=.22,f=520): typ(t0-.03,n); popb(t0,g,f)
def birds(a,z,g=.02):
    k=a
    while k<z:
        t=T(.16); f=rng.uniform(2300,3600); add(np.sin(2*np.pi*np.cumsum(f+500*np.sin(2*np.pi*rng.uniform(9,16)*t))/SR)*env(len(t),.02,.08),k,g,rng.uniform(-.8,.8)); k+=rng.uniform(.25,1.3)
def bounce(t0,bars,root=62,g=.11,sp=.24,chords=((0,4,7),(5,9,12),(7,11,14),(0,4,7))):
    for b0 in range(bars):
        c=chords[b0%4]; [mar(root+c[[0,2,1,2,0,2,1,2][i]]+(12 if i%4==3 else 0),t0+(b0*8+i)*sp,g*(1 if i%2==0 else .7),.3*np.sin(i)) for i in range(8)]; add(saw2(m(root-24+c[0]),sp*3.4),t0+b0*8*sp,.17); add(saw2(m(root-24+c[0]),sp*3.4),t0+(b0*8+4)*sp,.14); [add(filt(noise(.05),5000,None)*np.exp(-T(.05)*80),t0+(b0*8+i)*sp,.035,.3) for i in (2,6)]
def saw2(f,d): t=T(d); return (np.sin(2*np.pi*f*t)+.3*np.sin(4*np.pi*f*t))*env(len(t),.01,.08)
def theme(t0,g=.13,sp=.42,tr=0,n=99): [mb(q+tr,t0+x*sp,g,.2*np.sin(i)) for i,(x,q) in enumerate([(0,74),(1,78),(2,81),(3,79),(4,78),(6,74),(7,76),(8,78),(10,71),(11,74),(12,76),(14,74)][:n])]
# A-C: a cheerful town with something wrong
birds(0,12.6); bounce(.1,4,62,.10,.24); bub(4.5,3); [add(filt(noise(.09),400,1500)*env(int(.09*SR),.01,.05),5.0+i*.14,.10) for i in range(13)]
for i in range(7): popb(8.35+i*.14,.13,480+i*40)
typ(8.3,5); bounce(8.6,2,62,.13,.208); add(pad([m(50),m(56),m(62)],5,.8,.8,700),7.0,.13)
# D: the word
add(filt(noise(6.6),90,420)*env(int(6.6*SR),.8,.8),12.6,.10); add(pad([m(38),m(44),m(50)],6.2,.6,.5,520,.7),12.7,.32); [mb(n,13.1+i*1.0,.10) for i,n in enumerate([74,73,69,68,66])]; add(boom(40,2),16.3,.35); [click(17.6+i*.42,.16,0) for i in range(3)]
# E-F: the good day, cut off
birds(18.8,23.1); bounce(18.8,2,64,.14,.225); add(whoosh(.7),18.55,.2); [add(boom(70,.25),18.8+i*.8+.75,.16) for i in range(3)]; bub(19.5,4,.16); bub(23.2,3,.3,420); add(boom(42,2.4),23.35,.5); add(pad([m(43),m(50),m(58)],3.4,.8,.8,650),23.4,.2); mb(74,24.2,.09); mb(70,25.4,.09)
# G: waiting. the same small tune each season, slower and thinner
r=filt(noise(3.3),900,7000)*env(int(3.3*SR),.3,.6); add(r,26.3,.055); theme(26.6,.13,.42,0,6); add(filt(noise(3.2),250,1100)*env(int(3.2*SR),.6,.8),29.2,.05); theme(29.5,.11,.45,-3,5); add(filt(noise(3.2),300,900)*(.5+.5*np.sin(2*np.pi*.4*T(3.2)))*env(int(3.2*SR),.6,.8),32.0,.08); theme(32.3,.09,.5,-5,4); birds(34.9,37.5,.015); theme(35.0,.09,.55,0,4)
warm(26.4,[50,57,62],3.2,.13,700); warm(29.2,[47,54,59],3.2,.13,700); warm(32,[43,50,55],3.2,.13,600); warm(34.8,[45,52,57],3.2,.13,700)
# H: quiet morning ... then someone starts typing
birds(37.6,40.0,.014); [click(40.35+i*.17+rng.uniform(-.03,.03),.15,.1) for i in range(5)]; popb(40.3,.26,620); [click(k,.15,.1) for k in (41.5,41.62,41.8,42.4,42.52,42.66,42.9,43.05,43.2,43.32,43.45)]; add(pad([m(50),m(57)],4.0,1.6,.4,700),40.4,.10); hb=41.2
while hb<43.4: add(boom(48,.3),hb,.26); add(boom(44,.26),hb+.17,.17); hb+=.62
# I-J: she's back
popb(43.6,.34,560); add(zing(m(86),2),43.62,.14); warm(44.6,[50,57,62,66],3.8,.24,1500); magic(44.7,20,.08,1,.04); [add(filt(noise(.3),900,5000)*np.exp(-T(.3)*12),44.7+i*.12,.10) for i in range(4)]; theme(46.0,.14,.26,0,5); warm(48,[55,62,67,71],3,.26,1700); warm(50.6,[50,57,62,66,69,74],4.2,.36,2300); theme(50.6,.17,.3); birds(48,54,.015)
# K: one perfect day
bounce(54.4,4,62,.17,.2); bounce(60.8,1,62,.10,.3); add(boom(60,.3),54.4,.3); [add(boom(70,.25),54.4+i*.8+.75,.16) for i in range(4)]; bub(54.9,3,.17); bub(58.0,4,.2,700); sl=filt(noise(3.0),300,2600)*env(int(3.0*SR),.4,.3); add(sl,57.5,.13); theme(54.6,.12,.25,12); theme(58.4,.12,.25,12); warm(60.4,[50,57,62,66,69],3.6,.28,1700); theme(60.9,.13,.36,0,6)
# L: goodbye
warm(63.6,[47,54,59,62],3.4,.2,1000); warm(66.6,[43,50,55,59],4.2,.2,900); bub(64.3,3,.22,460); typ(66.2,16,.11); popb(66.25,.22,440); typ(68.6,8,.11); popb(68.65,.24,400); [mb(n,64.8+i*.95,.10) for i,n in enumerate([78,76,74,71,69])]; add(boom(40,2.4),70.45,.5); popb(70.6,.12,240)
add(pad([m(43),m(50),m(55),m(58)],5.2,.8,.8,650),70.5,.22); mb(74,71.2,.09); mb(70,72.6,.09); mb(69,73.9,.08)
# M: the wave. nobody typed anything: no clicks, no pop
warm(75.9,[45,52,57,61],2.2,.2,1200); magic(76.0,14,.09,1,.032); warm(77.2,[50,57,62,66,69,74],4.2,.24,1700); theme(78.0,.085,.34); magic(77.3,22,.1,1,.022)
# O: night. now someone is typing to him
[add(np.sin(2*np.pi*4200*T(.05))*env(int(.05*SR),.01,.02)*(1 if i%3 else 0),80.8+i*.085,.012,.6) for i in range(76)]; add(pad([m(38),m(45),m(50)],7.2,1.2,.05,480,.5),80.6,.22); mb(74,80.9,.08); mb(69,81.6,.07); [click(k,.17,0) for k in (81.95,82.1,82.22,82.6,82.75,83.0,83.1,83.26,83.42)]; popb(82.0,.2,420); popb(83.55,.28,380); add(boom(40,1.6),83.6,.45); [click(k,.17,0) for k in (83.9,84.02,84.14,84.3,84.42,84.6,84.72,84.86,84.98,85.08)]; popb(85.15,.3,340); add(boom(36,2.4),85.2,.7); add(pad([m(26),m(32),m(39)],2.3,.3,.04,420,3),85.2,.4)
# P: the chat window
add(pad([m(50),m(57),m(62)],4.9,.5,.8,900),87.4,.15); popb(87.55,.16,300); [click(88.12+i*.0735,.2,0) for i in range(17)]; popb(89.6,.34,620); add(zing(m(90),1.8),89.62,.16); theme(89.8,.11,.2,0,5); [click(k,.13,-.2) for k in (90.5,90.62,90.8,91.1,91.2,91.36,91.5)]
def verb(x): n=int(2.2*SR); ir=rng.standard_normal(n)*np.exp(-np.arange(n)/SR*3.1); ir=filt(ir,150,5200); ir/=np.sqrt((ir**2).sum()); M=len(x)+n; return np.fft.irfft(np.fft.rfft(x,M)*np.fft.rfft(ir,M),M)[:len(x)]
L=.68*(L+.32*verb(L)); Rr=.68*(Rr+.32*verb(Rr))
tt=np.arange(N)/SR; z=np.ones(N); z[(tt>39.75)&(tt<40.2)]=.05; z=np.convolve(z,np.hanning(2400)/np.hanning(2400).sum(),'same'); z*=np.clip((92.35-tt)/.4,0,1)
import os
with wave.open(os.environ['BED'],'wb') as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((np.clip(np.stack([L*z,Rr*z],1)*.7,-1,1)*32767).astype('<i2').tobytes())
print('bed ok',round(N/SR,2))
