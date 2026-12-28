# Original battle music for Dad's fights: war drums, strings, choir, brass and rock guitar, on the beat of the hits.
import numpy as np
def make(LEN,out,SR,filt,nm):
    N=int(LEN*SR); M=np.zeros((N,2)); rng=np.random.default_rng(5); T=lambda s:np.arange(int(s*SR))/SR
    B=.36; A=out(56.85)                                  # the echo army's punches set the tempo
    drop=out(45.13); end=out(63.86); rise=out(28.45); talk=out(33.3); frz0=out(42.3)
    def put(x,t,g,p=0):
        i=int(t*SR)
        if i<0 or i>=N: return
        x=x[:N-i]; M[i:i+len(x),0]+=x*g*(1-max(0,p)*.7); M[i:i+len(x),1]+=x*g*(1+min(0,p)*.7)
    f=lambda m:440*2**((m-69)/12); saw=lambda F,t,ph=0:2*((F*t+ph)%1)-1; ad=lambda t,s,a,r:np.clip(t/a,0,1)*np.clip((s-t)/r,0,1)
    C={}
    def memo(k,fn):
        if k not in C: C[k]=fn()
        return C[k]
    def taiko(p=1): t=T(.9); return nm(np.sin(2*np.pi*np.cumsum(44*p+75*p*np.exp(-t*26))/SR)*np.exp(-t*5.5)+.35*filt(rng.standard_normal(len(t)),120,1400)*np.exp(-t*32))
    def snare(): t=T(.28); return nm(filt(rng.standard_normal(len(t)),900,8500)*np.exp(-t*20)+.6*np.sin(2*np.pi*190*t)*np.exp(-t*26))
    def crash(): t=T(2.6); return nm(filt(rng.standard_normal(len(t)),3500,15000)*np.exp(-t*1.9))
    def stab(m): t=T(.2); return nm(filt(sum(saw(f(m)*r,t,r*7) for r in (.996,1,1.005)),150,4200)*ad(t,.2,.006,.1)*np.exp(-t*7))
    def gtr(m,s): t=T(s); x=sum(saw(f(m+k)*r,t,k+r) for k in (0,7,12) for r in (.998,1.003)); return nm(filt(np.tanh(x*2.4)*ad(t,s,.004,.03)*np.exp(-t*(6 if s<.3 else .5)),90,4600))
    def choir(m,s):
        t=T(s); v=1+.005*np.sin(2*np.pi*5.2*t); x=sum(saw(f(m)*r,np.cumsum(v)/SR,r*3) for r in (.993,1,1.007)); return nm(filt(x,520,1000)+.6*filt(x,1000,1500)+.18*filt(x,2400,3400)+.5*filt(x,100,400))*ad(t,s,.12,.18)
    def brass(m,s): t=T(s); x=sum(saw(f(m+k)*r,t,k+r) for k in (0,12) for r in (.997,1.002)); lo=filt(x,60,700); hi=filt(x,700,3800); return nm(lo+hi*np.clip(t/.09,0,1)*np.exp(-t*1.1))*ad(t,s,.02,.12)
    CH=[(38,(62,65,69)),(34,(58,62,65)),(41,(60,65,69)),(36,(60,64,67)),(38,(62,65,69)),(34,(58,62,65)),(31,(58,62,67)),(33,(57,61,64))]
    MEL=[(0,74,3),(3,77,1),(4,76,2),(6,74,2),(8,70,3),(11,74,1),(12,72,2),(14,70,2),(16,69,3),(19,72,1),(20,77,2),(22,76,2),(24,72,4),(28,76,4)]
    # Dad rises: one huge chord and a slow heartbeat of drums under the talking
    for k in (38,50): put(memo(('br',k,3.2),lambda:brass(k,3.2)),rise,.42)
    put(taiko(.8),rise,.9); put(crash(),rise,.35)
    t=rise+.1; n=0
    while t<frz0-.1:
        ch=CH[(n//16)%4]; q=(t-rise)/(frz0-rise)
        if n%16==0:
            for m in ch[1]: put(memo(('c',m,5.76),lambda:choir(m,5.76))[:int(min(5.76,frz0-t)*SR)],t,.05+.06*q,(m-65)/9)
        if n%8 in (0,3): put(memo('tk',taiko),t,.32+.3*q)
        if t>talk: put(memo(('s',ch[0]+24+(0,0,7,0,12,0,7,3)[n%8]),lambda:stab(ch[0]+24+(0,0,7,0,12,0,7,3)[n%8])),t,.10+.12*q,.4*(-1)**n)
        t+=B; n+=1
    # time stops: the music is sucked away
    s=drop-frz0; x=T(s); put(nm(filt(rng.standard_normal(len(x)),300,5200))*(x/s)**4,frz0,.32)
    # full battle, from the lightning striking Voltar to the dragon's bite
    k0=int(round((drop-A)/B)); k1=int(round((end-A)/B))
    for i,k in enumerate(range(k0,k1)):
        t=A+k*B; ch=CH[(i//4)%8]; u=i%4
        if i%4==0:
            s=min(4*B,end-t)
            for m in ch[1]: put(memo(('c',m,4*B+.2),lambda:choir(m,4*B+.2))[:int((s+.1)*SR)],t,.15,(m-64)/8); put(memo(('c',m+12,4*B+.2),lambda:choir(m+12,4*B+.2))[:int((s+.1)*SR)],t,.06,-(m-64)/8)
            put(memo(('b',ch[0],1.4),lambda:brass(ch[0]+12,1.4)),t,.24); put(memo(('g',ch[0],.7),lambda:gtr(ch[0]+(12 if ch[0]<36 else 0),.7)),t,.26)
        for h in (0,.5):
            n=ch[0]+24+(0,12,7,12,0,12,3 if ch[0]==38 else 4,7)[int((u+h)*2)]; put(memo(('s',n),lambda:stab(n)),t+h*B,.2,.45 if h else -.45)
            if u or h: put(memo(('gc',ch[0]),lambda:gtr(ch[0]+(12 if ch[0]<36 else 0),.16)),t+h*B,.17,.3)
        put(memo('tk',taiko),t,.62 if u in (0,2) else .34); 
        if u in (1,3): put(memo('sn',snare),t,.34)
        if u==3: put(memo('t2',lambda:taiko(1.35)),t+.5*B,.36,.4); put(memo('t3',lambda:taiko(1.6)),t+.75*B,.32,-.4)
        if i%8==0: put(memo('cr',crash),t,.24)
    for b,m,l in MEL:
        t=drop+b*B
        if t<end-.2: s=min(l*B,end-t); put(memo(('m',m,l),lambda:brass(m,l*B))[:int(s*SR)],t,.2); put(memo(('mc',m,l),lambda:choir(m,l*B+.05))[:int(s*SR)],t,.11)
    for T0 in (out(54.85),out(63.86)): put(taiko(.7),T0,.9); put(crash(),T0,.34); put(brass(38,1.0),T0,.45); put(gtr(38,1.0),T0,.3)
    for i in range(8): put(memo('sn',snare),end-(8-i)*B/4,.12+.03*i)
    # a little hall, then a hard stop when Max screams
    n=int(1.4*SR); L=1<<int(np.ceil(np.log2(N+n)))
    for c in (0,1): ir=filt(rng.standard_normal(n)*np.exp(-6.9*np.arange(n)/n),150,6000); ir/=np.sqrt((ir**2).sum()); M[:,c]+=.22*np.fft.irfft(np.fft.rfft(M[:,c],L)*np.fft.rfft(ir,L),L)[:N]
    stop=out(65.3); g=np.clip((stop-np.arange(N)/SR)/.06,0,1); fz=np.ones(N); a,b=int((frz0)*SR),int((drop)*SR); M*=g[:,None]
    return np.tanh(M*.9)
