# Tighter cut of The Missing Word: picture and music x1.25 (24 fps frames shown at 30), voice only x1.1.
# argv: music bed already sped up, output wav
import numpy as np, wave, sys, re
SR=48000; K=1.25; D=117.6/K; N=int(D*SR)
def rd(f):
    w=wave.open(f); c=w.getnchannels(); x=np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)/32768; return x.reshape(-1,c)
src=open('voice_word.py').read(); seg=eval(re.search(r'seg=(\[.*?\])\n',src,re.S).group(1)); v=rd('voice/word_fast.wav')[:,0]; e=np.convolve(np.abs(v),np.ones(480)/480,'same'); vo=np.zeros(N); last=0
def cut(t):
    i=int(t/1.1*SR); a,b=max(0,i-int(.065*SR)),min(len(v),i+int(.065*SR)); return a+int(np.argmin(e[a:b])) if b>a+10 else min(i,len(v))
for a,b,t in seg:
    i,j=cut(a) if a else 0,cut(b); x=v[i:j].copy(); f=int(.012*SR); x[:f]*=np.linspace(0,1,f); x[-f:]*=np.linspace(1,0,f); s=max(t/K-(.08 if abs(t-49.95)<.01 else 0),last+.05); k=int(s*SR); x=x[:N-k]; vo[k:k+len(x)]+=x; last=s+len(x)/SR; print(round(s,1),'-',round(last,1),end='  ')
bed=rd(sys.argv[1]); bed=np.pad(bed,((0,max(0,N-len(bed))),(0,0)))[:N]/.7; vo/=np.abs(vo).max(); en=np.convolve(np.abs(vo),np.ones(4800)/4800,'same'); duck=1-.45*np.clip(en/.07,0,1)
rng=np.random.default_rng(2); ir=rng.standard_normal(int(1.6*SR))*np.exp(-np.arange(int(1.6*SR))/SR*4); ir/=np.sqrt((ir**2).sum()); M=N+len(ir); wet=np.fft.irfft(np.fft.rfft(vo,M)*np.fft.rfft(ir,M),M)[:N]*.045
tt=np.arange(N)/SR; q=np.ones(N); q[(tt>51.25/K)&(tt<54.15/K)]=0; q=np.convolve(q,np.ones(480)/480,'same')*np.clip((117.5/K-tt)/.5,0,1)
o=np.tanh((bed*duck[:,None]+(vo*.92+wet)[:,None])*q[:,None]*1.05)*.93
w=wave.open(sys.argv[2],'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(o,-1,1)*32767).astype('<i2').tobytes()); print('\nlength',round(D,2),'mute',51.25/K,54.15/K)
