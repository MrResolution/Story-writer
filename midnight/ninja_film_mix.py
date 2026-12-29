# Sound of the whole ninja film. No music: voices, places, footsteps, one enormous bell, and a father.
import sys,json
exec(open('fight_sounds.py').read().split('# --- 0:00')[0].replace('D=24.0','D=99.6'))
P=sys.argv[1]; src=open('ninja_mix.py').read(); exec(src[src.index('wind=lambda'):src.index('# 1 the army comes')]); b_=open('ninja_bell.py').read(); exec(b_[b_.index('def bell('):b_.index("if __name__")])
def birds(s,seed):
    r=np.random.default_rng(seed); x=np.zeros(int(s*SR))
    for _ in range(int(s*1.3)):
        f=r.uniform(2600,4600); n=r.integers(2,6); T=r.uniform(0,max(.1,s-.8))
        for k in range(n): t=d(.09); c=np.sin(2*np.pi*np.cumsum(f*(1+.18*np.sin(2*np.pi*t/.09+k)))/SR)*np.sin(np.pi*t/.09)**2*r.uniform(.3,1); i=int((T+k*.12)*SR); c=c[:max(0,len(x)-i)]; x[i:i+len(c)]+=c
    return nm(x)
def laugh(s,seed):
    r=np.random.default_rng(seed); x=np.zeros(int(s*SR))
    for v in range(5):
        f0=r.uniform(210,390); T=r.uniform(0,.25); n=int((s-T)/.17)
        for k in range(n):
            t=d(.13); p=f0*(1.12-.03*k)*(1-.12*t/.13); z=2*((np.cumsum(np.full(len(t),p))*1/SR)%1)-1; z=sum(filt(z,q*.85,q*1.15)*w for q,w in ((760,1),(1250,.6),(2600,.3)))+.25*filt(nz(.13),1500,5000)*np.exp(-t*40); z*=np.sin(np.pi*np.minimum(1,t/.12))**.7*(.9**k); i=int((T+k*.17)*SR); z=z[:max(0,len(x)-i)]; x[i:i+len(z)]+=z
    return nm(x)
