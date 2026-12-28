# Dad's fight, sounds only: power, thunder, punches, stone, sound waves, a beam clash. No music.
import numpy as np, wave, sys, subprocess
SR=48000; rng=np.random.default_rng(12); D=24.0; N=int(D*SR); M=np.zeros((N,2)); W=np.zeros((N,2)); d=lambda s:np.arange(int(s*SR))/SR
def filt(x,lo=0,hi=20000,o=2):
    L=1<<int(np.ceil(np.log2(len(x)+1))); f=np.fft.rfftfreq(L,1/SR); h=1/np.sqrt(1+(f/hi)**(2*o)); h=h/np.sqrt(1+(lo/np.maximum(f,1e-3))**(2*o)) if lo else h; return np.fft.irfft(np.fft.rfft(x,L)*h,L)[:len(x)]
nz=lambda s:rng.standard_normal(int(s*SR)); nm=lambda x:x/(np.abs(x).max()+1e-9); env=lambda t,a,k:np.minimum(1,t/a)*np.exp(-t*k)
def put(x,T,g=1,pan=0,wet=.25):
    i=int(T*SR); x=x[:N-i]; s=np.stack([x*np.cos((pan+1)*np.pi/4),x*np.sin((pan+1)*np.pi/4)],1)*g*1.3; M[i:i+len(x)]+=s; W[i:i+len(x)]+=s*wet
