# Part 2 sound: voices, power and fight sounds (no fight music), a music box at home, and silence.
import json,sys,subprocess
sys.argv=[sys.argv[0]]+sys.argv[1:]; exec(open('fight_sounds.py').read().split('# --- 0:00')[0].replace('D=24.0','D=92.1'))
P=sys.argv[1]; o8=8.3; rs=lambda p,t=1,f='shifted':f'rubberband=pitch={p}:tempo={t}:formant={f}'
def box(f,T,g=.12,k=3.2): t=d(1.8); put(nm(sum(np.sin(2*np.pi*f*m*t)*a*np.exp(-t*(k+m)) for m,a in ((1,1),(2.01,.35),(3.02,.22),(5.4,.08)))),T,g,0,.5)
clink=lambda:nm(sum(np.sin(2*np.pi*f*d(.35)+f)*np.exp(-d(.35)*(18+f/300)) for f in rng.uniform(1400,5200,5)))
def piano(low): t=d(1.6); return nm(sum(np.sin(2*np.pi*low*m*r*t)/m*np.exp(-t*(2+m*.8)) for m in range(1,9) for r in (1,1.06,1.33)))
def growl(s): t=d(s); u=t/s; f=52+26*np.sin(np.pi*u); x=np.sin(2*np.pi*np.cumsum(f)/SR); x=np.tanh(3*x*(1+.8*np.sin(2*np.pi*27*t)))+.8*nm(filt(nz(s),120,1500))*(1+.7*np.sin(2*np.pi*21*t)); return nm(x)*np.sin(np.pi*u)**.6
wind=lambda s,g=1:nm(filt(nz(s),60,520)*(1+.5*np.sin(2*np.pi*.31*d(s))+.3*np.sin(2*np.pi*.7*d(s))))*np.minimum(1,np.minimum(d(s)/.6,(s-d(s))/.6))
put(wind(4.3),0,.10); put(sub(48,40,4,.35),0,.12); t=d(.85); put(nm(np.sin(2*np.pi*np.cumsum(500+2600*(t/.85)**2+300*np.sign(np.sin(2*np.pi*23*t)))/SR)*.4+filt(nz(.85),900,7000)),4.08,.26)
G4=[392,494,587,784,740,587,494,587,659,784,988,880,784,659,587,494]                       # an original little birthday tune
[box(G4[i%16]*(1 if i%16<12 else 1),5.0+i*.36,.085) for i in range(22)]; put(punch(1.4)*.5,4.95,.3)
for i in range(46): q=d(.03); put(nm(filt(nz(.03),900,5000))*np.exp(-q*150),5.0+i*.072+rng.uniform(0,.03),.05*rng.uniform(.4,1),rng.uniform(-.8,.8))
[box(f,8.65+i*.07,.07,5) for i,f in enumerate((1175,1480,1760,2349,2960))]; put(aura(3.4),12.6,.34); put(step(),13.0,.4); put(step(),13.45,.55)
put(rocks(2.6,30),13.8,.4); [put(step(),13.9+i*.55,.6+.05*i) for i in range(4)]; put(thunder(3),14.6,.42,-.4); [put(clink(),15.45+i*.075+rng.uniform(0,.03),.16*rng.uniform(.5,1),rng.uniform(-.7,.7)) for i in range(30)]; put(wind(8),15,.12); put(sub(40,34,6,.2),15.8,.22)
put(power(1.75),21.95,.55); [put(clink(),21.9+i*.06,.15,rng.uniform(-.7,.7)) for i in range(28)]; put(thunder(2.6),21.75,.4,-.4); put(punch(.6),23.72,1.0,0,.5); put(wind(5),23.8,.12)
put(aura(1.4),25.0,.2); put(power(1.95),26.5,.6); put(punch(.65),28.45,1.15,0,.5); put(thunder(3.2),28.45,.6); put(wavehit(2.2),28.47,.6); put(aura(4.6),28.7,.14); put(wind(6.3),33,.13); put(sub(44,38,6,.15),33,.15); put(zap(.6),39.3,.14,.5); put(zap(.7),40.6,.2,.5)
put(swoosh(.4),41.55,.6,.4); put(thunder(1.6)*np.exp(-d(1.6)*1.2),41.78,.55,.4); [put(zap(.4),41.85+i*.12,.32,.3-.15*i) for i in range(5)]
t=d(2.3); put(nm(np.sin(2*np.pi*36*t)*np.exp(-((t%.77))*7)),42.68,.4); put(nm(sum(np.sin(2*np.pi*f*t+f) for f in (2093,2637,3136)))*np.minimum(1,np.minimum(t/.3,(2.3-t)/.2)),42.6,.018); put(swoosh(.5)[::-1],42.35,.5)
put(swoosh(.3),44.85,.75,-.2); put(thunder(3),45.12,.95,.3); put(punch(.75),45.13,1.15,.2,.4); put(zap(.9),45.15,.5,.4); put(rocks(1.6),45.9,.4,.5); put(step(),46.35,.7,.6)
[put(step(),46.9+i*.582,.5+.05*i,.5) for i in range(7)]
for i,T in enumerate((44.7,45.05,45.4,45.75,46.05)): put(swoosh(.3),T+o8-.3,.35,.3); put(punch(.8),T+o8,.95,.3); put(piano((55,49,65,58,44)[i]),T+o8,.42,.2,.5); put(rocks(.8,12),T+o8+.02,.35,.4)
put(swoosh(.55),46.0+o8,.7,.2); put(punch(.55),54.85,1.35,.1,.5); put(piano(33),54.85,.75,0,.7); put(rocks(2.6,60),54.88,.95,.3,.4); put(thunder(2.4),54.86,.4)
put(swoosh(.6),55.5,.6,-.4); put(aura(3.5),55.6,.2,-.3)
for i in range(6): T=56.85+i*.36; put(swoosh(.28),T-.27,.4,-.3+.1*i); put(punch(.85+.05*(i%3)),T,.9+.03*i,.3); put(wavehit(.7),T,.3,.2)
put(growl(2.4),60.2,.42,-.3,.4); put(aura(5),60.1,.2); put(growl(1.5),62.2,.7,0,.5); put(beam(1.35),62.5,.42,.4); [put(zap(.25),62.6+i*.22,.2,.3) for i in range(5)]; put(growl(1.1),63.1,.75,.1,.4); put(punch(.55),63.85,1.4,.2,.5); put(thunder(3.2),63.86,.85,.2,.4); put(wavehit(2.2),63.88,.8,.1,.5); put(rocks(2.2,40),64.1,.6,.4)
put(wind(10),65.2,.12); put(sub(42,36,8,.12),66.3,.2); put(clink(),66.4,.2)
fe=int(75.95*SR); fs=int(77.0*SR); M[fe:fs]*=0; W[fe:fs]*=0                                       # Silence.
put(rocks(1.2,30),76.75,.2,0,.2); [put(rocks(.9,16),77.2+i*.42,.22+.03*i,(-1)**i*.3) for i in range(5)]; put(sub(60,30,1.6,3),79.25,.6); put(rocks(.8,14),79.25,.5)
put(wind(5.2),79.5,.16); [box(f/2,80.0+i*.62,.10,2.0) for i,f in enumerate((784,659,587,494,587,494,392))]; put(wind(4),84.3,.10); put(sub(46,40,3,.3),84.4,.14)
put(rocks(1.0,20),86.75,.35); put(punch(.55),87.1,1.0,0,.5); put(rocks(1.4,40),87.15,.55); put(wavehit(1.5),87.12,.45,0,.5); M[int(88.42*SR):int(88.7*SR)]*=0
put(nm(filt(nz(.15),200,2500)*np.exp(-d(.15)*40)),89.75,.35); [box(f,90.1+i*.2,.10,2.2) for i,f in enumerate((587,784,988,1175))]
def verb(x,t=2.6,lo=90,hi=3800):
    n=int(t*SR); o=[]
    for c in (0,1): ir=filt(rng.standard_normal(n)*np.exp(-6.9*np.arange(n)/SR/t),lo,hi); ir/=np.sqrt((ir**2).sum()); L=1<<int(np.ceil(np.log2(len(x)+n))); o.append(np.fft.irfft(np.fft.rfft(x[:,c],L)*np.fft.rfft(ir,L),L)[:len(x)])
    return np.stack(o,1)
