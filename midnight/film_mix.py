# Part 1 sound: one song per god, the gods' voices, slow-motion muffling, hits, and silence.
import numpy as np, subprocess, sys, wave
SR=48000; P=sys.argv[1]; D=69.4; N=round(D*SR); rng=np.random.default_rng(2); t=np.arange(N)/SR
def load(f,ss=0,d=None,af=None):
    r=subprocess.run(['ffmpeg','-loglevel','error','-ss',str(ss)]+(['-t',str(d)] if d else [])+['-i',f]+(['-af',af] if af else [])+['-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout; return np.frombuffer(r,'<f4').reshape(-1,2).astype(float).copy()
def lp(x,fc,o=3):
    L=1<<int(np.ceil(np.log2(len(x)))); f=np.fft.rfftfreq(L,1/SR); h=1/np.sqrt(1+(f/fc)**(2*o)); return np.stack([np.fft.irfft(np.fft.rfft(x[:,c],L)*h,L)[:len(x)] for c in (0,1)],1)
def smooth(x,n): c=np.cumsum(np.concatenate([np.zeros(n//2+1),x,np.zeros(n-n//2)])); return (c[n:]-c[:-n])[:len(x)]/n
ramp=lambda a,b:np.clip((t-a)/(b-a),0,1); gate=lambda a,b,x=.02,y=.02:(ramp(a-x,a)*(1-ramp(b-y,b)))[:,None]
def bus(): return np.zeros((N,2))
def put(o,x,T,g=1):
    if x.ndim==1: x=np.stack([x,x],1)
    i=int(T*SR); a=max(0,-i); i=max(0,i); x=x[a:a+N-i]; o[i:i+len(x)]+=x*g
F=P+'/funk/'
M=bus(); put(M,load(F+'funk_2_long_drop.mp3',0,28.9),0); M*=gate(0,28.8,.02,.06); m1=bus(); put(m1,load(F+'funk_1_first_pick.mp3',0,28),31.70-17.42); m1*=gate(28.8,41.93,.05,.12); m3=bus(); put(m3,load(F+'funk_3_hardest_hit.mp3',0,19.5),45.40-9.83); m3*=gate(41.85,54.76,.05,.012); M=M+m1+m3
# slow motion: the music goes under water, then snaps back
slow=(ramp(19.45,19.62)*(1-ramp(21.74,21.8)))[:,None]; M=M*(1-slow)+lp(M,260)*1.2*slow
walk=(ramp(26.46,26.7)*(1-ramp(28.7,28.79)))[:,None]; M=M*(1-.5*walk)+lp(M,900)*.5*walk
gs=(ramp(39.0,39.3)*(1-ramp(41.7,41.93)))[:,None]; M=M*(1-.55*gs)+lp(M,700)*.6*gs
rm=lambda x,a,b:20*np.log10(np.sqrt((x[int(a*SR):int(b*SR)]**2).mean())+1e-7)
G=P+'/gv/'; VO=bus(); duck=np.ones(N)
def say(x,T,g,amt):
    put(VO,x,T,g); e=smooth(np.abs(x).mean(1),14400); e=np.clip(e/(.28*e.max()),0,1); i=int(T*SR); e=e[:N-i]; duck[i:i+len(e)]=np.minimum(duck[i:i+len(e)],1-amt*e)
say(load(G+'voltar.wav'),10.72,1.25,.6); say(load(G+'gorr.wav'),27.75,1.35,.72)
S=load(G+'solon.wav',5.35); S*=np.minimum(1,np.arange(len(S))/(.3*SR))[:,None]; say(S,54.02,1.25,0)
L=load(G+'solon.wav',.35,5.1); L*=np.minimum(1,(len(L)-np.arange(len(L)))/(.35*SR))[:,None]; say(L,60.25,1.15,0)
X=bus(); d=lambda s:np.arange(int(s*SR))/SR
def boom(f0,f1,s,k): q=d(s); return np.sin(2*np.pi*np.cumsum(f1+(f0-f1)*np.exp(-q*12))/SR)*np.exp(-q*k)
def nz(s,lo): q=d(s); n=rng.standard_normal(len(q)); n=np.convolve(n,np.ones(lo)/lo,'same'); return n/np.abs(n).max()
def whoosh(s): q=d(s); return nz(s,14)*(q/s)**3
def crash(s,k): q=d(s); return np.tanh(nz(s,2)*2)*np.exp(-q*k)
wind=lp(np.stack([rng.standard_normal(N),rng.standard_normal(N)],1),420)*(1+.5*np.sin(2*np.pi*.23*t)+.3*np.sin(2*np.pi*.57*t))[:,None]; wind/=np.abs(wind).max(); X+=wind*(.34*(1-ramp(5.4,6.4))+.12*ramp(56.7,57.6)*(1-ramp(67.5,69)))[:,None]
for i in range(9): q=d(.09); put(X,nz(.09,6)*np.exp(-q*45),.5+i*.6,.16)            # steps in the snow
rum=lp(np.stack([rng.standard_normal(N)]*2,1),70); rum/=np.abs(rum).max(); X+=rum*.75*(ramp(8.4,8.8)*(1-ramp(9.6,10.7)))[:,None]
for T,g in ((8.45,.7),(8.75,.6),(9.1,.8)): put(X,boom(80,28,1.6,2.6),T,g)
q=d(.12); put(X,(np.sin(2*np.pi*1900*q)+.6*np.sin(2*np.pi*2900*q))*np.exp(-q*60),12.98,.22); put(X,whoosh(1.2),14.46,.45); put(X,boom(95,30,1.8,2.4),15.66,.6)
put(X,whoosh(.35)[::-1],19.45,.45)
for T in (19.95,20.2,20.95,21.2): put(X,boom(62,42,.4,11),T,.8)
for T,w,g in ((21.8,.8,.9),(31.7,1.0,.8),(34.93,.4,.8),(38.46,.3,1.0),(45.4,1.4,.8),(47.74,.4,.6)): put(X,whoosh(w),T-w,.55); put(X,boom(120,26,2.2,2.0),T,g); put(X,crash(.6,9),T,.26)
sun=sum(np.sin(2*np.pi*f*t*(1+.02*0)+p) for f,p in ((110,0),(164.8,1),(220,2),(329.6,.5))); sun=sun/np.abs(sun).max()*.16*ramp(41.95,45.2)*(1-ramp(45.36,45.4)); X+=sun[:,None]
bz=np.tanh(np.sin(2*np.pi*55*t+3*np.sin(2*np.pi*7*t))*3)*.11*gate(47.76,54.76)[:,0]; X+=lp(np.stack([bz,bz],1),900)
X*=1-gate(54.76,56.68,.01,.01)*1.0                                                    # the king: nothing but his voice
sh=nz(.5,1)*np.exp(-d(.5)*14)+.5*np.sin(2*np.pi*3300*d(.5))*np.exp(-d(.5)*18); put(X,sh,56.68,.5); put(X,crash(.25,22),56.95,.18)
ring=np.sin(2*np.pi*2950*t)*.035*(ramp(56.7,56.8)*(1-ramp(57.6,59.4))); X+=ring[:,None]
hb=boom(58,40,.35,13)
for T in (57.4,57.68,58.55,58.83): put(X,hb,T,.75)
put(X,boom(90,30,1.4,3),60.18,.9); put(X,crash(.4,12),60.18,.22)
for i in range(4): put(X,hb,64.78+1.165*i,.9); put(X,hb,64.78+.28+1.165*i,.6)
tease=bus(); put(tease,load(F+'funk_2_long_drop.mp3',21.2,4.5),65.4); tease=lp(tease,210)*(ramp(65.4,67.6)*(1-ramp(68.7,69.2)))[:,None]
M*=duck[:,None]*np.minimum(1,t/.6)[:,None]*.62; X*=.62; VO*=.66
if '-v' in sys.argv: print('voice over music dB: voltar %.1f  gorr %.1f'%(rm(VO,11.3,14.4)-rm(M,11.3,14.4),rm(VO,28.3,32)-rm(M,28.3,32)))
b=M+X+VO+tease*.55; b=np.tanh(b*1.05)/1.05; b*=np.minimum(1,(D-t)/.15)[:,None]; GN=.89/np.abs(b).max(); b=b*GN
w=wave.open(P+'/film_mix.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((b*32767).astype('<i2').tobytes()); w.close()
for n,a,c in (('city',.5,5),('gods rise',8.5,10.5),('voltar',11.3,14.5),('drop1',15.7,19.4),('slow',19.7,21.7),('impact',21.8,26),('gorr voice',28.3,31.6),('drop2',31.75,38),('sun build',42,45.3),('drop3',45.45,47.6),('beam',47.8,54.7),('gap',54.85,55.0),('Silence',55.0,55.9),('break',56.7,57.3),('fall',60.2,60.5),('solon line',61,65),('end',65.5,68.5)): print(n,'%.0f'%rm(b,a,c),end=' | ')
print()
# ---- extra fight shots, on unused bars of the same songs ----
def extra(f,ss,L,hits):
    m=load(F+f,ss,L+.02)*.62; n=len(m); x=np.zeros((n,2))
    for T,y,g in hits:
        y=np.stack([y,y],1) if y.ndim==1 else y; i=int(T*SR); y=y[:n-i]; x[i:i+len(y)]+=y*g
    return np.tanh((m+x*.62)*1.05)/1.05*GN
def zap(): q=d(.22); return nz(.22,2)*np.exp(-q*26)+.5*np.sign(np.sin(2*np.pi*(900*np.exp(-q*14)+90)*q))*np.exp(-q*22)
def thud(k): return boom(110+k*6,38,.3,14)+.5*crash(.3,26)[:len(d(.3))]
E1=extra('funk_2_long_drop.mp3',28.79,2.33,[(.12+i*.058+.26,zap(),.17) for i in range(30)]+[(0,crash(.5,10),.25)]); E2=extra('funk_1_first_pick.mp3',28.19,2.154,[(j*.5386/4+.2,thud(j%4),.42) for j in range(14)])
# ---- the edit, spliced on the beat ----
import film_cut
f=int(.008*SR); parts=[]
for a,e in film_cut.SEGS:
    z,o0=(E1,100) if 100<=a<110 else (E2,110) if a>=110 else (b,0); parts.append(z[int((a-o0)*SR):int((e-o0)*SR)+f].copy())
o=parts[0]
for p in parts[1:]:
    r=np.linspace(0,1,f)[:,None]; o[-f:]=o[-f:]*(1-r)+p[:f]*r; o=np.concatenate([o,p[f:]])
w=wave.open(P+'/film_edit.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(o,-1,1)*32767).astype('<i2').tobytes()); w.close(); print('edit',round(len(o)/SR,2),round(film_cut.LEN,2))
