# Original fight-music sketches, synthesised here. argv: phonk | epic | metal, output wav
import numpy as np, wave, sys
SR=48000; rng=np.random.default_rng(5); K=sys.argv[1]; T=lambda d:np.arange(int(d*SR))/SR; m=lambda n:440*2**((n-69)/12)
def filt(x,lo=None,hi=None):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR)
    if lo: X/=np.sqrt(1+(lo/np.maximum(f,1))**6)
    if hi: X/=np.sqrt(1+(f/hi)**6)
    return np.fft.irfft(X,len(x))
def nz(d): return rng.standard_normal(int(d*SR))
def saw(f,d,det=(0,)): t=T(d); return sum(2*((f*2**(c/1200)*t+rng.random())%1)-1 for c in det)/len(det)
def adsr(n,a,r): e=np.ones(n); i,j=max(1,int(a*SR)),max(1,int(r*SR)); e[:i]=np.linspace(0,1,i); e[-j:]*=np.linspace(1,0,j); return e
def kick(d=.42,f0=150,f1=44,dr=3): t=T(d); return np.tanh(np.sin(2*np.pi*(f1*t+(f0-f1)*(1-np.exp(-t*32))/32))*np.exp(-t*7)*dr)
def clap(): t=T(.3); return filt(nz(.3),900,7500)*(np.exp(-t*22)+.7*np.exp(-np.abs(t-.012)*300)+.7*np.exp(-np.abs(t-.024)*300))*.5
def snare(): t=T(.32); return np.tanh((filt(nz(.32),700,9000)*np.exp(-t*15)+np.sin(2*np.pi*(190*t+20*np.exp(-t*40)))*np.exp(-t*20))*1.6)*.7
def hat(d=.06): t=T(d); return filt(nz(d),7000)*np.exp(-t*(3.5/d))*.5
def crash(d=2.4): t=T(d); return filt(nz(d),3500)*np.exp(-t*2)*.45
def taiko(p=58,d=1.1): t=T(d); return np.tanh((np.sin(2*np.pi*(p*t+1.6*(1-np.exp(-t*28))))*np.exp(-t*4.6)+filt(nz(d),90,900)*np.exp(-t*20)*1.3)*1.7)
def rise(d): t=T(d)/d; return filt(nz(d),500,9000)*t**3*.6
def sub(d=2.6): t=T(d); return np.tanh(np.sin(2*np.pi*(30*t+22*(1-np.exp(-t*2.2))/2.2*1.6))*np.exp(-t*1.5)*2.4)
def choir(ns,d,a=.12):
    x=sum(saw(m(n),d,(-11,-3,5,12))*(1+.0*n) for n in ns)/len(ns); return (filt(x,420,900)*1.3+filt(x,950,1500)*.9+filt(x,2300,3100)*.6)*adsr(len(x),a,.25)
bpm={'phonk':136,'epic':104,'metal':156}[K]; B=60/bpm; bars=10 if K=='phonk' else 8 if K=='epic' else 12; D=bars*4*B+1.6; N=int(D*SR); L=np.zeros(N); R=np.zeros(N); DR=np.zeros(N)
def add(x,t0,g=1,p=0,bus=None):
    i=int(max(0,t0)*SR); x=x[:max(0,N-i)]
    if bus is not None: bus[i:i+len(x)]+=x*g; return
    L[i:i+len(x)]+=x*g*np.sqrt((1-p)/2)*1.41; R[i:i+len(x)]+=x*g*np.sqrt((1+p)/2)*1.41