def murmur(s): t=d(s); return nm(sum(filt(nz(s),a,b)*(.4+.6*np.abs(np.sin(2*np.pi*f*t+f))) for a,b,f in ((250,600,1.7),(500,1100,2.3),(900,1900,3.1))))*np.minimum(1,np.minimum(t/.4,(s-t)/.4))
def foot(g=1): return nm(filt(nz(.11),180,2600)*np.exp(-d(.11)*42)+.7*np.sin(2*np.pi*95*d(.11))*np.exp(-d(.11)*40))
def heart(T,g): t=d(.5); put(nm(np.sin(2*np.pi*46*t)*(np.exp(-((t-.06)/.035)**2)+.7*np.exp(-((t-.27)/.04)**2))),T,g)
# places
put(wind(4.8),18.5,.07); put(murmur(4.4),18.7,.055); [put(foot(),20.72+i*.449,.13) for i in range(6)]; put(laugh(1.3,4),21.7,.05,.5)
for a,z in ((23.1,29.6),(29.5,37.3),(41.0,46.3),(59.0,64.8),(66.7,69.8),(86.4,92.0),(94.2,97.0)): put(birds(z-a,int(a)),a,.05,.3); put(wind(z-a),a,.045)
put(laugh(1.2,7),26.2,.10,-.4); put(swoosh(.5),27.05,.25); put(bell(92,2.6,.1),27.4,.10)
[put(foot(),35.62+i*.35,.22) for i in range(4)]
# LOUD
put(foot(),37.58,.4); put(bell(),37.6,1.9,0,.6); put(sub(60,24,2.6,.9),37.6,1.0); put(wavehit(2.4),37.62,.75,0,.4); put(punch(.5),37.6,.8); put(rocks(1.6,34),37.9,.32); put(bell(92,4.2,.35),39.1,.75,.3,.5); put(wind(3.2),37.8,.25); put(bell(92,3.0,.2),40.3,.32,-.3,.4)
[put(foot(),41.1+i*.449,.17) for i in range(6)]; put(laugh(1.6,11),42.0,.10,-.5); put(laugh(1.3,12),44.9,.13,.4)
# silence, then it breaks
put(foot(),47.6,.32); heart(47.85,.5); heart(48.5,.6); [put(crack(),T,g,(-1)**i*.35) for i,(T,g) in enumerate(((48.12,.18),(48.4,.27),(48.62,.36),(48.78,.45),(48.9,.55)))]
put(crack(),49.0,1.3); put(bell(61,3.0),49.0,1.25); put(bell(75,2.4),49.03,.8,.4); put(punch(.36),49.0,1.7,0,.6); put(sub(80,20,2.4,1.2),49.0,1.0); put(thunder(3),49.0,.7); put(rocks(2.6,100),49.1,.85,0,.4); put(wavehit(2.2),49.05,.8,0,.4)
r2=np.random.default_rng(5); [put(ding(r2.uniform(260,760),7),50.9+r2.uniform(0,1.1),r2.uniform(.10,.26),r2.uniform(-.7,.7),.3) for _ in range(16)]; put(rocks(1.4,40),51.0,.4)
put(rocks(1.4,8),52.2,.14); put(murmur(2.4),52.2,.05); put(wind(4.4),54.6,.24); put(sub(44,38,4.3,.1),54.7,.32); put(fire(4.2),54.7,.12); put(power(.8),57.6,.42); put(sub(60,28,1.2,3),57.9,.35)
# fathers
[put(step(),61.25+i*.4167,.55+.05*i) for i in range(5)]; put(aura(2.2),64.7,.24); [put(zap(.3),65.0+i*.26,.2,(-1)**i*.5) for i in range(6)]
[put(foot(),66.8+i*.52,.24) for i in range(6)]; put(laugh(2.2,21),67.0,.09,-.4); put(laugh(1.6,22),68.0,.07,.5)
put(swoosh(.6),69.65,.85,-.4); put(charge(1.75),69.75,.55); [put(zap(.35),69.9+i*.22,.24,-.3) for i in range(7)]; put(sub(50,64,1.6,.2),69.8,.35)
put(ring(),71.55,1.0,0,.5); put(punch(.55),71.55,1.2,0,.4); put(sub(70,26,1.6,1.8),71.55,.8); put(thunder(1.8),71.56,.45); put(aura(3.1),71.7,.22); put(fire(3.0),71.8,.16)
put(swoosh(.25),74.55,.6); put(punch(.36),74.75,1.8,0,.7); put(punch(.8),74.75,1.1); put(sub(78,20,2.2,1.4),74.75,1.1); put(thunder(2.6),74.76,.85,0,.4); put(wavehit(2.2),74.8,.85,0,.4); put(rocks(1.8,70),74.9,.7,-.3); put(punch(.7),75.75,.8,-.6); put(rocks(1.0,40),75.8,.6,-.6)
put(rocks(1.2,14),76.4,.2); put(fire(2.6),76.3,.14); put(wind(2.6),76.3,.10); put(fire(3.2),78.9,.24); put(aura(3.2),78.9,.22); put(power(3.0),78.95,.30); put(wind(3.2),78.9,.16)
heart(82.05,.5); heart(82.6,.45); put(step(),83.65,.55); put(murmur(2.6),83.4,.07); put(power(.5)[::-1],86.0,.3); put(nm(sum(np.sin(2*np.pi*f*d(1.2))*np.exp(-d(1.2)*3) for f in (1318,1760,2637))),86.2,.10); put(swoosh(.5),89.6,.2)
# the forge all night, and dawn
put(fire(2.4),91.95,.30); [(put(ding(1430+60*(k%2),6),92.465+k*.62,.5,.05,.3),put(punch(1.5),92.465+k*.62,.25)) for k in range(3)]; put(bell(92,1.6,.1),93.5,.12)
put(foot(),97.33,.25); put(bell(92,3.2,.8),97.35,1.0,0,.5); put(sub(56,28,1.8,1.4),97.35,.45)
def verb(x,t=2.2,lo=90,hi=4200):
    n=int(t*SR); o=[]
    for c in (0,1): ir=filt(rng.standard_normal(n)*np.exp(-6.9*np.arange(n)/SR/t),lo,hi); ir/=np.sqrt((ir**2).sum()); L=1<<int(np.ceil(np.log2(len(x)+n))); o.append(np.fft.irfft(np.fft.rfft(x[:,c],L)*np.fft.rfft(ir,L),L)[:len(x)])
    return np.stack(o,1)
