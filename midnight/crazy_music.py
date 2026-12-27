# Wilder fight music and battle effects, all synthesised here. argv: funk | hard | style | sfx, output wav
import sys, re
src=open('fight_music.py').read(); exec(src[:src.index("bpm={'phonk'")])
B=60/{'funk':132,'hard':150,'style':156,'sfx':60}[K]; BAR=4*B; bars={'funk':12,'hard':14,'style':14,'sfx':0}[K]; D=bars*BAR+1.4 if bars else 25.5; N=int(D*SR); L=np.zeros(N); R=np.zeros(N); KT=[]
def add(x,t0,g=1,p=0):
    i=int(max(0,t0)*SR); x=x[:max(0,N-i)]; L[i:i+len(x)]+=x*g*np.sqrt((1-p)/2)*1.41; R[i:i+len(x)]+=x*g*np.sqrt((1+p)/2)*1.41
def sweep(f0,f1,d,shape=1): t=T(d)/d; return np.sin(2*np.pi*np.cumsum(f0*(f1/f0)**(t**shape))/SR)
def crush(x,s=6): return np.repeat(x[::s],s)[:len(x)]
def scream(n,d,wob=9): t=T(d); f=m(n)*(1+.035*np.sin(2*np.pi*wob*t))*(1+.5*np.exp(-t*30)); p=np.cumsum(f)/SR; x=np.sin(2*np.pi*p+3.4*np.sin(2*np.pi*p*2.01)*np.exp(-t*2)); return np.tanh(filt(x,300,6500)*3.2)*adsr(len(t),.004,.03)
def voc(n,d,v='eh'): f=saw(m(n),d,(-6,7)); a,b=((520,680),(1750,2050)) if v=='eh' else ((320,440),(760,900)); return np.tanh((filt(f,*a)*2+filt(f,*b)*1.8+filt(f,2700,3200))*2.2)*adsr(len(f),.006,.06)
def roar(d,p=48): t=T(d); f=p*(1.25-.4*t/d)*(1+.05*np.sin(2*np.pi*27*t)); s=2*((np.cumsum(f)/SR)%1)-1; n=nz(d)*(.6+.4*np.sin(2*np.pi*27*t)); return np.tanh((filt(s,60,900)*1.6+filt(s*n,250,1700)*1.5+filt(n,500,2600)*.35)*2.4)*adsr(len(t),.12,d*.45)
def siren(d): t=T(d); return np.tanh(np.sin(2*np.pi*np.cumsum(700+420*np.sin(2*np.pi*1.6*t))/SR)*2)*.6
def boom(d=3): t=T(d); return np.tanh((np.sin(2*np.pi*(27*t+60*(1-np.exp(-t*9))/9))*np.exp(-t*1.5)*1.6+filt(nz(d),40,420)*np.exp(-t*4))*2.2)
def hk(n=29,d=.36,dr=7): t=T(d); f=m(n); x=np.sin(2*np.pi*(f*t+(420-f)*(1-np.exp(-t*42))/42)); return filt(np.tanh(np.tanh(x*dr)*np.exp(-t*4.4)*2.2),32,6000)*adsr(len(t),.001,.03)
def crk(d=.5): t=T(d); return filt(nz(d)*(rng.random(len(t))<.02+.5*np.exp(-t*18)),900)*np.exp(-t*7)
def gate(a,b): i,j=int(a*SR),int(b*SR); f=int(.006*SR); 
def stop(a,b):  # tape stop: slows the audio to nothing, then silence until b
    i,j=int(a*SR),int(b*SR)
    for S in (L,R):
        x=S[i:j].copy(); n=len(x); u=np.linspace(0,1,n); pos=np.cumsum((1-u)**1.4); pos=np.minimum(pos,n-1); S[i:j]=np.interp(pos,np.arange(n),x)*(1-u)**.5
if K=='funk':
    st=[0,3,6,10,13]; mel=[78,78,81,78,76]; bl=[30,30,33,28,31]
    for b in range(bars):
        t0=b*BAR; up=5 if b>=9 else 0
        if b==0: add(roar(BAR,60),0,.5); [add(voc(66,.16),q*B/2,.4+.05*q) for q in range(8)]; add(rise(BAR),0,.9); continue
        if b in (5,): [add(clap(),t0+i*B/ (2 if i<4 else 4),.3+.05*i) for i in range(12)]; add(sweep(200,3200,BAR)*np.linspace(0,1,int(BAR*SR)),t0,.22); add(voc(66,1.2,'oh'),t0,.4); continue
        for i,q in enumerate(st):
            s=t0+q*B/4; KT.append(s); add(hk(bl[i]+up,.3,5),s,.8); add(scream(mel[i]+up+(12 if b%4==3 and i>2 else 0),.2),s,.38,.25*(-1)**i); add(voc(66+up,.13),s+B/8,.24,-.3*(-1)**i)
        for q in (3,6,11,14): add(clap(),t0+q*B/4,.75)
        for q in range(16): add(hat(.035),t0+q*B/4,.28 if q%4 else .45,.3*(-1)**q)
        if b in (1,6,9): add(boom(),t0,.8); add(crash(),t0,.6)
        if b>=6: [add(crush(scream(90+up,.09,0),9),t0+(q+.5)*B/2,.12,.5*(-1)**q) for q in range(8)]
    stop(5*BAR-B,5*BAR); stop(9*BAR-B*.75,9*BAR)