def sub(f0,f1,s,k): t=d(s); return np.sin(2*np.pi*np.cumsum(f1+(f0-f1)*np.exp(-t*13))/SR)*np.exp(-t*k)
def punch(big=1): t=d(.9); a=sub(130*big,34,.9,5.5); c=filt(nz(.9),700,5200)*np.exp(-t*48); b=filt(nz(.9),70,520)*np.exp(-t*15); return nm(np.tanh((a+.7*nm(c)+.8*nm(b))*1.9))
def thunder(s=3): t=d(s); cr=sum(np.where(t>q,filt(nz(s),1100,9500)*np.exp(-np.maximum(0,t-q)*(26-4*i)),0)*g for i,(q,g) in enumerate(((0,1),(.05,.8),(.11,.6),(.2,.4)))); r=filt(nz(s),24,190,3)*env(t,.05,1.35)*(1+.6*np.sin(2*np.pi*2.7*t)); return nm(nm(cr)*.8+nm(r))
def zap(s=.5): t=d(s); sq=np.sign(np.sin(2*np.pi*(62+9*np.sin(2*np.pi*31*t))*t)); g=(rng.random(int(s*120)+1)>.35).astype(float); g=np.repeat(g,SR//120+1)[:len(t)]; return nm((filt(nz(s),1500,9000)*.8+filt(sq,500,7000)*.35)*g*np.exp(-t*3.2))
def rocks(s=1.6,n=26):
    x=filt(nz(s),55,700)*np.exp(-d(s)*5)
    for _ in range(n): i=int(rng.uniform(.02,s-.2)*SR); q=d(rng.uniform(.03,.12)); e=filt(rng.standard_normal(len(q)),260,3400)*np.exp(-q*45)*rng.uniform(.3,1)*np.exp(-i/SR*1.6); x[i:i+len(e)]+=nm(e)*.7*np.exp(-i/SR*1.6)
    return nm(x)
def whoosh(s,up=1): t=d(s); u=t/s; n=nz(s); o=np.zeros(len(t)); 
def swoosh(s): 
    t=d(s); u=t/s; n=nz(s); lo=filt(n,180,900); hi=filt(n,900,5200); return nm((lo*(1-u)+hi*u*1.3)*np.sin(np.pi*u)**1.6)
def power(s): # charge: a rising engine of pressure, crackles, then the burst
    t=d(s); u=t/s; f=38+150*u**2.2; ph=2*np.pi*np.cumsum(f)/SR; h=sum(np.sin(ph*k+k)/k for k in (1,2,3,5)); am=.6+.4*np.sin(2*np.pi*np.cumsum(5+22*u**2)/SR); r=filt(nz(s),60,900)*u**1.5; x=np.tanh(h*1.3)*am*(.15+.85*u**1.6)+nm(r)*.7*u; return nm(x)
def aura(s): t=d(s); x=filt(nz(s),90,1300)*(1+.5*np.sin(2*np.pi*7.3*t)+.3*np.sin(2*np.pi*12.1*t))+.5*np.sin(2*np.pi*47*t); return nm(x)*np.minimum(1,np.minimum(t/.4,(s-t)/.6))
def wavehit(s=1.6): # his sound wave: a pressure pulse that wobbles, not a tune
    t=d(s); x=np.sin(2*np.pi*np.cumsum(46+260*np.exp(-t*7))/SR)*np.exp(-t*2.6)*(1+.8*np.sin(2*np.pi*(26*np.exp(-t*1.2)+5)*t)); return nm(np.tanh(x*1.6)+.35*nm(filt(nz(s),200,2600)*np.exp(-t*9)))
def beam(s): t=d(s); b=np.tanh(np.sin(2*np.pi*58*t+3.2*np.sin(2*np.pi*9*t))*2.6); c=filt(nz(s),700,6500)*(1+.6*np.sin(2*np.pi*17*t)); return nm(b*.8+nm(c)*.55)*np.minimum(1,np.minimum(t/.08,(s-t)/.05))*(.6+.4*t/s)
step=lambda:nm(sub(70,26,1.1,5)+.5*nm(filt(nz(1.1),40,420)*np.exp(-d(1.1)*9)))
# --- 0:00 he powers up
put(power(3.0),0,.62,0,.3); [put(zap(.25),T,.16,p) for T,p in ((1.1,-.5),(1.6,.4),(2.0,-.2),(2.35,.6),(2.6,-.6),(2.8,.2))]; put(punch(.8),3.0,1.1); put(thunder(3),3.0,.55); put(wavehit(2),3.02,.7); put(aura(20),3.2,.13,0,.1)
# --- 0:05 Voltar
put(step(),4.9,.6,-.3); put(step(),5.5,.7,-.3); put(swoosh(.45),5.85,.5,-.4); put(thunder(2.6),6.25,.85,.25); put(zap(.8),6.25,.5,.1); put(punch(),6.27,.8); put(swoosh(.35),7.25,.45,.4); put(punch(1.1),7.58,.9,.3); put(zap(.4),7.6,.4,.4); put(swoosh(.3),8.05,.45,-.3); put(punch(1.2),8.33,1.0,.2); put(thunder(3),8.35,.7,.3)
# --- 0:10 Gorr
put(step(),9.7,.8,.5); put(step(),10.4,.9,.45); put(swoosh(.5),10.7,.55,.4); put(punch(.8),11.2,1.0,.1); put(rocks(1.4),11.22,.6,.3); [put(punch(1+.04*i),12.2+i*.21,.62+.04*i,-.3 if i%2 else .35) for i in range(7)]; [put(rocks(.7,8),12.24+i*.42,.3,.4) for i in range(4)]; put(swoosh(.7),13.35,.7,-.5); put(punch(.7),14.05,1.25,.1,.4); put(rocks(2.4,50),14.08,.95,.3,.4); put(step(),15.2,.9,.5)
# --- 0:16 Solon: sound wave against sunlight
put(power(1.3),15.7,.5,-.4); put(wavehit(),17.0,.95,-.3,.4); put(beam(4.0),17.05,.42,.35); put(beam(4.0)[::-1],17.05,.18,-.35); [put(wavehit(.9),17.6+i*.55,.5+.06*i,-.35) for i in range(6)]; [put(zap(.3),17.4+i*.62,.2,(-1)**i*.5) for i in range(6)]; put(power(1.4),19.65,.45,0); put(punch(.62),21.05,1.35,0,.5); put(thunder(2.9),21.05,.8,0,.4); put(wavehit(2.4),21.07,.9,0,.5)
def verb(x,t=2.6):
    n=int(t*SR); o=[]
    for c in (0,1): ir=filt(rng.standard_normal(n)*np.exp(-6.9*np.arange(n)/SR/t),90,3800); ir/=np.sqrt((ir**2).sum()); L=1<<int(np.ceil(np.log2(len(x)+n))); o.append(np.fft.irfft(np.fft.rfft(x[:,c],L)*np.fft.rfft(ir,L),L)[:len(x)])
    return np.stack(o,1)
y=M+verb(W)*.8; y=np.tanh(y*.9)/.9; t=np.arange(N)/SR; y*=np.minimum(1,(D-t)/1.2)[:,None]; y=y/np.abs(y).max()*.89
w=wave.open(sys.argv[1]+'/fight.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y*32767).astype('<i2').tobytes()); w.close()
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',sys.argv[1]+'/fight.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=20','-ar','48000','-b:a','256k','music/part2_fight_sounds_no_music.mp3'])
print(' '.join('%d:%.0f'%(i,20*np.log10(np.sqrt((y[i*SR:(i+1)*SR]**2).mean())+1e-6)) for i in range(int(D))))
