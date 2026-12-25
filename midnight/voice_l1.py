# Cuts the single narration take at its pauses and spaces the lines to match the shots.
import numpy as np, wave
SR=48000
def rd(f):
    w=wave.open(f); return np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)/32768
v=rd('voice/l1_kid.wav'); e=np.convolve(np.abs(v),np.ones(480)/480,'same')
SYS=rd('voice/l1_sys.wav'); RED=rd('voice/l1_red.wav')
seg=[(0,3.1,1.2),(3.2,4.55,6.3),(4.55,7.65,9.3),(7.8,9.82,13.05),(9.82,10.78,16.9),(10.78,12.8,19.9),(12.85,14.3,27.95),(14.3,15.98,31.7),(16.0,17.0,38.3),(17.0,17.9,39.8),(17.92,19.4,42.9),(19.4,20.8,46.3),(20.85,21.96,48.35,'sys'),(21.96,23.1,52.3,'sys'),(23.1,24.12,54.1,'sys'),(24.13,25.24,58.0),(25.24,26.44,60.3),(26.44,28.76,62.2),(28.76,30.44,66.15),(30.44,32.2,81.1),(32.2,33.0,83.95),(33.0,34.44,84.85),(34.44,35.8,86.8),(35.82,37.6,88.55,'red')]
def cut(t):
    i=int(t*SR); a,b=max(0,i-int(.07*SR)),min(len(v),i+int(.07*SR)); return a+int(np.argmin(e[a:b])) if b>a+10 else min(i,len(v))
out=np.zeros(int(97.2*SR)); last=0
for q in seg:
    a,b,t=q[:3]; src={'sys':SYS,'red':RED}.get(q[3] if len(q)>3 else '',v); i,j=cut(a) if a else 0,cut(b); x=src[i:j].copy(); f=int(.012*SR); x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f); k=int(t*SR); out[k:k+len(x)]+=x*(1.1 if len(q)>3 else 1)
    if t<last-.02: print('OVERLAP',t,last)
    last=t+len(x)/SR; print(round(t,2),'-',round(last,2),end='  ')
w=wave.open('voice/l1_timed.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out/np.abs(out).max()*.95,-1,1)*32767).astype('<i2').tobytes())
