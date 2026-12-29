# Sound of the opening battle: marching, breath, fire, fists, one blade, wind, and then the smith's hammer. No music.
import sys,json
exec(open('fight_sounds.py').read().split('# --- 0:00')[0].replace('D=24.0','D=18.6'))
P=sys.argv[1]
wind=lambda s,g=1:nm(filt(nz(s),60,520)*(1+.5*np.sin(2*np.pi*.31*d(s))+.3*np.sin(2*np.pi*.7*d(s))))*np.minimum(1,np.minimum(d(s)/.4,(s-d(s))/.4))
def fire(s): x=filt(nz(s),90,900)*(.7+.3*np.sin(2*np.pi*3.1*d(s))); c=np.zeros(len(x)); [c.__setitem__(slice(i,i+300),c[i:i+300]+rng.uniform(-1,1)*np.exp(-np.arange(300)/50)) for i in rng.integers(0,len(x)-300,int(s*26))]; return nm(nm(x)+.5*filt(c,900,7000))
def ding(f0=1480,k=5): t=d(1.4); return nm(sum(np.sin(2*np.pi*f0*m*t)*a*np.exp(-t*(k+i*2.4)) for i,(m,a) in enumerate(((1,1),(2.71,.6),(4.2,.42),(5.9,.25),(.52,.4))))+.7*filt(nz(1.4),1500,9000)*np.exp(-t*90))
def ring(): t=d(1.8); return nm(sum(np.sin(2*np.pi*f*t*(1+.0004*np.sin(9*t)))*np.exp(-t*(1.6+i*.6)) for i,f in enumerate((2210,3540,5120,6890)))+.5*filt(nz(1.8),3000,12000)*np.exp(-t*30))
def grunt(p=95,s=.4): t=d(s); x=2*((p*t*(1-.25*t/s))%1)-1; return nm(sum(filt(x,q*.8,q*1.2) for q in (520,1050,2300)))*np.exp(-t*7)*np.clip(t/.01,0,1)
def crowd(s,seed):
    z=np.zeros(int(s*SR))
    for _ in range(9): g=grunt(rng.uniform(80,150),.4); i=int(rng.uniform(0,s-.45)*SR); z[i:i+len(g)]+=g
    return nm(z)
