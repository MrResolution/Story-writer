# Fight clip sound: the funk, muffled in bullet time and cut dead at the end, plus the gods' voices and hits.
import numpy as np, subprocess, sys, wave
SR=48000; P=sys.argv[1]; T0=10.9; D=22.7; N=int(D*SR); rng=np.random.default_rng(2)
def load(f,ss=0,t=None):
    r=subprocess.run(['ffmpeg','-loglevel','error','-ss',str(ss)]+(['-t',str(t)] if t else [])+['-i',f,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout; return np.frombuffer(r,'<f4').reshape(-1,2).astype(float).copy()
def lp(x,fc):
    X=np.fft.rfft(x,axis=0); f=np.fft.rfftfreq(len(x),1/SR); return np.fft.irfft(X*(1/np.sqrt(1+(f/fc)**6))[:,None],len(x),axis=0)
t=T0+np.arange(N)/SR; ramp=lambda a,b:np.clip((t-a)/(b-a),0,1)
m=load(P+'/funk/funk_2_long_drop.mp3',T0,D)[:N]; m=np.pad(m,((0,N-len(m)),(0,0)))
slow=(ramp(19.45,19.62)*(1-ramp(21.74,21.8)))[:,None]; mu=m*(1-slow)+lp(m,260)*1.15*slow
walk=(ramp(26.46,26.7)*(1-ramp(28.7,28.79)))[:,None]; mu=mu*(1-.6*walk)+lp(m,900)*.6*walk
o=np.zeros((N,2))
def put(x,T,g):
    if x.ndim==1: x=np.stack([x,x],1)
    i=int((T-T0)*SR); a=max(0,-i); i=max(0,i); x=x[a:a+N-i]; o[i:i+len(x)]+=x*g; return i,len(x)
V=load(P+'/gv/voltar.wav'); G=load(P+'/gv/gorr.wav'); S=load(P+'/gv/solon.wav',5.35); S*=np.minimum(1,np.arange(len(S))/(.25*SR))[:,None]
duck=np.ones(N)
def dk(x,T,amt):
    e=np.convolve(np.abs(x).mean(1),np.ones(9600)/9600,'same'); e=np.clip(e/(.35*e.max()),0,1); i=int((T-T0)*SR); a=max(0,-i); i=max(0,i); e=e[a:a+N-i]; duck[i:i+len(e)]=np.minimum(duck[i:i+len(e)],1-amt*e)
put(V,10.95,1.15); dk(V,10.95,.45); put(G,26.95,1.5); dk(G,26.95,.62)
d=lambda s:np.arange(int(s*SR))/SR
def boom(f0,f1,s,k): q=d(s); return np.sin(2*np.pi*np.cumsum(f1+(f0-f1)*np.exp(-q*12))/SR)*np.exp(-q*k)
def whoosh(s): q=d(s); n=rng.standard_normal(len(q)); n=np.convolve(n,np.ones(14)/14,'same'); return n/np.abs(n).max()*(q/s)**3
put(whoosh(1.1),14.56,.4); put(boom(95,30,1.8,2.4),15.66,.55); put(whoosh(.35)[::-1],19.45,.4)
for T in (19.95,20.2,20.95,21.2): put(boom(62,42,.4,11),T,.75)
put(whoosh(.8),21.0,.6); put(boom(120,26,2.4,1.9),21.8,.8); q=d(.5); put(np.tanh(rng.standard_normal(len(q))*2)*np.exp(-q*11),21.8,.28)
stop=(1-ramp(31.69,31.705))
mu*=duck[:,None]*stop[:,None]*np.minimum(1,(t-T0)/.5)[:,None]*.62
b=mu+o*.62*np.where(t<31.7,1,1-ramp(31.7,31.9))[:,None]; o[:]=0; put(S,31.1,1.0); put(boom(60,24,.5,9),31.7,.22); b+=o*.8
v0=np.zeros((N,2)); o=v0; put(V,10.95,1.15*.62); put(G,26.95,1.5*.62); rr=lambda x,a,c:20*np.log10(np.sqrt((x[int((a-T0)*SR):int((c-T0)*SR)]**2).mean())+1e-6); print('voice over music dB: voltar %.1f gorr %.1f'%(rr(v0,11.5,14.8)-rr(mu,11.5,14.8), rr(v0,27.5,31.5)-rr(mu,27.5,31.5)))
b=np.tanh(b*1.05)/1.05; b*=np.minimum(1,(D-np.arange(N)/SR)/.12)[:,None]; b=b/np.abs(b).max()*.89
w=wave.open(P+'/beat_mix.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((b*32767).astype('<i2').tobytes()); w.close()
r=lambda a,c:'%.0f'%(20*np.log10(np.sqrt((b[int((a-T0)*SR):int((c-T0)*SR)]**2).mean())+1e-6))
print('voltar',r(11.5,14.8),'drop',r(15.7,19.4),'slow',r(19.7,21.7),'impact',r(21.8,24),'walk',r(26.6,28.7),'gorr',r(28.8,31.6),'silence gap',r(31.95,32.05),'word',r(32.1,32.9),'end',r(33.3,33.6))
