# Cuts the single narration take at its pauses and spaces the lines to match the shots.
import numpy as np, wave
SR=48000
def rd(f):
    w=wave.open(f); return np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)/32768
v=rd('voice/l1_kid.wav'); e=np.convolve(np.abs(v),np.ones(480)/480,'same')
SYS=rd('voice/l1_sys.wav'); RED=rd('voice/l1_red.wav')
seg=[(0,3.1,.5),(3.2,4.55,4.5),(4.55,7.65,5.95),(7.8,9.82,9.05),(9.82,10.78,11.3),(10.78,12.8,12.85),(12.85,14.3,15.35),(14.3,15.98,17.85),(16.0,17.0,22.15),(17.0,17.9,23.45),(17.92,19.4,24.4),(19.4,20.8,26.1),(20.85,23.1,27.6,'sys'),(23.1,24.12,29.9,'sys'),(24.13,25.24,31.5),(25.24,26.44,33.5),(26.44,28.76,35.15),(28.76,30.44,37.6),(30.44,32.2,41.7),(32.2,33.0,43.85),(33.0,34.44,44.8),(34.44,35.8,46.3),(35.82,37.6,47.95,'red')]
def cut(t):
    i=int(t*SR); a,b=max(0,i-int(.07*SR)),min(len(v),i+int(.07*SR)); return a+int(np.argmin(e[a:b])) if b>a+10 else min(i,len(v))
out=np.zeros(int(54.9*SR)); last=0
for q in seg:
    a,b,t=q[:3]; src={'sys':SYS,'red':RED}.get(q[3] if len(q)>3 else '',v); i,j=cut(a) if a else 0,cut(b); x=src[i:j].copy(); f=int(.012*SR); x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f); k=int(t*SR); out[k:k+len(x)]+=x*(1.1 if len(q)>3 else 1)
    if t<last-.02: print('OVERLAP',t,last)
    last=t+len(x)/SR; print(round(t,2),'-',round(last,2),end='  ')
w=wave.open('voice/l1_timed.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out/np.abs(out).max()*.95,-1,1)*32767).astype('<i2').tobytes())