if K=='hard':
    def bell(n,d=.24): t=T(d); f=m(n); s=lambda q:np.sign(np.sin(2*np.pi*f*q*t)); return np.tanh(filt(s(1)+s(1.483)*.9,300,6500)*np.exp(-t*10)*2.6)
    r1=[78,78,85,78,84,78,81,83,78,78,85,78,88,85,84,81]; r2=[78,81,85,90,88,85,84,81,78,81,85,90,93,90,88,85]
    for b in range(bars):
        t0=b*BAR
        if b<2: [add(bell(n-12),t0+i*B/4,.3+.12*b,.4*np.sin(i)) for i,n in enumerate(r1)]; add(siren(BAR),t0,.13); (b==1) and (add(rise(BAR),t0,1), [add(snare(),t0+i*B/4*(1 if i<8 else 1),.12+.04*i) for i in range(16)]); continue
        if b==7: add(roar(BAR*.8,52),t0,.8); add(boom(),t0,.8); [add(bell(n-24,.5),t0+i*B,.4) for i,n in enumerate((78,85,84,81))]; add(rise(BAR),t0,.9); continue
        up=3 if b>=11 else 0; rr=r2 if b>=8 else r1
        for q in range(4): KT.append(t0+q*B); add(hk(30+up,.34,11),t0+q*B,1.0)
        for q,n in [(0,30),(.75,30),(1.5,33),(2,30),(2.75,28),(3.5,31)]: d=.45*B; x=np.tanh(np.sin(2*np.pi*m(n+up)*T(d))*8+.3*saw(m(n+up),d)); add(x*adsr(len(x),.003,.03),t0+q*B,.42)
        for i,n in enumerate(rr): add(bell(n+up),t0+i*B/4,.42,.35*np.sin(i*1.7)); (b>=8) and add(crush(bell(n+up+12,.12),8),t0+i*B/4,.13,-.4)
        for q in (1,3): add(snare(),t0+q*B,.95); add(clap(),t0+q*B,.7)
        [add(hat(.05 if q%2 else .03),t0+q*B/4,.4 if q%4==2 else .22,.3) for q in range(16)]
        if b%2==1: [add(snare(),t0+(3+i/6)*B,.22+.08*i,.3) for i in range(6)]
        if b in (2,8,11): add(boom(),t0,.7); add(crash(),t0,.6)
        add(choir([54+up,61+up,66+up,69+up],BAR*.95,.02),t0,.2)
    stop(7*BAR-B,7*BAR); stop(11*BAR-B*.6,11*BAR)
if K=='style':
    ml=[76,76,79,83,81,79,78,74, 76,76,79,83,86,83,81,78, 76,79,83,88,86,83,81,79, 78,81,83,86,83,81,78,74]; ch=[28,24,31,26]
    for b in range(bars):
        t0=b*BAR; r=ch[b%4]+12
        if b<2 or b==8: 
            for q in range(8): n=ml[(b*8+q)%32]; x=saw(m(n),B*.5,(-14,-5,5,14)); add(filt(x,250,1800+1500*(b%2)+q*250)*adsr(len(x),.004,.08),t0+q*B/2,.4,.2*(-1)**q)
            add(choir([r+24,r+31,r+36],BAR,.2),t0,.3); (b!=0) and (add(rise(BAR),t0,1), [add(clap(),t0+i*B/(2 if i<4 else 4),.2+.05*i) for i in range(12)]); (b==0) and add(roar(2.2,44),0,.5); continue
        for q in range(4):
            s=t0+q*B; KT.append(s); add(hk(r-12,.38,13),s,1.05)
            for h in (.5,.75): x=np.tanh(saw(m(r),B*.22,(-9,9))*5); add(filt(x,60,1700)*adsr(len(x),.003,.02),s+h*B,.46)
        for q in range(8):
            n=ml[(b*8+q)%32]
            if b%4<2 or b>=9: x=np.tanh(saw(m(n),B*.48,(-16,-6,6,16))*1.7); add(filt(x,300,8000)*adsr(len(x),.004,.05),t0+q*B/2,.40,.2*(-1)**q); add(filt(saw(m(n+12),B*.48,(-10,10)),900,9000)*adsr(len(x),.004,.05),t0+q*B/2,.14,-.2*(-1)**q)
            else: add(scream(n+(12 if q%3==2 else 0),B*.42,6+q),t0+q*B/2,.36,.3*(-1)**q)
        add(choir([r+12,r+19,r+24,r+28 if b%4 else r+27],BAR*.95,.02),t0,.2); [add(clap(),t0+q*B,.6) for q in (1,3)]; [add(hat(.07),t0+(q+.5)*B,.5,.3) for q in range(4)]
        if b in (2,9): add(boom(),t0,.8); add(crash(3),t0,.7)
    stop(8*BAR-B*.8,8*BAR)