def charge(s): t=d(s); u=t/s; return nm(np.sin(2*np.pi*np.cumsum(45+170*u**2)/SR)*u**1.5+.5*filt(nz(s),200,3800)*u**2.5*(1+.5*np.sin(2*np.pi*(8+22*u)*t)))
# 1 the army comes
put(wind(4.6),0,.16); put(fire(5.0),0,.10,-.5)
for i in range(5): put(step(),.05+i*.524,.42+.07*i); put(nm(filt(nz(.16),300,3000)*np.exp(-d(.16)*30)),.08+i*.524,.12,rng.uniform(-.6,.6))
put(sub(42,36,2.4,.4),0,.22)
# 2 his eyes open
put(sub(58,30,1.4,3),2.2,.35); put(swoosh(.45)[::-1],2.27,.4); put(power(.9),2.7,.5); put(punch(.6),2.71,.8,0,.4)
# 3 the fist
for t0 in (3.42,3.98,4.5): put(nm(filt(nz(.12),200,1800)*np.exp(-d(.12)*28)),t0,.5)
put(charge(1.5),3.42,.62,0,.3); put(fire(1.5),3.45,.32); [put(zap(.22),3.75+i*.17,.16+.03*i,(-1)**i*.4) for i in range(7)]; put(punch(.9),4.0,.6); put(punch(.8),4.53,.75)
# 4 through the army
put(swoosh(.35),4.9,.8,-.2); put(punch(.6),4.95,.7,0,.4)
for i,T in enumerate((5.22,5.56,5.9,6.22,6.52,6.82)): p=(-1)**i*.45; put(swoosh(.22),T-.2,.55,p); put(punch(.78+.06*(i%3)),T,1.0,p,.3); put(wavehit(.7),T,.32,p); put(rocks(.6,10),T+.04,.28,-p); put(crowd(.6,i),T+.03,.22,-p)
# 5 the general
put(step(),7.02,.7,.3); put(swoosh(.5),7.1,.4,.5); put(charge(.45),7.18,.6); M[int(7.56*SR):int(7.618*SR)]*=.1; W[int(7.56*SR):int(7.618*SR)]*=.1
put(punch(.42),7.62,1.6,0,.6); put(punch(.85),7.62,1.0); put(thunder(2.4),7.63,.7); put(sub(70,24,1.4,2.2),7.62,.9); put(wavehit(1.5),7.66,.5); put(grunt(62,.5),7.66,.5,.2)
put(swoosh(.7),8.0,.8,.3); [put(punch(.9+.05*i),8.12+i*.09,.5-.04*i,.3+.07*i) for i in range(7)]; put(rocks(1.0,40),8.1,.5,.4); put(crowd(.8,9),8.1,.3,.5)
# 6 the leap: everything goes quiet
put(swoosh(.5),8.95,.85); put(wind(1.9),9.0,.32); t=d(1.5); put(nm(np.sin(2*np.pi*40*t)*np.exp(-((t%.62))*9)),9.2,.4); put(ring(),9.42,.42,.15,.4); put(fire(1.3),9.45,.24); put(charge(1.3),9.5,.3); put(swoosh(.35),10.6,.95)
M[int(10.86*SR):int(10.925*SR)]*=0; W[int(10.86*SR):int(10.925*SR)]*=0
# 7 the strike
put(punch(.34),10.93,2.0,0,.7); put(punch(.7),10.93,1.2); put(sub(78,19,2.6,1.3),10.93,1.15); put(thunder(3.4),10.94,1.0,0,.4); put(ring(),10.94,.28); put(rocks(2.6,110),11.0,1.0,0,.4); put(wavehit(2.4),11.0,.9,0,.4); put(crowd(1.3,4),11.1,.38,-.3); put(crowd(1.3,5),11.25,.38,.3); [put(punch(.95),11.55+i*.13+rng.uniform(0,.05),.35-.02*i,rng.uniform(-.7,.7)) for i in range(11)]
# 8 silence and wind, then the forge
put(wind(2.2),13.0,.34); put(fire(1.9),13.1,.16); put(rocks(1.0,8),13.3,.14)
put(fire(3.6),15.0,.30,-.35); put(wind(3.4),15.1,.05)
P0=.92
for k in range(6):
    T=15+P0*(k+.76)-.42
    if 15.02<T<18.3: put(ding(1480 if k%2 else 1390),T,.55,.05,.3); put(punch(1.5),T,.28); put(rocks(.3,5),T+.02,.10)
def verb(x,t=2.2,lo=90,hi=4200):
    n=int(t*SR); o=[]
    for c in (0,1): ir=filt(rng.standard_normal(n)*np.exp(-6.9*np.arange(n)/SR/t),lo,hi); ir/=np.sqrt((ir**2).sum()); L=1<<int(np.ceil(np.log2(len(x)+n))); o.append(np.fft.irfft(np.fft.rfft(x[:,c],L)*np.fft.rfft(ir,L),L)[:len(x)])
    return np.stack(o,1)
y=M+verb(W)*.7; q=np.ones(N); q[int(10.86*SR):int(10.925*SR)]=.15; y*=q[:,None]; y=np.tanh(y*.95); t=np.arange(N)/SR; y*=(np.clip(t/.25,0,1)*np.clip((D-t)/.35,0,1))[:,None]
np.save(P+'/fight_bed.npy',y.astype('f4'))
import ninja_voice
x,_,_=ninja_voice.line('N1'); i=int(15.38*SR); x=x[:N-i]; g=np.ones(N); g[i-2000:i+len(x)-int(.7*SR)]=.5; g=np.convolve(g,np.ones(2400)/2400,'same'); y*=g[:,None]; y[i:i+len(x)]+=(x*1.25)[:,None]
w=wave.open(P+'/ninja.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y,-.97,.97)*32767).astype('<i2').tobytes()); w.close()
m=y.mean(1); print('level each second',[int(round(20*np.log10(np.sqrt((m[i*SR:(i+1)*SR]**2).mean())+1e-6))) for i in range(18)])
