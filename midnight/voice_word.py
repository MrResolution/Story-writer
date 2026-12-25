# Cuts the single narration take at its pauses and spaces the lines to match the shots.
import numpy as np, wave
SR=48000
def rd(f):
    w=wave.open(f); return np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)/32768
v=rd('voice/word_kid.wav'); e=np.convolve(np.abs(v),np.ones(480)/480,'same')
seg=[(0,2.6,5.9),(2.6,5.2,11.2),(5.2,6.56,15.6),(6.56,7.66,17.3),(7.66,9.24,19.0),(9.24,10.98,22.0),(10.98,12.45,26.2),(12.5,14.84,31.6),(14.84,16.7,36.2),(16.7,18.12,40.6),(18.12,19.82,43.8),(19.85,21.34,46.9),(21.34,22.46,49.95),(22.5,24.52,54.35),(24.52,28.28,57.5),(28.28,30.2,69.9),(30.2,31.8,73.9),(31.8,33.48,76.3),(33.48,35.6,80.9),(35.6,37.04,85.9),(37.04,38.7,90.35),(38.9,40.36,97.8),(40.36,42.1,107.3)]
def cut(t):
    i=int(t*SR); a,b=max(0,i-int(.07*SR)),min(len(v),i+int(.07*SR)); return a+int(np.argmin(e[a:b])) if b>a+10 else min(i,len(v))
out=np.zeros(int(117.6*SR)); last=0
for a,b,t in seg:
    i,j=cut(a) if a else 0,cut(b); x=v[i:j].copy(); f=int(.012*SR); x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f); k=int(t*SR); out[k:k+len(x)]+=x
    if t<last-.02: print('OVERLAP',t,last)
    last=t+len(x)/SR; print(round(t,1),'-',round(last,1),end='  ')
w=wave.open('voice/word_timed.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out/np.abs(out).max()*.95,-1,1)*32767).astype('<i2').tobytes())