if K=='sfx':
    t=lambda d:T(d)
    def steel(): x=sum(np.sin(2*np.pi*f*T(1.6)+i)*np.exp(-T(1.6)*(3+i*.9)) for i,f in enumerate([1870,2643,3391,4417,5629,7103])); return np.tanh(x*.8)+filt(nz(1.6),3000)*np.exp(-T(1.6)*30)
    def whoosh(d=.6): u=T(d)/d; return filt(nz(d),300,3800)*np.sin(np.pi*u)**3
    def thunder(): return crk(.6),np.tanh(filt(nz(3),25,260)*np.exp(-T(3)*1.1)*(1+.7*np.sin(2*np.pi*3.1*T(3)))*4)
    def rocket(): d=1.1; return filt(nz(d),200,4200)*np.exp(-T(d)*1.6)*(1-np.exp(-T(d)*40))+.4*sweep(900,190,d)*np.exp(-T(d)*2)
    # 1 power-up  2 cannon  3 rockets  4 thunder  5 sword clash  6 hammer slam  7 god roar  8 slow-motion punch
    add(sweep(70,900,2)*np.linspace(0,1,2*SR)**2,.1,.5); add(rise(2),.1,.8); add(steel(),2.1,.25)
    add(rise(.6)[::1],3.0,.4); add(boom(2.4),3.6,1.1); add(sweep(2600,120,.7)*np.exp(-T(.7)*4),3.6,.5); add(crk(.8),3.65,.3)
    for i in range(5): add(rocket(),6.3+i*.17,.42,-.6+.3*i); add(boom(1.4),7.25+i*.19,.55,.5-.25*i)
    a,c=thunder(); [add(crk(.5),9.6+q,.9,p) for q,p in ((0,-.4),(.09,.4),(.22,0))]; add(c,9.62,.9)
    for i,q in enumerate((12.8,13.15,13.42,13.9)): add(whoosh(.3),q-.22,.4,(-1)**i*.6); add(steel(),q,.55,(-1)**i*.35)
    add(whoosh(.9),15.0,.9); add(boom(3),15.8,1.3); add(crk(1.2),15.85,.6); [add(taiko(50+rng.random()*70,.4),16.2+rng.random()*1.2,.2,rng.uniform(-.7,.7)) for _ in range(12)]
    add(roar(2.6,42),18.6,1.1); add(roar(2.6,63),18.62,.4,.3)
    add(sweep(420,34,1.0,.6)*adsr(SR,.05,.1),21.7,.6); [add(taiko(44,.6),q,.8) for q in (22.75,23.05)]; add(whoosh(.5),23.1,.7); add(boom(2.2),23.55,1.3); add(steel(),23.55,.2)
if KT:
    g=np.ones(N); e=1-.6*np.exp(-T(.24)*13)
    for k in KT: i=int(k*SR); n=min(len(e),N-i); g[i:i+n]=np.minimum(g[i:i+n],e[:n])
    kb=np.zeros(N); L*=.4+.6*g; R*=.4+.6*g
ir=rng.standard_normal((2,int(1.6*SR)))*np.exp(-T(1.6)*3.6); ir/=np.sqrt((ir**2).sum(1,keepdims=True)); M=N+ir.shape[1]; S=[]
for x,h in ((L,ir[0]),(R,ir[1])): S.append(x+.09*(1.6 if K=='sfx' else 1)*np.fft.irfft(np.fft.rfft(filt(x,250),M)*np.fft.rfft(h,M),M)[:N])
o=np.stack(S,1); o=np.tanh(o/np.percentile(np.abs(o),99.2 if K!='sfx' else 99.85)*1.05)*np.clip((D-np.arange(N)/SR)/.5,0,1)[:,None]*.93; assert np.isfinite(o).all()
w=wave.open(sys.argv[2],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((o*32767).astype('<i2').tobytes()); print(K,round(D,1),'s')
