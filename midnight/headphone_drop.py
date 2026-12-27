# Demo: weak and quiet -> tinny funk leaking from the headphones -> he puts them on -> full funk with the fight mixed in.
import numpy as np, wave, sys
SR=48000; P=sys.argv[1]+'/'; rng=np.random.default_rng(3); T=lambda d:np.arange(int(d*SR))/SR
def rd(f): w=wave.open(f); return np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float).reshape(-1,2)/32768
def filt(x,lo=None,hi=None):
    X=np.fft.rfft(x,axis=0); f=np.fft.rfftfreq(len(x),1/SR)[:,None]
    if lo: X/=np.sqrt(1+(lo/np.maximum(f,1))**6)
    if hi: X/=np.sqrt(1+(f/hi)**6)
    return np.fft.irfft(X,len(x),axis=0)
fk,fx=rd(P+'mu_funk.wav'),rd(P+'mu_sfx.wav'); BAR=4*60/132; D0=6.0; N=int((D0+19.2)*SR); o=np.zeros((N,2))
def add(x,t,g=1): i=int(t*SR); x=x[:N-i]; o[i:i+len(x)]+=x*g
def cut(a,b): x=fx[int(a*SR):int(b*SR)].copy(); n=int(.05*SR); x[-n:]*=np.linspace(1,0,n)[:,None]; x[:240]*=np.linspace(0,1,240)[:,None]; return x
wind=filt(rng.standard_normal((int(5.7*SR),2)),120,700)*(.5+.4*np.sin(2*np.pi*.35*T(5.7)))[:,None]; wind*=np.minimum(1,np.linspace(0,6,len(wind)))[:,None]; add(wind,0,.16)
for i in range(6):  # tired heartbeat
    for d,g in ((0,.5),(.2,.32)): t=T(.3); add(np.repeat((np.sin(2*np.pi*48*t)*np.exp(-t*13))[:,None],2,1),.4+i*.88+d,g)
leak=filt(fk[int(BAR*SR):int((BAR+3.6)*SR)],1100,4200); leak*=np.linspace(.25,1,len(leak))[:,None]; add(leak,1.7,.16)
t=T(.05); ck=np.repeat((filt(rng.standard_normal((len(t),1)),1500,7000)[:,0]*np.exp(-t*130))[:,None],2,1); add(ck,5.3,1.2); add(ck,5.38,.8)
drop=fk[int(BAR*SR):]; add(drop,D0,.9)
add(cut(3.55,5.6),D0-.03,.9)                                   # powers explode awake
B2=D0+2*BAR; add(cut(9.55,12.4),B2,.75)                        # Voltar's lightning
for k in range(4): add(cut(12.6+[0,.36,.6,1.1][k],13.5+[0,.36,.6,1.1][k]),D0+3*BAR+k*BAR/4-.1,.4)
add(cut(18.6,21.0),D0+4*BAR,.75)                               # god roars in the break
add(cut(21.7,25.3),D0+5*BAR-1.85,.85)                          # slow-motion punch lands on the second drop
add(cut(15.0,18.1),D0+7*BAR-.8,.8)                             # hammer slam
add(cut(9.55,12.4),D0+8*BAR,.6)
o=np.tanh(o*1.15)*np.clip((N/SR-np.arange(N)/SR)/1.0,0,1)[:,None]*.94
w=wave.open(P+'drop.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((o*32767).astype('<i2').tobytes())
for a,b in ((0,1.7),(1.7,5.2),(6,9),(9,12),(12,15),(15,20)): print(a,b,round(20*np.log10(np.sqrt((o[int(a*SR):int(b*SR)]**2).mean())),1),end=' | ')