KT=[]
if K=='phonk':
    def bell(n,d=.3):
        t=T(d); f=m(n); s=lambda q:np.sign(np.sin(2*np.pi*f*q*t)); return np.tanh(filt(s(1)+s(1.48)*.8,350,5200)*np.exp(-t*9)*1.4)*(1+.25*np.exp(-t*120))
    def b808(n,d,to=None): t=T(d); f=np.full(len(t),m(n)); f=f*(1+1.6*np.exp(-t*45)); f=f if to is None else f*2**(((to-n)/12)*np.clip((t-d*.55)/(d*.3),0,1)); return np.tanh(np.sin(2*np.pi*np.cumsum(f)/SR)*3.6)*adsr(len(t),.002,.05)*.8
    mel=[(0,78),(.75,78),(1.5,81),(2,78),(2.75,76),(3.5,73),(4,78),(4.75,78),(5.5,83),(6,81),(6.5,78),(7,76),(7.5,73)]
    for b in range(0,bars,2):
        t0=b*4*B; quiet=b==0
        for x,n in mel: add(bell(n-(12 if quiet else 0)),t0+x*B,.34 if quiet else .5,.18*np.sin(x*3)); (not quiet) and add(bell(n-12),t0+x*B,.2,-.3)
        if quiet: add(choir([54,61,66],8*B,.8),t0,.22); add(rise(4*B),t0+4*B,.8); [add(clap(),t0+(6+i*.25)*B,.12+.06*i) for i in range(8)]; continue
        if b==4: add(crash(),t0,.5)
        for q in range(8): KT.append(t0+q*B); add(kick(),t0+q*B,.95); add(hat(),t0+(q+.5)*B,.42,.3); add(hat(.03),t0+(q+.25)*B,.2,-.3); add(hat(.03),t0+(q+.75)*B,.2,-.3)
        for q in (1,3,5,7): add(clap(),t0+q*B,.85)
        for x,n,d,to in [(0,30,1.4,None),(1.5,30,.45,None),(2,30,1.4,33),(3.5,28,.45,None),(4,30,1.4,None),(5.5,30,.45,None),(6,26,1.0,None),(7,28,.95,30)]: add(b808(n,d*B,to),t0+x*B,.62,0)
        add(crash(),t0,.4); add(choir([54,61,66] if b%4 else [50,57,62],7.8*B,.05),t0,.13)
    add(sub(),4*2*B,.9)
if K=='epic':
    pr=[(38,[50,57,62,65]),(34,[46,53,58,62]),(41,[53,57,60,65]),(36,[48,55,60,64])]
    for b in range(bars):
        t0=b*4*B; r,ch=pr[b%4]; big=b>=2; up=12 if b>=4 else 0
        for i in range(16):
            n=[r+24,r+24,r+31,r+24,r+27,r+24,r+31,r+36][i%8]; x=saw(m(n+(12 if b>=6 else 0)),B/4*.92,(-9,0,8)); add(filt(x,180,2600+500*b)*adsr(len(x),.004,.04)*np.exp(-T(len(x)/SR)[:len(x)]*4),t0+i*B/4,.30 if i%4 else .44,.3*(-1)**i)
        for q,g in ([(0,1),(1.5,.6),(2,.9),(3,.7),(3.5,.6)] if big else [(0,.8),(2,.6)]): add(taiko(),t0+q*B,g*.95); add(taiko(82,.6),t0+(q+.25)*B,g*.3,.4)
        if big: [add(taiko(120,.35),t0+(3+i/6)*B,.18+.05*i,-.4+.16*i) for i in range(6)]
        br=sum(filt(saw(m(n),4*B*.97,(-14,-4,4,13)),70,700+320*b) for n in (r,r+7,r+12)); add(np.tanh(br*.7)*adsr(len(br),.05,.2),t0,.42 if big else .2)
        if b>=2: add(choir([n+12 for n in ch],4*B*.98,.08),t0,.34)
        if b>=4: ln=[74,77,81,79,77,76,74,72,69,72,77,76,74,76,77,79]; [add(filt(saw(m(ln[(b*4+q)%16]),B*.98,(-10,0,9)),300,3800)*adsr(int(B*.98*SR),.03,.12),t0+q*B,.24,.15) for q in range(4)]
        if b in (2,4,6): add(crash(3),t0,.7); add(sub(),t0,.9)
        if b in (1,3,5): add(rise(2*B),t0+2*B,.8)
    add(taiko(44,2.2),bars*4*B,1.2); add(sub(1.5),bars*4*B,.9)