y=np.tanh((M+verb(W)*.7)*.95); t=np.arange(N)/SR
hush=np.clip((47.62-t)/.35,0,1); hush=np.where(t<47.27,1,np.where(t<47.75,hush,1)); y*=hush[:,None]
fb=np.load(P+'/fight_bed.npy'); n=min(len(fb),int(18.55*SR)); y[:n]+=fb[:n]*np.clip((18.55-t[:n])/.25,0,1)[:,None]
import ninja_voice
V=np.zeros((N,2)); duck=np.ones(N); mouth={k:[0]*int(D*24+3) for k in 'BTRDK'}; rep=[]
for T,k,g in ((.2,'H1',1.4),(2.85,'H2',1.4),(8.98,'H3',1.3),(12.7,'H4',1.2),(15.38,'N1',1.2),(18.72,'N2',1.1),(20.75,'N2b',1.1),(23.4,'B1',1.1),(27.2,'N3',1.1),(29.7,'T1',1.1),(35.6,'N4',1.1),(41.15,'B3',1.15),(46.05,'N5a',1.05),(49.45,'N5b',1.3),(52.3,'T2',1.15),(54.9,'T3',1.3),(59.3,'B2',1.2),(61.5,'R1',1.3),(65.0,'R1b',1.25),(66.9,'N7',1.1),(72.15,'D1',1.35),(76.4,'R2',1.2),(79.0,'N9',1.2),(82.2,'K1',1.15),(83.05,'T4',1.15),(86.4,'D2',1.15),(90.0,'D3',1.15),(92.2,'N10',1.1),(94.35,'N10b',1.1)):
    x,qa,qb=ninja_voice.line(k); i=int(T*SR); x=x[:N-i]*g; V[i:i+len(x)]+=x[:,None]; e=ninja_voice.smooth(np.abs(x),int(.22*SR)); e=np.clip(e/(.12*np.abs(x).max()),0,1); duck[i:i+len(x)]=np.minimum(duck[i:i+len(x)],1-(.8 if k in ('H1','H2','H3','N5b','T3','R1','D1') else .62)*e); dur=(np.where(e>.5)[0][-1])/SR; rep.append((T,round(T+dur,2),k))
    if k[0] in mouth:
        q=ninja_voice.smooth(np.abs(x),int(.045*SR)); q/=np.percentile(q[q>.02*q.max()],92)
        for f in range(int(T*24),int((T+dur)*24)+1):
            j=int((f/24-T)*SR)
            if 0<=j<len(q): mouth[k[0]][f]=round(float(min(1,q[j])),2)
json.dump(mouth,open('ninja_mouth.json','w')); duck=ninja_voice.smooth(duck,int(.08*SR)); y=y*duck[:,None]
print('overlaps',[(a[2],b[2]) for a,b in zip(rep,rep[1:]) if a[1]>b[0]+.02]); db=lambda z,a,b:20*np.log10(np.sqrt((z[int(a*SR):int(b*SR)]**2).mean())+1e-6)
print(' '.join('%s %.1f-%.1f %+d'%(k,a,b,db(V,a,b)-db(y,a,b)) for a,b,k in rep))
y=np.tanh((y+V)*1.0); y*=(np.clip(t/.1,0,1)*np.clip((D-t)/.3,0,1))[:,None]
w=wave.open(P+'/ninja_film.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y,-.97,.97)*32767).astype('<i2').tobytes()); w.close(); print('ok')
