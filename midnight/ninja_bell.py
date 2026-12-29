# The giant bell: a loud ring for the rich boy; for Kai, silence and then it splits.
import sys
exec(open('fight_sounds.py').read().split('# --- 0:00')[0].replace('D=24.0','D=13.6'))
P=sys.argv[1]
def bell(f=92,s=6.5,hit=1):
    # partials of a big temple bell, each slowly beating, plus the strike itself
    t=d(s); x=np.zeros(len(t))
    for m,a,k,bt in ((.5,.75,.42,.5),(1,1.0,.5,.9),(1.19,.55,.75,1.3),(1.5,.5,.95,1.1),(2.0,.8,1.0,1.7),(2.52,.42,1.5,2.1),(3.01,.36,1.9,1.2),(4.17,.3,2.6,2.6),(5.43,.22,3.4,3.1),(6.8,.15,4.6,2.2),(8.9,.1,6.5,3.7)): x+=a*np.sin(2*np.pi*f*m*t)*np.exp(-t*k)*(1+.35*np.sin(2*np.pi*bt*t+m))
    x*=np.clip(t/.004,0,1); return nm(nm(x)+hit*.5*filt(nz(s),700,6500)*np.exp(-t*60)+.6*np.sin(2*np.pi*np.cumsum(48+60*np.exp(-t*30))/SR)*np.exp(-t*7))
def crack(): t=d(.9); x=filt(nz(.9),900,11000)*np.exp(-t*22); [x.__setitem__(slice(i,i+900),x[i:i+900]+rng.uniform(-1,1)*np.exp(-np.arange(900)/90)*.8) for i in rng.integers(2000,30000,26)]; return nm(x)
if __name__=='__main__':
    put(nm(filt(nz(.12),300,2500)*np.exp(-d(.12)*45)),.5,.3)
    put(bell(),.56,1.5,0,.5); put(sub(60,26,2.2,1.2),.56,.8); put(wavehit(2.2),.6,.55,0,.4); put(rocks(1.6,30),.9,.28)
    put(bell(92,5.0,.3),2.2,.35,-.5,.5); 
    # Kai: a touch, nothing at all, then light runs through the bronze
    put(nm(filt(nz(.12),300,2500)*np.exp(-d(.12)*45)),7.4,.3); t=d(1.3); put(nm(np.sin(2*np.pi*42*t)*np.exp(-((t%.65))*9)),7.6,.35)
    for i,T in enumerate((8.75,8.95,9.12,9.25)): put(crack(),T,.35+.1*i,(-1)**i*.4)
    T=9.5; put(crack(),T,1.3); put(bell(61,3.0),T,1.2); put(bell(75,2.4),T+.03,.8,.4); put(punch(.36),T,1.7,0,.6); put(sub(80,20,2.4,1.2),T,1.0); put(thunder(3),T,.7); put(rocks(2.6,100),T+.1,.9,0,.4); put(wavehit(2.2),T+.05,.8,0,.4); put(punch(.5),T+.85,.9,.4); put(rocks(1.2,40),T+.9,.6,.4)
    def verb(x,t=2.8,lo=70,hi=4200):
        n=int(t*SR); o=[]
        for c in (0,1): ir=filt(rng.standard_normal(n)*np.exp(-6.9*np.arange(n)/SR/t),lo,hi); ir/=np.sqrt((ir**2).sum()); L=1<<int(np.ceil(np.log2(len(x)+n))); o.append(np.fft.irfft(np.fft.rfft(x[:,c],L)*np.fft.rfft(ir,L),L)[:len(x)])
        return np.stack(o,1)
    y=np.tanh((M+verb(W)*.7)*.9); a,b=int(6.6*SR),int(7.4*SR); q=np.ones(N); q[a:b]=np.linspace(1,.02,b-a); q[b:int(8.75*SR)]=np.maximum(.0,0)+0; q=q[:,None]
    z=y.copy(); z[a:int(8.75*SR)]*=np.where(np.arange(a,int(8.75*SR))<b,np.linspace(1,.0,int(8.75*SR)-a),0)[:,None]; z[int(7.4*SR):int(8.75*SR)]+=np.tanh(M[int(7.4*SR):int(8.75*SR)]*.0); y=z; t=np.arange(N)/SR; y*=np.clip((D-t)/.5,0,1)[:,None]
    w=wave.open(P+'/bell.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y,-.97,.97)*32767).astype('<i2').tobytes()); w.close(); m=y.mean(1); print([int(round(20*np.log10(np.sqrt((m[int(i*SR):int((i+1)*SR)]**2).mean())+1e-6))) for i in range(13)])