if K=='metal':
    def gtr(n,d,mute=False):
        x=sum(saw(m(n+k),d,(-7,6)) for k in (0,7,12))/3; e=np.exp(-T(d)*(26 if mute else 1.2)); x=np.tanh(filt(x*e,75,None)*(9 if not mute else 13)); return filt(x,85,4300)*adsr(len(x),.002,.02)*(.8 if mute else 1)
    rf=[(0,28,1),(.5,28,1),(.75,28,1),(1,28,1),(1.5,31,0),(2,28,1),(2.25,28,1),(2.5,28,1),(3,33,0),(3.5,34,0)]
    for b in range(bars):
        t0=b*4*B; half=b in (4,5); tr=[0,0,3,-2][b%4] if b>5 else 0
        if b==0: add(choir([52,59,64,67],4*B,.6),0,.4); add(rise(4*B),0,.9); [add(taiko(),q*B,.5+.12*q) for q in range(4)]; continue
        for x,n,mu in ([(0,28,0),(2,31,0),(3,26,0)] if half else rf):
            d=(2 if x==0 else 1)*B if half else B*(.24 if mu else .5); a=gtr(n+tr,d,mu); add(a,t0+x*B,.36,-.75); add(gtr(n+tr,d,mu),t0+x*B+.011,.36,.75); y=np.tanh(np.sin(2*np.pi*m(n+tr)*T(d))*2.5)*adsr(int(d*SR),.003,.03); add(y,t0+x*B,.4)
        ks=(0,2.5) if half else [i*.25 for i in range(16)] if b%4==3 else (0,.5,.75,1.5,2,2.25,2.5,3.5)
        for q in ks: KT.append(t0+q*B); add(kick(.26,170,50,2.6),t0+q*B,.8)
        for q in ((2,) if half else (1,3)): add(snare(),t0+q*B,1.05)
        [add(hat(.09),t0+q*B*.5,.36,.35) for q in range(8)]
        if b%2: add(crash(),t0,.55,-.3)
        if b>=2: add(choir([52+tr,59+tr,64+tr,67+tr],4*B*.95,.04),t0,.2)
        if b>=6: ld=[76,79,83,81,79,78,76,74,76,83,88,86,83,81,79,78]; [add(np.tanh(filt(saw(m(ld[(b*8+q)%16]+tr),B*.49,(-12,12)),400,5000)*2)*adsr(int(B*.49*SR),.004,.05),t0+q*B*.5,.2,.1) for q in range(8)]
        if b in (4,6): add(sub(),t0,.9)
    add(gtr(28,1.5),bars*4*B,.5); add(crash(),bars*4*B,.6); add(kick(),bars*4*B,1)
if KT:  # music breathes around the kick
    g=np.ones(N); e=1-.45*np.exp(-T(.22)*16)
    for k in KT: i=int(k*SR); n=min(len(e),N-i); g[i:i+n]=np.minimum(g[i:i+n],e[:n])
    L*=.55+.45*g; R*=.55+.45*g
ir=rng.standard_normal((2,int(1.5*SR)))*np.exp(-T(1.5)*(5 if K=='phonk' else 3)); ir/=np.sqrt((ir**2).sum(1,keepdims=True)); M=N+ir.shape[1]
S=[]
for x,h in ((L,ir[0]),(R,ir[1])): w=np.fft.irfft(np.fft.rfft(filt(x,220),M)*np.fft.rfft(h,M),M)[:N]; S.append(x+w*{'phonk':.08,'epic':.2,'metal':.09}[K])
o=np.stack(S,1); o=np.tanh(o/np.percentile(np.abs(o),99.3)*.95)*np.clip((D-np.arange(N)/SR)/.8,0,1)[:,None]*.93
w=wave.open(sys.argv[2],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((o*32767).astype('<i2').tobytes()); print(K,round(D,1),'s',bpm,'bpm')
