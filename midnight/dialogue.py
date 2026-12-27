# Puts Max's and the gods' lines over the one-minute mix, on output time, and writes the mouth shapes.
import numpy as np, subprocess, sys, wave, json, film_cut
SR=48000; P=sys.argv[1]
def load(f,ss=0,d=None,af=None,ch=1):
    r=subprocess.run(['ffmpeg','-loglevel','error','-ss',str(ss)]+(['-t',str(d)] if d else [])+['-i',f]+(['-af',af] if af else [])+['-ac',str(ch),'-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout; x=np.frombuffer(r,'<f4').astype(float); return x.reshape(-1,2).copy() if ch==2 else x.copy()
def smooth(x,n): c=np.cumsum(np.concatenate([np.zeros(n//2+1),x,np.zeros(n-n//2)])); return (c[n:]-c[:-n])[:len(x)]/n
def filt(x,lo,hi):
    L=1<<int(np.ceil(np.log2(len(x)+1))); f=np.fft.rfftfreq(L,1/SR); h=1/np.sqrt(1+(f/hi)**4); h=h/np.sqrt(1+(lo/np.maximum(f,1e-3))**4) if lo else h; return np.fft.irfft(np.fft.rfft(x,L)*h,L)[:len(x)]
def verb(x,t,lo,hi,seed=1):
    r=np.random.default_rng(seed); n=int(t*1.2*SR); o=[]
    for c in (0,1):
        ir=filt(r.standard_normal(n)*np.exp(-6.9*np.arange(n)/SR/t),lo,hi); ir/=np.sqrt((ir**2).sum()); m=len(x)+n; L=1<<int(np.ceil(np.log2(m))); o.append(np.fft.irfft(np.fft.rfft(x,L)*np.fft.rfft(ir,L),L)[:m])
    return np.stack(o,1)
fade=lambda x,a=.008,b=.05:x*np.minimum(1,np.minimum(np.arange(len(x))/(a*SR),np.arange(len(x))[::-1]/(b*SR)))
loud=lambda x:np.sqrt((x[np.abs(smooth(np.abs(x),2400))>.15*smooth(np.abs(x),2400).max()]**2).mean())
rb=lambda p,t=1:f'rubberband=pitch={p}:tempo={t}:formant=preserved'; rs=lambda p,t=1:f'rubberband=pitch={p}:tempo={t}:formant=shifted'
def mx(a,b,tempo=1,lv=.17,v=.12,rt=.9,comp=1.6):
    x=fade(load('voice/max_lines.mp3',a,b-a,rb(1.1,tempo))); x=filt(x,90,14000); x=x/np.abs(x).max(); x=np.tanh(x*comp); x*=lv/loud(x); w=verb(x,rt,250,6000); o=np.zeros((len(w),2)); o[:len(x)]+=x[:,None]; return o+w*v,x
def gd(a,b,p,lv=.19,v=.35,rt=2.6,grit=.15,tempo=1):
    h=fade(load('voice/god_lines.mp3',a,b-a,rs(p,tempo))); l=fade(load('voice/god_lines.mp3',a,b-a,rs(p/2,tempo))); n=min(len(h),len(l)); x=h[:n]/np.abs(h).max()+.4*filt(l[:n],30,380)/np.abs(l).max(); x=x+grit*np.tanh(x*5); x*=lv/loud(x); w=verb(x,rt,110,4500,3); o=np.zeros((len(w),2)); o[:n]+=x[:,None]; return o+w*v,x
M=mx(6.40,8.5,1,.2,.5,2.4); e=M[0]; ec=np.zeros((len(e)+int(.75*SR),2)); ec[:len(e)]+=e
for i,g in ((1,.38),(2,.18)): k=int(.29*i*SR); ec[k:k+len(e)]+=e*g
LINES=[('m',.7,mx(.03,1.98),.72),('m',3.5,mx(2.27,3.97),.72),('m',6.2,mx(4.17,5.55),.72),('g',8.42,gd(.12,2.98,.9),.55),('m',15.0,mx(5.70,6.36,1,.2,.2),.75),('m',19.515,(ec,M[1]),.5),
 ('g',21.865,gd(3.0,3.98,.84,.2,.5,2.6,.4),.75),('g',24.415,gd(4.02,5.27,.84,.22,.3,2.0,.35),.42),('m',26.585,mx(8.58,10.02,1,.19,.1),.5),('m',35.3,mx(10.27,12.32,1.12,.2,.12),.42),('m',110.03,mx(12.52,13.27,1,.22,.18),.45),
 ('g',42.5,gd(5.70,8.55,.9,.2,.4,3.0),.55),('m',49.3,mx(13.38,14.52,1,.23,.25,1.6,2.2),.38),('g',53.55,gd(8.74,9.76,.9,.22,.25,2.2),.36),('m',57.273,mx(15.12,16.36,1,.13,.12),1),('m',65.25,mx(16.58,17.68,.92,.15,.3,1.8),.8)]
LINES=[(w,film_cut.out(T),l,a) for w,T,l,a in LINES]
b=load(P+'/film_edit.wav',ch=2); N=len(b); duck=np.ones(N); V=np.zeros((N,2)); FPS=24; NF=113*FPS; mouth={'m':[0]*NF,'g':[0]*NF}
r=lambda z,a,c:20*np.log10(np.sqrt((filt(z[int(a*SR):int(c*SR)].mean(1),200,5000)**2).mean())+1e-7)
for n,(who,t0,(o,x),amt) in enumerate(LINES):   # every line ends up clearly above the music
    a,c=t0+.05,min(t0+len(x)/SR-.05,len(b)/SR-.1); s0=r(np.pad(o,((int(t0*SR),N),(0,0)))[:N],a,c)-r(b,a,c); up=float(np.clip((8.5-s0)*.5,0,3.5)); amt=float(np.clip(10**(-(8.5-s0-up)/20),.26,1)); LINES[n]=(who,t0,(o*10**(up/20),x),amt)
print('line   start  end   voice over music')
for who,t0,(o,x),amt in LINES:
    i=int(t0*SR); env=smooth(np.abs(x),int(.12*SR)); hold=np.clip(env/(.12*env.max()),0,1); hold=np.maximum.reduceat(np.concatenate([hold,np.zeros(4800)]),np.arange(0,len(hold)+4800,480)); hold=smooth(np.repeat(hold,480),int(.10*SR))[:N-i]; duck[i:i+len(hold)]=np.minimum(duck[i:i+len(hold)],1-(1-amt)*hold); o=o[:N-i]; V[i:i+len(o)]+=o
    q=smooth(np.abs(x),int(.045*SR)); q=q/np.percentile(q,97)
    for n in range(int(t0*FPS),int((t0+len(x)/SR)*FPS)+1):
        k=int((n/FPS-t0)*SR)
        if 0<=k<len(q): f=round(film_cut.src(n/FPS)*FPS); mouth[who][min(NF-1,f)]=round(float(min(1,q[k])),2)
B=b*duck[:,None]
for who,t0,(o,x),amt in LINES: a,c=t0+.05,min(t0+len(x)/SR-.05,len(b)/SR-.1); print(who,'%6.2f %6.2f   %+.1f dB'%(t0,t0+len(x)/SR,r(V,a,c)-r(B,a,c)))
# Solon's "Silence" is already in the mix: its mouth comes from the voice file
s=load(P+'/gv/solon.wav',5.35); q=smooth(np.abs(s),int(.05*SR)); q/=q[int(.8*SR):int(2*SR)].max()
for f in range(round(54.76*FPS),round(56.68*FPS)): k=int((f/FPS-54.02)*SR); mouth['g'][f]=round(float(min(1,q[k])),2) if k<len(q) and f/FPS>54.93 else 0
json.dump(mouth,open('mouth.json','w'))
y=B+V; y=np.where(np.abs(y)>.75,np.sign(y)*(.75+.2*np.tanh((np.abs(y)-.75)/.2)),y); w=wave.open(P+'/film_talk.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y,-.97,.97)*32767).astype('<i2').tobytes()); w.close(); print(round(len(y)/SR,2),'s')
