# Music, sounds and voices for "I Never Gave You Tears". Everything is timed from robot_plan.json. All music is original.
import json,sys,os
PL=json.load(open('robot_plan.json')); SH={s[0]:(s[2],s[3]) for s in PL['shots']}; LN={l[0]:(l[2],l[3]) for l in PL['lines']}; END=PL['shots'][-1][3]
exec(open('fight_sounds.py').read().split('# --- 0:00')[0].replace('D=24.0','D=%f'%(END+.05)).split('\nput(power(3.0),0')[0]); P=sys.argv[1]
a_=open('ninja_film_mix.py').read(); exec(a_[a_.index('def birds('):a_.index('# places')])
MU=np.zeros((N,2)); FX=(M,W); A=lambda k:SH[k][0]; Z=lambda k:SH[k][1]; hz=lambda n:440*2**((n-69)/12)
def pm(x,T,g=1,pan=0):
    i=int(T*SR); x=x[:max(0,N-i)]; MU[i:i+len(x)]+=np.stack([x*np.cos((pan+1)*np.pi/4),x*np.sin((pan+1)*np.pi/4)],1)*g*1.3
C_={}
def piano(n,s=2.6,v=1):
    k=(n,s,round(v,1)); 
    if k not in C_:
        t=d(s); f=hz(n); x=sum(np.sin(2*np.pi*f*h*np.sqrt(1+.0004*h*h)*t+h)*np.exp(-t*(1.1+.55*h+f/900))*(v**(.35*h))/h**1.25 for h in range(1,9) if f*h<9000); x+=.05*filt(nz(s),500,3000)*np.exp(-t*60); C_[k]=x*np.minimum(1,t/.004)*np.minimum(1,(s-t)/.15)*.3*v
    return C_[k]
def box_(n,s=2.4): t=d(s); f=hz(n); return (np.sin(2*np.pi*f*t)*np.exp(-t*2.6)+.35*np.sin(2*np.pi*f*3.01*t)*np.exp(-t*6)+.12*np.sin(2*np.pi*f*6.2*t)*np.exp(-t*14))*np.minimum(1,t/.002)*.25
def pad(ns,s,br=1400,g=1):
    t=d(s); o=np.zeros((len(t),2))
    for n in ns:
        for c,dt in ((0,-.06),(1,.06)):
            f=hz(n+dt); ph=(f*t+.003*np.sin(2*np.pi*4.7*t+n)*f/6+n*.37+c*.2)%1; o[:,c]+=2*ph-1
    e=np.minimum(1,np.minimum(t/min(1.2,s*.35),(s-t)/min(1.0,s*.3))); return np.stack([filt(o[:,c],60,br,2) for c in (0,1)],1)*e[:,None]*.05*g
def pads(ns,T,s,br=1400,g=1): x=pad(ns,s,br,g); i=int(T*SR); x=x[:max(0,N-i)]; MU[i:i+len(x)]+=x
def pluck(n,s=.5): t=d(s); f=hz(n); return sum(np.sin(2*np.pi*f*h*t)*np.exp(-t*(7+3*h))/h for h in range(1,6))*.22*np.minimum(1,t/.003)
def brass(ns,s,g=1): x=pad(ns,s,2600,1.5*g); t=d(s); return x*(1+.25*np.sin(2*np.pi*5.2*t)*np.minimum(1,t/1.5))[:,None]
taiko=lambda g=1:nm(sub(120,44,1.0,5)+.35*nm(filt(nz(1.0),90,900)*np.exp(-d(1.0)*22)))*g
CH={'C':(48,64,67,72),'G':(43,62,67,71),'Am':(45,60,64,69),'F':(41,60,65,69),'Em':(40,59,64,67),'Dm':(38,62,65,69),'E':(40,59,64,68)}
# the theme: seven notes that come back in every part of the story
TH=[(0,67),(1,72),(2,76),(3.5,74),(4,72),(5,69),(6,67)]
def theme(T,b,f,g=1,tr=0,n=7,pan=0): [pm(f(m+tr),T+q*b,g,pan) for q,m in TH[:n]]
def arp(T,E_,seq,b,g=.8,f=piano):
    i=0
    while T+i*b*4<E_-.2:
        c=CH[seq[i%len(seq)]]; t0=T+i*b*4; pm(piano(c[0],3.2,.8),t0,g*.8,-.1)
        for j,k in enumerate((1,2,3,2,1,2,3,2)):
            if t0+j*b/2<E_-.1: pm(f(c[k]),t0+j*b/2,g*(.42 if j%2 else .55),.25-.06*j)
        i+=1