wet=verb(W)*.7; q=np.ones(N); q[fe:fs]=0; wet*=q[:,None]; BD=np.tanh((M+wet)*.85)
# ---- voices ----
def load(f,a,b,af): r=subprocess.run(['ffmpeg','-loglevel','error','-ss',str(a),'-t',str(b-a),'-i',f'voice/{f}.mp3','-af',af,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout; x=np.frombuffer(r,'<f4').astype(float).copy(); i=np.arange(len(x)); return x*np.minimum(1,np.minimum(i/(.008*SR),i[::-1]/(.05*SR)))
def smooth(x,n): c=np.cumsum(np.concatenate([np.zeros(n//2+1),x,np.zeros(n-n//2)])); return (c[n:]-c[:-n])[:len(x)]/n
def loud(x): e=smooth(np.abs(x),2400); return np.sqrt((x[e>.15*e.max()]**2).mean())
def vo(f,a,b,kind,tempo=1,lv=.17):
    p={'n':1.1,'k':1.36,'h':1.0,'D':.93,'S':.9,'V':.86,'G':.72}[kind]; x=load(f,a,b,rs(p,tempo,'preserved' if kind in 'nkh' else 'shifted'))
    x=filt(x,80,14000); x/=np.abs(x).max()
    if kind in 'DSVG': l=load(f,a,b,rs(p/2,tempo)); n=min(len(x),len(l)); x=x[:n]+.38*nm(filt(l[:n],28,380)); x+=(.3 if kind=='V' else .12)*np.tanh(x*5)
    x=np.tanh(x*1.5); x*=lv/loud(x); rt,w={'n':(.9,.1),'k':(.6,.09),'h':(.6,.08),'D':(2.0,.24),'S':(3.0,.36),'V':(2.2,.3),'G':(2.0,.32)}[kind]; y=np.concatenate([x,np.zeros(int(rt*SR))]); y=np.stack([y,y],1); return y+verb(y,rt,120,5000)*w,x
L=[(.3,'max_lines',16.58,17.68,'n',0),(1.45,'p2_max',.08,3.8,'n',0),(5.4,'p2_dad',.3,1.8,'h','d'),(8.6,'p2_max',3.93,4.88,'k','m'),(9.8,'p2_dad',2.33,5.76,'h','d'),(13.95,'p2_max',5.2,7.0,'k','m'),(15.75,'p2_gods',.18,6.2,'S','s'),(21.72,'p2_gods',6.36,8.28,'V','v'),(24.0,'p2_dad',5.88,7.05,'h','d'),(27.5,'p2_max',7.08,8.85,'k','m'),(29.45,'p2_dad',7.22,10.6,'D','d'),(33.35,'p2_gods',8.45,10.9,'S','s'),(35.95,'p2_dad2',.12,3.3,'D','d'),(39.2,'p2_gods2',.05,2.86,'V','v'),(42.72,'p2_dad2',3.48,6.2,'D','d',1.12),(50.35,'p2_dad2',6.36,8.14,'D','d'),(55.35,'p2_dad',10.74,11.95,'D','d'),(65.35,'p2_max2',.1,2.08,'k','m'),(67.05,'p2_dad2',8.34,9.92,'D','x'),(68.6,'p2_gods',14.92,18.24,'S','s'),(72.15,'p2_dad',12.26,14.74,'D','d'),(74.8,'p2_gods2',3.48,4.64,'S','x'),(76.12,'gods_original',14.86,15.92,'S','x'),(77.35,'p2_dad',15.03,16.64,'h','d'),(80.2,'p2_max',10.1,13.5,'n','x'),(86.0,'p2_max',13.68,14.24,'n','x')]
F=lambda z,a,c:20*np.log10(np.sqrt((filt(z[int(a*SR):int(c*SR)].mean(1),200,5000)**2).mean())+1e-7)
V=np.zeros((N,2)); dk=np.ones(N); mouth={k:[0]*int(D*24+2) for k in 'mdvs'}; rep=[]
for l in L:
    T,f,a,b,kind,who=l[:6]; o,x=vo(f,a,b,kind,l[6] if len(l)>6 else 1); i=int(T*SR); e=T+len(x)/SR; pad=np.zeros((N,2)); o=o[:N-i]; pad[i:i+len(o)]=o; s0=F(pad,T,e)-F(BD,T,e); up=float(np.clip((9-s0)*.4,-2,3)); am=float(np.clip(10**(-(9-s0-up)/20),.2,1)); V+=pad*10**(up/20)
    h=np.clip(smooth(np.abs(x),int(.25*SR))/(.1*np.abs(x).max()),0,1); h=h[:N-i]; dk[i:i+len(h)]=np.minimum(dk[i:i+len(h)],1-(1-am)*h); rep.append((T,e))
    if who in ('m','d','v','s'):
        q=smooth(np.abs(x),int(.045*SR)); q=q/np.percentile(q,97)
        for n in range(int(T*24),int(e*24)+1):
            k=int((n/24-T)*SR); 
            if 0<=k<len(q): mouth[who][n]=round(float(min(1,q[k])),2)
json.dump(mouth,open('mouth2.json','w')); dk=smooth(dk,int(.06*SR)); B=BD*dk[:,None]; [print('%5.2f-%5.2f voice over sounds %+.0f dB'%(T,e,F(V,T,e)-F(B,T,e)),end=' | ') for T,e in rep]
y=B*.8+V; y=np.where(np.abs(y)>.75,np.sign(y)*(.75+.2*np.tanh((np.abs(y)-.75)/.2)),y); y*=np.minimum(1,(D-np.arange(N)/SR)/.2)[:,None]
w=wave.open(P+'/film2.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y,-.97,.97)*32767).astype('<i2').tobytes()); w.close(); print('\nlength',round(len(y)/SR,2))

import film2_cut,film2_music
f=int(.012*SR)
FK='funk' in sys.argv; OWN='own' in sys.argv
def funk(n):
    # the song's own build-up runs under the talking, and its drop lands on the strike against Voltar
    r=subprocess.run(['ffmpeg','-loglevel','error','-i',P+'/funk/funk_2_long_drop.mp3','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout; S=np.frombuffer(r,'<f4').reshape(-1,2).astype(float); BT=.5826; DR=15.66; t=np.arange(n)/SR; drop=out(45.13); echo=out(56.85); M=np.zeros((n,2)); r2=lambda a,b:np.clip((t-a)/(b-a),0,1)
    def lay(off,a,b,x=.012):
        i=int(round((a-x)*SR)); j=min(n,int(round((b+x)*SR))); k=int(round((a-x-off)*SR)); w=np.minimum(1,np.minimum(np.arange(j-i)/(2*x*SR),(j-i-np.arange(j-i))/(2*x*SR))); s=S[max(k,0):k+j-i]; q=max(0,-k); M[i+q:i+q+len(s)]+=s*w[q:q+len(s),None]
    # exact start of a strong kick near a song time
    lowS=filt(S.mean(1),35,150)
    def kick(q): a=int((q-.09)*SR); z=np.abs(lowS[a:a+int(.16*SR)]); e=np.convolve(z,np.ones(240)/240,'same'); return q-.09+np.argmax(e>.35*e.max())/SR
    at=[(out(45.13),DR,0)]+[(out(T+8.3),kick(18.85),1) for T in (44.7,45.05,45.4,45.75,46.05)]+[(out(54.85),kick(25.85),1)]+[(out(56.85+.36*i),kick(28.17),1) for i in range(3)]+[(out(57.93),kick(21.18),1),(out(63.85),kick(25.85),1)]
    lay(drop-DR,max(0,drop-DR)+.02,drop,.004)
    for (a,q,_),b in zip(at,[x[0] for x in at[1:]]+[out(65.3)]): lay(a-q,a,b,.004)
    if '-v' in sys.argv: print('attacks',[(round(a,2),round(q,2)) for a,q,_ in at])
    lv=np.sqrt((S[int((DR+.5)*SR):int((DR+8)*SR)]**2).mean()); M/=lv/.25
    fz=r2(out(42.35),out(42.7))*(1-r2(drop-.03,drop)); L=1<<int(np.ceil(np.log2(n))); fr=np.fft.rfftfreq(L,1/SR); h=1/np.sqrt(1+(fr/240)**6); lo=np.stack([np.fft.irfft(np.fft.rfft(M[:,c],L)*h,L)[:n] for c in (0,1)],1)
    M=M*(1-fz[:,None])+lo*.9*fz[:,None]; M*=(1-.55*r2(out(33.0),out(33.4))*(1-r2(drop-.03,drop)))[:,None]; return M*(1-r2(out(65.3)-.05,out(65.3)))[:,None]
def cutup(z):
    parts=[]; a=0
    for c,e in film2_cut.CUTS+[(D,D)]:
        if c>a: parts.append(z[int(a*SR):int(c*SR)+(f if c<D else 0)].copy())
        a=e
    o=parts[0]
    for p in parts[1:]: r=np.linspace(0,1,f)[:,None]; o[-f:]=o[-f:]*(1-r)+p[:f]*r; o=np.concatenate([o,p[f:]])
    return o
out=lambda T:T-sum(min(b,T)-a for a,b in film2_cut.CUTS if a<T)
o=cutup(y); vs=cutup(V)[:len(o)]; tt=np.arange(len(o))/SR; o=o-(.24*np.clip((tt-out(44.9))/.1,0,1)*np.clip((out(64.9)-tt)/.4,0,1))[:,None]*(o-vs); mu=__import__('film2_funk').make(len(o),out,SR,filt,nm,'huss' in sys.argv) if OWN else funk(len(o)) if FK else film2_music.make(len(o)/SR+.01,out,SR,filt,nm)[:len(o)]
e=smooth(np.abs(vs).max(1),int(.3*SR)); e=np.clip(e/.05,0,1); g=1-.72*e; G=float(sys.argv[2]) if len(sys.argv)>2 else .9; mus=mu*g[:,None]*G
def db(z,a,b): z=z[int(a*SR):int(b*SR)].mean(1); return 20*np.log10(np.sqrt((z**2).mean())+1e-7)
for n,a,b in (('rise',out(28.5),out(29.4)),('talk',out(36),out(39)),('fight A',out(45.2),out(47)),('piano',out(53),out(54.8)),('echo',out(56.9),out(59)),('dragon',out(61),out(63.8)),('after scream',out(65.6),out(68))): print('%-13s %5.1f-%5.1f music %5.1f  sounds %5.1f  voice %5.1f'%(n,a,b,db(mus,a,b),db(o-vs[:len(o)],a,b),db(vs,a,b)))
q=[(T,e2) for T,e2 in rep if out(28)<out(T)<out(65)]; print('voice over music:',[round(F(vs,out(T),out(E))-F(mus,out(T),out(E))) for T,E in q])
z=o+mus; z=np.where(np.abs(z)>.75,np.sign(z)*(.75+.2*np.tanh((np.abs(z)-.75)/.2)),z)
np.save(P+'/mus.npy',mu.astype('f4')) if OWN or FK else 0
w=wave.open(P+(('/film2_huss.wav' if 'huss' in sys.argv else '/film2_own.wav') if OWN else '/film2_funk.wav' if FK else '/film2_short.wav'),'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(z,-.97,.97)*32767).astype('<i2').tobytes()); w.close(); print('short',round(len(z)/SR,2))
