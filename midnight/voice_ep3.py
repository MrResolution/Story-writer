# Cuts the single narration take at its pauses and spaces the lines to match the shots.
import numpy as np, wave
SR=48000
def rd(f):
    w=wave.open(f); return np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)/32768
v=rd('voice/ep3_kid.wav'); e=np.convolve(np.abs(v),np.ones(480)/480,'same')
LEO=rd('voice/ep3_leo.wav'); BOT=rd('voice/ep3_bot.wav')
seg=[(0,3.55,.5),(3.6,4.79,4.3),(4.79,6.13,5.5),(6.13,8.75,6.85,'bot'),(8.9,10.85,9.6),(10.85,12.92,11.65),(12.92,14.53,14.85),(14.53,15.26,16.72),(15.26,16.9,17.5),(16.95,17.88,19.68),(17.88,19.4,20.8),(19.4,21.35,22.8),(21.42,22.94,25.3),(22.94,23.72,26.95),(23.76,25.47,27.95,'leo'),(25.47,28.08,31.1),(28.2,29.33,34.88),(29.33,30.28,37.5),(30.28,31.18,39.45),(31.2,32.35,40.65),(32.35,33.76,43.6),(33.76,35.3,45.2),(35.4,37.8,47.6)]
def cut(t):
    i=int(t*SR); a,b=max(0,i-int(.07*SR)),min(len(v),i+int(.07*SR)); return a+int(np.argmin(e[a:b])) if b>a+10 else min(i,len(v))
out=np.zeros(int(54.4*SR)); last=0
for q in seg:
    a,b,t=q[:3]; src={'bot':BOT,'leo':LEO}.get(q[3] if len(q)>3 else '',v); i,j=cut(a) if a else 0,cut(b); x=src[i:j].copy(); f=int(.012*SR); x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f); k=int(t*SR); out[k:k+len(x)]+=x*(1.15 if len(q)>3 else 1)
    if t<last-.02: print('OVERLAP',t,last)
    last=t+len(x)/SR; print(round(t,2),'-',round(last,2),end='  ')
w=wave.open('voice/ep3_timed.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out/np.abs(out).max()*.95,-1,1)*32767).astype('<i2').tobytes())