# ---- music ----
pads((45,57,64),0,Z('H')+.4,700,1.5); [pm(piano(n,3,.7),t,.75) for t,n in ((.0,69),(1.5,72),(3.0,76),(4.3,71))]
b=.42; arp(A('title')+.1,A('wake')-.1,['C','G','Am','F'],b,.95); theme(A('title')+.3,b*1.6,lambda n:box_(n+12),.5); theme(A('build')+.4,.3,lambda n:box_(n+12),.5); pads((48,60,64,67),A('title'),A('build')-A('title')+1,1000,.7); pads((53,60,65,69),A('build'),3.4,1300,.9)
arp(A('wake')+1.0,A('klass')-.2,['F','C','Dm','G'],.4,.62); [pm(pluck(n+12),A('gentle')+i*.4,.5,(-1)**i*.3) for i,n in enumerate((65,69,72,69,67,71,74,71,72))]; pads((53,60,65),A('gentle'),4.2,1200,.7)
t=A('klass')+.1; i=0
while t<LN['P4'][0]-.1: pm(pluck((48,55,52,55)[i%4]),t,.7,-.2); pm(pluck((64,67,72,67)[i%4]),t+.17,.45,.3); t+=.34; i+=1
pads((45,57,60,64),LN['P4'][0],A('arm')+1.0-LN['P4'][0],800,1.0); h=A('arm')+1.05; pads((38,45,53,57),h+.2,A('star')-h+.3,700,1.2); [pm(piano(n,3,.6),LN['R2'][0]+.2+i*.7,.7) for i,n in enumerate((69,65,62,57))]
theme(A('star')+.5,.42,lambda n:box_(n+12),.75); pads((48,55,64,67),A('star'),Z('star')-A('star')+.4,1100,1.0)
T0=A('leak')+.2; E0=A('sky')+.3; [pm(piano(m,3.4,.7),T0+q*.62+k*7*.62,.95,.1) for k in (0,1) for q,m in TH if T0+q*.62+k*7*.62<E0-.3]; [(pm(piano(c[0],3.6,.7),T0+i*1.86,.7,-.2),pm(piano(c[2]-12,3.6,.6),T0+i*1.86+.62,.5)) for i,c in enumerate((CH['Am'],CH['F'],CH['C'],CH['G'],CH['Am'],CH['F'])) if T0+i*1.86<E0-.6]; pads((45,57,64),T0,E0-T0,600,.8)
# danger
S0=A('sky')+.9; pads((33,45,52),S0,A('run')-S0+.3,500,2.0); t=LN['F11'][0]-.2; i=0; b=.2
while t<A('search'):
    c=((45,57),(41,53),(38,50),(40,52))[(i//16)%4]; up=min(1,(t-LN['F11'][0]+1)/6); q=pluck(c[0]+(12 if i%4==2 else 0),.35); pm(filt(np.tanh(q*3),50,900+1500*up),t,.55+.3*up,-.2 if i%2 else .2)
    if i%8==0: pm(taiko(),t,.45+.35*up)
    if i%8==5: pm(taiko(.6),t,.35+.2*up,.3)
    if i%16==0: pads((c[1],c[1]+7,c[1]+12),t,3.4,1500,.9+.5*up)
    t+=b; i+=1
pads((33,45,46),A('search'),Z('search')-A('search')+.4,420,2.0); theme(A('found')+.6,.55,lambda n:box_(n+12),.55,-3 if False else 0); pads((45,52,60,64),A('found'),Z('found')-A('found')+.3,800,1.2)
r0=A('roof'); rl=Z('roof')-r0; u=d(rl)/rl; pm(nm(filt(nz(rl),200,6000)*u**3),r0,.5); pads((40,52,56,59),r0,rl+.1,1800,1.4); [pm(taiko(.5+.5*k),r0+rl*(1-(1-k)**1.0),.7*k+.1) for k in np.linspace(.2,.97,13)]
# the giant: the theme, as big as it gets
g0=A('giant'); gl_=Z('giant')-g0; x=brass((36,48,60,64,67),gl_/2+.1); i=int(g0*SR); MU[i:i+len(x)]+=x*2.6; x=brass((41,53,60,65,69),gl_/2+.5); i=int((g0+gl_/2)*SR); MU[i:i+len(x)]+=x*2.4
for q,m in TH: x=brass((m,m+12),1.0); i=int((g0+.1+q*.62)*SR); x=x[:max(0,N-i)]; MU[i:i+len(x)]+=x*2.4; pm(piano(m+12,2.4,1),g0+.1+q*.62,.8)
[pm(taiko(),g0+k*.62,1.3 if k%2==0 else .8,(-1)**k*.2) for k in range(8)]; [pm(taiko(.5),g0+.31+k*.62,.6,.3) for k in range(7)]
pads((53,60,65,69),A('fade'),Z('fade')-A('fade')+.4,1200,1.2); theme(A('fade')+.3,.5,lambda n:box_(n+12),.6); pads((45,57,60,64),A('sorry'),Z('sorry')-A('sorry')+.4,900,1.2); [pm(piano(n,3.4,.7),A('sorry')+.2+i*.62,.8) for i,n in enumerate((64,69,72,71,69,64))]
T0=A('cryy')+.4; E0=A('dad')+.85; [pm(piano(m,3.6,.65),T0+q*.75+k*5.6,.95*(1-.35*k)) for k in (0,1) for q,m in TH if T0+q*.75+k*5.6<E0-.25]; [pm(piano(c[0],3.8,.7),T0+i*2.2,.7,-.2) for i,c in enumerate((CH['F'],CH['C'],CH['Am'],CH['Dm'])) if T0+i*2.2<E0-.5]; pads((41,53,60),T0,E0-T0,600,.8)
DD=LN['D1'][0]; [pm(box_(m+12,3),DD-1.25+q*.5,.62) for q,m in TH]; pads((48,55,60,64,67),DD-1.2,Z('dad')-DD+1.6,1000,1.3); x=piano(48,4,.8); pm(x,DD,.8); pm(piano(76,4,.8),LN['F16'][0]+.45,.7)
f0=A('follow')+.75; pads((48,60,64,67,72),f0-.1,END-f0,1700,1.5); theme(f0,.26,lambda n:box_(n+12),.75); pm(piano(36,3,1),f0,.9)
# ---- sounds ----
beep=lambda f,s=.12: np.sin(2*np.pi*f*d(s))*np.minimum(1,np.minimum(d(s)/.006,(s-d(s))/.02))*.5
servo=lambda s=.35,f=420: nm(filt(2*((np.cumsum(f*(1+.5*np.sin(np.pi*d(s)/s)))/SR)%1)-1,300,3800)*np.sin(np.pi*d(s)/s)**.6)
clank=lambda s=.6: nm(sum(np.sin(2*np.pi*f*d(s))*np.exp(-d(s)*k) for f,k in ((523,9),(1187,12),(1980,16),(2911,22),(4120,30)))+.6*filt(nz(s),800,7000)*np.exp(-d(s)*50))
thud=lambda: nm(sub(110,38,.7,7)+.5*nm(filt(nz(.7),80,900)*np.exp(-d(.7)*18)))
crick=lambda s: nm(np.sin(2*np.pi*4300*d(s))*(np.sin(2*np.pi*21*d(s))>.2)*(np.sin(2*np.pi*1.3*d(s))>-.2))
def fr(k,g,e=.4): put(fire(Z(k)-A(k)+e),A(k),g,0,.1); put(nm(filt(nz(Z(k)-A(k)+e),40,260)),A(k),g*.45)
fire=globals().get('fire') or (lambda s: nm(filt(nz(s),70,900)*.7+sum(np.roll(filt(nz(s)*(rng.random(int(s*SR))>.9995),900,9000),i) for i in (0,7,19))*22))
def fire(s):
    x=nm(filt(nz(s),60,700))*.8
    for _ in range(int(s*16)): i=int(rng.uniform(0,max(.05,s-.1))*SR); q=d(rng.uniform(.008,.04)); e=filt(rng.standard_normal(len(q)),900,8000)*np.exp(-q*110)*rng.uniform(.2,1); e=e[:max(0,len(x)-i)]; x[i:i+len(e)]+=e*.35
    return nm(x)*np.minimum(1,np.minimum(d(s)/.3,(s-d(s))/.3))[:int(s*SR)]
for k,g in (('H',.20),('fire',.17),('search',.24),('found',.17),('roof',.26),('giant',.20),('fade',.13),('sorry',.12),('cryy',.08)): fr(k,g)
[put(foot(1),.35+k*1.013,.30) for k in range(5)]; [put(servo(.3,260),.1+k*1.013,.05) for k in range(5)]; [put(beep(1250,.09),t,.30) for t in (.5,1.6,2.7,3.6,4.4)]; put(swoosh(.7),Z('H')-.5,.25)
put(birds(Z('title')-A('title')+.4,3),A('title'),.05); put(murmur(4.2),A('title')+.2,.06); [put(beep(f,.07),A('title')+t,.06,p) for t,f,p in ((1.2,1400,.4),(1.35,1800,.4),(2.6,1100,-.4),(2.75,1600,-.4))]; put(wind(5) if 'wind' in globals() else nm(filt(nz(5),120,700)),A('heart'),.06); [heart(A('heart')+.5+k*.87,.34) for k in range(4)]
put(servo(.5,300),A('build')+.8,.10); put(clank(.5),A('build')+2.12,.38); heart(A('build')+2.3,.6); put(nm(sum(np.sin(2*np.pi*f*d(1.4))*np.exp(-d(1.4)*3) for f in (880,1318,1760))),A('build')+2.14,.12)
[put(beep(f,.08),A('wake')+t,.24) for t,f in ((.55,660),(.72,880),(.86,1318),(.98,1760))]; [put(servo(.22,500),A('wake')+1.0+k*.28,.07,.2) for k in range(5)]; put(servo(.3,380),LN['P2'][0]-.25,.08); put(crick(Z('wake')-A('wake')),A('wake'),.012,.5)
put(birds(Z('gentle')-A('gentle')+.5,8),A('gentle'),.08,.3); put(servo(.6,340),A('gentle')+1.1,.06); [put(beep(f,.07),LN['P3'][1]-.05+t,.2) for t,f in ((0,1046),(.09,1568))]
put(murmur(Z('klass')-A('klass')),A('klass'),.05); [put(laugh(1.5,s_),LN['R1'][1]-.35+k*.18,.13,p) for k,(s_,p) in enumerate(((4,-.6),(9,.5),(15,.1),(21,-.2)))]; put(servo(.7,240)[::-1],LN['P4'][1]-.2,.08)
put(servo(.6,150),A('arm')+.15,.22,-.3); put(swoosh(.35),h-.3,.5,-.2); put(thud(),h,1.0); put(clank(.9),h,.85,.1,.4); [put(zap(.25),h+.03+k*.22,.22,.1) for k in range(4)]; [put(clank(.35),h+.42+k*.17,.34-.1*k,-.3) for k in range(3)]; put(laugh(1.4,33),h+1.0,.07,-.5); put(laugh(1.2,34),LN['R2'][1],.06,.5)
[put(foot(),A('star')+.05+k*.2,.10,-.4) for k in range(5)]; s_=LN['L1'][0]+1.55; put(nm(sum(np.sin(2*np.pi*f*d(1.6))*np.exp(-d(1.6)*3) for f in (1318,1760,2637,3520))),s_,.22,-.1,.5); [put(beep(f,.08),s_+.35+t,.18) for t,f in ((0,1046),(.1,1318),(.2,1760))]; put(birds(3,41),A('star')+1,.03,.5)
put(crick(Z('leak')-A('leak')+.4),A('leak'),.018,.5); put(servo(.8,330),LN['P6'][0]+.35,.08); [put(beep(f,.09),LN['F10'][1]+t,.16) for t,f in ((0,1318),(.12,1760))]
put(crick(1.6),A('sky'),.016,.5); siren=nm(np.sin(2*np.pi*np.cumsum(620+190*np.sin(2*np.pi*.42*d(9)))/SR))*np.minimum(1,d(9)/3); put(filt(siren,200,1500),A('sky')+1.3,.055,.5,.8); put(filt(fire(Z('sky')-A('sky')),60,500),A('sky'),.10,-.2)
[put(foot(),A('run')+k*.285,.42,(-1)**k*.2) for k in range(9)]; [put(clank(.12),A('run')+.13+k*.285,.09,.3) for k in range(8)]; put(murmur(Z('fire')-A('run')),A('run'),.08)
put(servo(.6,140),LN['T1'][0]-.2,.14,-.3); put(beep(220,.35),LN['T1'][0]-.32,.3,-.3); [put(beep(880,.09),LN['P9'][0]-.3+t,.2) for t in (0,)]; [put(foot(),LN['P9'][1]+.55+k*.48,.3) for k in range(4)]
[put(foot(),A('search')+.2+k*.45,.26,.2) for k in range(4)]; put(servo(.4,420),A('search')+.9,.09); put(rocks(1.4,14),A('search')+1.7,.25,-.5); [put(beep(1100,.08),t,.18) for t in (A('search')+.4,A('found')+1.0,A('found')+3.6)]; put(servo(.5,260),A('found')+.3,.10); put(rocks(1.2,10),A('found')+2.4,.18,.5)
k0=LN['P12'][0]; put(crack(),r0+.15,.8) if 'crack' in globals() else put(rocks(.6,30),r0+.1,.9); put(rocks(k0-r0+.6,70),r0+.2,.75); put(thunder(1.6),r0+.2,.4); put(power(max(1,Z('roof')-k0)),k0,.6); put(aura(max(1,Z('roof')-k0)),k0,.25); heart(k0+.15,.9); heart(k0+.75,.9); heart(k0+1.3,1.0)
put(punch(.4),g0,1.5,0,.5); put(thunder(3),g0,.8); put(wavehit(2.2),g0+.02,.8); put(sub(70,22,2.6,1.0),g0,.9); put(rocks(2.4,80),g0+.2,.55); put(servo(1.4,70),g0+.3,.30); put(step(),g0+1.75,.9); put(clank(1.0),g0+1.85,.35,0,.6); put(aura(gl_),g0,.2)
[put(nm(np.sin(2*np.pi*f*d(1.0))*np.exp(-d(1.0)*4)),A('fade')+.2+k*.21,.05,(-1)**k*.5,.6) for k,f in enumerate((2637,2093,1760,1568,1318,1046,880,784))]; put(servo(.6,320),A('fade')+.6,.08)
bt=[A('cryy')+.6]; gp=1.15
while bt[-1]+gp<A('dad')+.3: bt.append(bt[-1]+gp); gp*=1.13
[put(beep(1250,.09),t,.22) for t in bt]; put(servo(1.0,200)[::-1],LN['P15'][1],.07); put(beep(620,.10),A('dad')+.45,.2); put(servo(.9,180)[::-1],A('dad')+.8,.16); put(beep(311,.5)*np.exp(-d(.5)*3),A('dad')+.92,.25)
heart(DD-1.2,.45); heart(DD-.35,.55); heart(DD+.6,.5); put(nm(filt(nz(1.2),1500,7000))*np.minimum(1,d(1.2)/.6)*np.exp(-d(1.2)*1.5),DD-.9,.03)
[put(beep(f,.09),A('follow')+t,.30) for t,f in ((.75,1318),(.92,1318),(1.07,1760),(1.2,2093))]; put(nm(filt(nz(.4),300,5000))*(rng.random(int(.4*SR))>.5),A('follow')+.75,.05); heart(A('follow')+1.6,.4); heart(A('follow')+2.5,.35)
# ---- mix ----
def verb(x,t=2.2,lo=90,hi=4600):
    n=int(t*SR); o=[]
    for c in (0,1): ir=filt(rng.standard_normal(n)*np.exp(-6.9*np.arange(n)/SR/t),lo,hi); ir/=np.sqrt((ir**2).sum()); L=1<<int(np.ceil(np.log2(len(x)+n))); o.append(np.fft.irfft(np.fft.rfft(x[:,c],L)*np.fft.rfft(ir,L),L)[:len(x)])
    return np.stack(o,1)
tt=np.arange(N)/SR; zero=A('dad')+.95; hush=np.where(tt<zero,1,np.clip((tt-(DD-1.35))/.1,0,1)); hush=ninja_smooth(hush) if 'ninja_smooth' in globals() else np.convolve(hush,np.ones(1200)/1200,'same')
dry=M+verb(W)*.6; mus=MU+verb(MU,2.8)*.42; mus/=1.0; mus*=hush[:,None]; keep=np.where((tt>zero)&(tt<zero+.6),1,hush); dry*=np.maximum(keep,.0)[:,None]
VO=np.zeros((N,2)); duck=np.ones(N)
if os.path.exists('robot_voice.json') and '--novoice' not in sys.argv:
    import robot_voice; VO,duck=robot_voice.lay(PL,N,SR)
y=np.tanh((mus*1.25*(duck**1.0)[:,None]+dry*(duck**.7)[:,None])*.74)+VO; y=np.tanh(y*1.02); y*=(np.clip(tt/.04,0,1)*np.clip((END-tt)/.3,0,1))[:,None]
BG=np.tanh((mus*1.25*duck[:,None]+dry*(duck**.7)[:,None])*.74); LV=lambda z,a,b:20*np.log10(np.sqrt((z[int(a*SR):int(b*SR)]**2).mean())+1e-6); print('voice over background dB:',' '.join('%s%+d'%(k,LV(VO,*v)-LV(BG,*v)) for k,v in LN.items()))
w=wave.open(P+'/robot.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y,-.97,.97)*32767).astype('<i2').tobytes()); w.close()
db=lambda z,a,b:20*np.log10(np.sqrt((z[int(a*SR):int(b*SR)]**2).mean())+1e-6); print(' '.join('%s m%+d f%+d'%(k,db(mus,*v),db(dry,*v)) for k,v in SH.items()))
