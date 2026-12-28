# "Storm Emperor": an original funk for Dad's fights. The beat is built from the times of his attacks (about 127 BPM).
import numpy as np
import subprocess
def crowd(SR,filt,nm):
    # six takes of "huss", each doubled at several pitches into a small crowd, starting exactly on the vowel
    G=[]
    for a,b in ((.14,.72),(.86,1.44),(1.58,2.16),(2.38,3.02),(3.10,3.80),(3.82,4.62)):
        L=[]
        for p,g,dl in ((1,1,0),(.8,.8,.007),(.64,.5,.012),(1.13,.55,.010),(.94,.6,.016)):
            r=subprocess.run(['ffmpeg','-loglevel','error','-ss',str(a),'-t',str(b-a),'-i','voice/huss.mp3','-af',f'rubberband=pitch={p}:tempo=1.35:pitchq=quality','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout; x=np.frombuffer(r,'<f4').astype(float); L.append((x*g/np.abs(x).max(),int(dl*SR)))
        n=max(len(x)+d for x,d in L); y=np.zeros(n)
        for x,d in L: y[d:d+len(x)]+=x
        e=np.abs(filt(y,250,1400)); c=np.cumsum(np.concatenate([[0],e])); w=480; e=(c[w:]-c[:-w])/w; v=int(np.argmax(e>.45*e.max()))+w//2
        y=np.tanh(2.2*y/np.abs(y).max()); y=filt(y,140,11000); i=np.arange(n); y*=np.minimum(1,np.minimum(i/(.004*SR),i[::-1]/(.05*SR))); G.append((nm(y),v))
    return G
def make(n,out,SR,filt,nm,huss=False):
    M=np.zeros((n,2)); K=np.zeros((n,2)); rng=np.random.default_rng(9); T=lambda s:np.arange(int(s*SR))/SR; f=lambda m:440*2**((m-69)/12); C={}
    def put(x,t,g,p=0,bus=None):
        b=M if bus is None else bus; i=int(round(t*SR)); x=x[:max(0,n-i)]
        if i>=0: b[i:i+len(x),0]+=x*g*(1-max(0,p)*.7); b[i:i+len(x),1]+=x*g*(1+min(0,p)*.7)
    def memo(k,fn):
        if k not in C: C[k]=fn()
        return C[k]
    saw=lambda F,t,h=0:2*((F*t+h)%1)-1; sq=lambda F,t:np.sign(np.sin(2*np.pi*F*t)+.25)
    def bass(m,s=.3,dr=5): t=T(s); F=f(m)*(1+2.6*np.exp(-t*42)); x=np.sin(2*np.pi*np.cumsum(F)/SR); x=np.tanh(x*dr*np.exp(-t*3.2))+.25*np.tanh(8*np.sin(4*np.pi*np.cumsum(F)/SR))*np.exp(-t*9); return nm(filt(x,28,5200)+.35*filt(rng.standard_normal(len(t)),1800,9000)*np.exp(-t*160))*np.clip((s-t)/.02,0,1)
    def clap(): t=T(.22); e=sum(np.where(t>=q,np.exp(-(t-q)*(95 if q<.02 else 24)),0) for q in (0,.009,.018)); return nm(filt(rng.standard_normal(len(t)),850,7500)*e)
    def tam(m): t=T(.16); return nm(np.sin(2*np.pi*np.cumsum(f(m)*(1+.5*np.exp(-t*50)))/SR)*np.exp(-t*26)+.2*filt(rng.standard_normal(len(t)),1500,6000)*np.exp(-t*70))
    def hat(o=0): t=T(.2 if o else .05); return nm(filt(rng.standard_normal(len(t)),7000,16000)*np.exp(-t*(16 if o else 75)))
    def lead(m,s): t=T(s); g=f(m)*(1+.03*np.exp(-t*60)); x=sum(saw(g*r,t,r*3) for r in (.993,1.007))+.8*sq(f(m)/2,t); x=np.tanh(1.8*x)*np.exp(-t*4.5); return nm(filt(x,260,6800))*np.clip((s-t)/.015,0,1)*np.clip(t/.002,0,1)
    def bell(m): t=T(.3); return nm(filt(sq(f(m),t)+sq(f(m)*1.485,t),500,7500)*(np.exp(-t*30)*.6+np.exp(-t*10)*.4))
    def vox(m,s,a=(730,1090,2440)): t=T(s); x=saw(f(m)*(1+.012*np.sin(2*np.pi*6*t)),t)+.5*saw(f(m)*1.006,t); return nm(sum(filt(x,q*.86,q*1.16)*w for q,w in zip(a,(1,.7,.35))))*np.clip(t/.008,0,1)*np.clip((s-t)/.04,0,1)
    def gtr(m,s): t=T(s); x=sum(saw(f(m+k)*r,t,k+r) for k in (0,7,12) for r in (.997,1.003)); return nm(filt(np.tanh(x*3)*np.exp(-t*2.2),110,5200))*np.clip((s-t)/.03,0,1)
    def crash(): t=T(1.8); return nm(filt(rng.standard_normal(len(t)),3200,15000)*np.exp(-t*2.6))
    R=[28,28,29,26]                                                                                      # E E F D
    A=[(0,76),(2,76),(3,77),(6,76),(8,74),(10,71),(11,72),(14,71)]; Bm=[(0,76),(2,76),(3,77),(6,79),(8,77),(10,76),(11,74),(14,71)]
    rise,drop,k1,slam,e1,bite,stop=[out(x) for x in (28.45,45.13,53.0,54.85,56.85,63.85,65.3)]; fz=out(42.35)
    keys=[out(x+8.3) for x in (44.7,45.05,45.4,45.75,46.05)]; ech=[out(56.85+.36*i) for i in range(4)]; hits=[drop]+keys+[slam]+ech+[bite]
    near=lambda t,w=.05:any(abs(t-h)<w for h in hits)
    H=np.zeros((n,2)); HS=crowd(SR,filt,nm) if huss else []; hc=[0]
    def chant(t,g=1,k=None):
        if not HS: return
        x,v=HS[(hc[0] if k is None else k)%6]; hc[0]+=1; put(x,t-v/SR,g,0,H); put(x*.35,t-v/SR+.176,g*.5,.5 if hc[0]%2 else -.5,H)
    def groove(t0,t1,steps,bar0,full=1,q0=0):
        d=(t1-t0)/steps
        for i in range(steps):
            t=t0+i*d; p=i%16; b=bar0+i//16; r=R[b%4]
            if full and p in (0,3,6) and not near(t,.09): chant(t,.62+.13*(p==0))
            if full:
                if p in (0,3,6,10,12) and not near(t): put(memo(('b',r),lambda:bass(r)),t,.95 if p in (0,6) else .8,bus=K)
                if p in (4,12): put(memo('cl',clap),t,.42)
                if p in (3,7,11,14): put(memo(('t',p),lambda:tam(57+p%5)),t,.26,.35 if p%2 else -.35)
                put(memo(('h',p%4==2),lambda:hat(p%4==2)),t,.13 if p%4==2 else .07,.3)
                if p==0 and b%2==0: put(memo('cr',crash),t,.13)
                if p==8 and b%2 and not huss: put(memo(('v',r),lambda:vox(r+36,.24)),t,.3); put(memo(('v2',r),lambda:vox(r+39,.16,(400,2000,2600))),t+2*d,.24,-.3)
                if p in (0,6,12): put(memo(('g',r,p),lambda:gtr(r+12,d*(3 if p==12 else 5))),t,.17,-.25)
            for s,m in (Bm if b%2 else A):
                if s==p:
                    k=(.55 if huss and p in (0,3,6) else 1) if full else .34+.5*q0+.3*i/steps; put(memo(('l',m),lambda:lead(m,.2)),t,.30*k,.12); put(memo(('c',m),lambda:bell(m)),t,.17*k,-.2)
                    if full: put(memo(('lo',m),lambda:lead(m-12,.2)),t,.18)
    # build-up under the talking: the melody far away, claps arriving, then time stops
    st=140; d=(drop-rise)/st; groove(rise,drop,st,0,0)
    for i in range(st):
        t=rise+i*d; p=i%16
        if t<fz:
            if p in (4,12) and i>=32: put(memo('cl',clap),t,.12+.10*i/st)
            if p in (0,6) and i>=48: put(memo(('bb',R[(i//16)%4]),lambda:bass(R[(i//16)%4],.3,2)),t,.4,bus=K)
        elif t<drop-3*d: u=(t-fz)/(drop-fz); put(memo('cl',clap),t,.05+.3*u**2)
    put(memo(('bb',28),lambda:bass(28,.3,2)),rise,.9,bus=K); put(memo('cr',crash),rise,.3)
    r2=lambda a,b:np.clip((np.arange(n)/SR-a)/(b-a),0,1); L=1<<int(np.ceil(np.log2(n))); fr=np.fft.rfftfreq(L,1/SR)
    lp=lambda x,fc:np.stack([np.fft.irfft(np.fft.rfft(x[:,c],L)/np.sqrt(1+(fr/fc)**4),L)[:n] for c in (0,1)],1)
    op=r2(rise,fz)*(1-r2(fz,fz+.35))+r2(drop-.01,drop); M[:]=(M*op[:,None]+lp(M,1900)*(1-op)[:,None]*2.4); M*=(1-r2(drop-.30,drop-.27)*(1-r2(drop-.004,drop)))[:,None]
    x=T(drop-fz-.3); put(nm(filt(rng.standard_normal(len(x)),600,7000))*(x/x[-1])**3,fz,.22)
    # the fight, section by section, always landing on an attack
    groove(drop,k1,32,0); groove(k1,slam,16,2,0,1); groove(slam,e1,17,3); groove(e1,ech[3],9,0,0,1); groove(ech[3],bite,31,1); groove(bite,stop,9,0)
    for i,h in enumerate(hits):
        m=[28]+[28,29,31,32,34]+[28]+[28,29,31,28]+[28]; big=h in (drop,slam,ech[3],bite)
        put(bass(m[i],.42 if big else .3,7),h,1.15,bus=K); put(memo('cl',clap),h,.38); put(gtr(m[i]+12,.9 if big else .26),h,.34); chant(h,1.05,3+i%3); put(vox(m[i]+36,.3 if big else .16),h,.12 if huss else .3); put(lead(m[i]+48,.22),h,.26)
        if big: put(memo('cr',crash),h,.32)
    for a,b,s in ((k1,slam,16),(e1,ech[3],9)):
        for i in range(s): put(memo(('h',False),lambda:hat(0)),a+i*(b-a)/s,.1,.3)
    # the bass pushes everything else down for a moment, like a club system
    e=np.abs(K).max(1); w=int(.012*SR); c=np.cumsum(np.concatenate([np.zeros(w+1),e])); e=(c[w+1:]-c[:-w-1])[:n]/w; M*=(1-.55*np.clip(e/.5,0,1))[:,None]
    X=np.stack([np.fft.irfft(np.fft.rfft(M[:,c],L)*(1+.55/(1+(700/np.maximum(fr,1))**2)+1.0/(1+(2600/np.maximum(fr,1))**2)+1.1/(1+(6500/np.maximum(fr,1))**2)),L)[:n] for c in (0,1)],1); y=np.tanh((X*(.95 if huss else 1.2)+K*(.8 if huss else .85)+H*.62)*1.0); y*=(1-r2(stop-.05,stop))[:,None]; y*=(1-.3*r2(out(33.0),out(33.4))*(1-r2(drop-.35,drop-.3)))[:,None]
    i,j=int((drop+.2)*SR),int((bite)*SR); return y/np.sqrt((y[i:j]**2).mean())*.25
