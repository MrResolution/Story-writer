# Cuts the single narration take at its pauses and spaces the lines to match the shots.
import numpy as np, wave
SR=48000
def rd(f):
    w=wave.open(f); return np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)/32768
v=rd('voice/ep2_kid.wav'); e=np.convolve(np.abs(v),np.ones(480)/480,'same')
seg=[(0,3.52,.45),(3.6,6.22,4.2),(6.22,8.1,7.5),(8.2,10.55,10.25),(10.55,12.1,12.95),(12.1,14.18,14.5),(14.18,15.93,16.75),(15.93,17.86,18.75),(17.86,19.6,21.95),(19.6,21.5,23.9),(21.5,24.4,26.1),(24.4,25.72,29.3),(25.72,27.27,31.0),(27.27,29.9,32.62),(29.9,30.7,36.05),(30.7,31.7,37.1),(31.7,32.78,38.42),(32.78,33.82,39.54),(33.82,35.0,40.6),(35.0,35.98,42.6),(35.98,36.8,44.35)]
def cut(t):
    i=int(t*SR); a,b=max(0,i-int(.07*SR)),min(len(v),i+int(.07*SR)); return a+int(np.argmin(e[a:b])) if b>a+10 else min(i,len(v))
out=np.zeros(int(49.6*SR)); last=0
for a,b,t in seg:
    i,j=cut(a) if a else 0,cut(b); x=v[i:j].copy(); f=int(.012*SR); x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f); k=int(t*SR); out[k:k+len(x)]+=x
    if t<last-.02: print('OVERLAP',t,last)
    last=t+len(x)/SR; print(round(t,2),'-',round(last,2))
# crowd whisper: the same "Let us in", many times over
rng=np.random.default_rng(8)
for n in range(34):
    w=rd('voice/ep2_w%s.wav'%rng.choice(['0.8','0.95','1.12','1.45'])); x=w[int(24.45*SR):int(25.72*SR)].copy(); f=int(.03*SR); x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f); t=28.6+rng.random()**1.2*1.5 if n>5 else 27.2+n*.25; k=int(t*SR); out[k:k+len(x)]+=x*rng.uniform(.05,.14)
w=wave.open('voice/ep2_timed.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out/np.abs(out).max()*.95,-1,1)*32767).astype('<i2').tobytes())
