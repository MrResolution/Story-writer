# Voices for the ninja story: cut every line in a real pause, give each character a sound, narration about 10% faster.
import numpy as np,subprocess,sys,wave,re
SR=48000; P=sys.argv[1] if len(sys.argv)>1 else "."
def raw(f): return np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f'voice/{f}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,'<f4').astype(float)
SRC={}
def quiet(f,t):
    # the quietest instant near a rough cut time
    x=SRC.setdefault(f,raw(f)); w=int(.012*SR); a=max(0,int((t-.13)*SR)); b=min(len(x)-w,int((t+.13)*SR))
    if b<=a: return min(t,len(x)/SR),-99
    c=np.cumsum(np.concatenate([[0],x[a:b+w]**2])); e=np.sqrt((c[w:]-c[:-w])/w); i=int(np.argmin(e)); return (a+i+w/2)/SR,20*np.log10(e[i]/np.sqrt((x**2).mean())+1e-5)
def smooth(x,n): c=np.cumsum(np.concatenate([np.zeros(n//2+1),x,np.zeros(n-n//2)])); return (c[n:]-c[:-n])[:len(x)]/n
def band(x,lo,hi): L=1<<int(np.ceil(np.log2(len(x)+1))); f=np.fft.rfftfreq(L,1/SR); return np.fft.irfft(np.fft.rfft(x,L)/np.sqrt(1+(lo/np.maximum(f,1e-3))**6)/np.sqrt(1+(f/hi)**6),L)[:len(x)]
WHO={'N':(1.1,1.10,.05),'B':(1.27,1.06,.06),'K':(1.36,1.0,.08),'T':(1.0,1.06,.07),'R':(.9,1.04,.14),'D':(.96,1.03,.09),'H':(1.03,1.10,.13)}      # pitch, speed, room
L=[('N1','n_kid',.0,2.36),('N2','n_kid',2.36,4.36),('N2b','n_patch',0,2.42),('B1','n_kid',32.03,36.04),('N3','n_kid',7.80,10.56),('T1','n_teach',0,6.12),('N4','n_kid',10.56,12.12),('N5','n_patch',2.42,6.0),('T2','n_teach',6.12,8.74),('T3','n_teach',8.74,13.32),('N6','n_kid',15.80,18.82),('B2','n_patch',13.82,15.84),('N7','n_patch',6.0,9.22),('R1','n_rich2',0,3.76),('R1b','n_rich',4.08,6.26),('N8','n_patch',9.22,11.12),('D1','n_dad2',0,2.56),('R2','n_rich',6.26,9.12),('N9','n_kid',23.84,27.16),('K1','n_kid',38.2,38.96),('T4','n_teach',13.32,16.32),('D2','n_dad',2.74,6.72),('D3','n_dad',6.72,8.56),('N10','n_kid',27.16,29.34),('N10b','n_patch',11.12,13.82),('B3','n_taunt',0,5.24),('N5a','n_taunt',5.24,6.92),('N5b','n_taunt',6.92,8.88),('H1','n_hook',0,3.2),('H2','n_hook',3.2,5.85),('H3','n_hook',5.85,8.24),('H4','n_hook',8.24,10.88)]
def line(n):
    n,f,a,b=[l for l in L if l[0]==n][0]; (a,qa),(b,qb)=quiet(f,a) if a>0 else (0,-99),quiet(f,b); p,t,room=WHO[n[0]]
    x=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-ss',f'{a:.4f}','-t',f'{b-a:.4f}','-i',f'voice/{f}.mp3','-af',f'rubberband=pitch={p}:tempo={t}:pitchq=quality:formant={"preserved" if p>1 else "shifted"}','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,'<f4').astype(float)
    i=np.arange(len(x)); x=x*np.minimum(1,np.minimum(i/(.006*SR),i[::-1]/(.02*SR))); e=smooth(np.abs(x),2400); k=np.where(e>.04*e.max())[0]; x=x[max(0,k[0]-1500):k[-1]+3000]; x=band(x,85,15000); e=smooth(np.abs(x),2400); x*=.16/np.sqrt((x[e>.15*e.max()]**2).mean()); x=np.tanh(x*1.4)/1.4
    if room: r=np.random.default_rng(3); m=int(.9*SR); ir=band(r.standard_normal(m)*np.exp(-6.9*np.arange(m)/m),200,5000); ir/=np.sqrt((ir**2).sum()); y=np.concatenate([x,np.zeros(m)]); M=1<<int(np.ceil(np.log2(len(y)+m))); x=y+room*np.fft.irfft(np.fft.rfft(y,M)*np.fft.rfft(ir,M),M)[:len(y)]
    return x,qa,qb
if __name__=='__main__':
    raw_=open('/root/.claude/projects/-home-user-Story-writer/9bb969a2-c576-544d-b9db-e2a30490a181.jsonl').read()
    import os
    for i,n in {'Cx0tNbhHb4Z21HmHj4vE':'n_kid','YYWaaUUvgsuI2WMj8KzK':'n_teach','Kg6FrXaSCZ06niVWb6EC':'n_rich','YusJPpRNa5wzxi4WvPDI':'n_dad','VaHeqqDH8lrTCaNSJsEm':'n_patch','kRVCpxlCcLOgbwZBEGJt':'n_dad2','wSslUEPvb82wKBlelM6u':'n_rich2','5sAdmsAQaIbKDsUrWSrg':'n_taunt','EINuT3V1Yd4avafSTdAy':'n_hook'}.items():
        if not os.path.exists(f'voice/{n}.mp3'): u=re.findall(r'https://storage\.googleapis\.com/xi-backend/[^"\\ ]*/'+i+r'/content\.mp3\?[^"\\ ]+',raw_)[-1]; print(n,subprocess.run(['curl','-sS','-o',f'voice/{n}.mp3','-w','%{http_code} %{size_download}',u],capture_output=True,text=True).stdout)
    out=np.zeros(int(90*SR)); t=.3
    for l in ([] if 'dl' in sys.argv else L):
        x,qa,qb=line(l[0]); i=int(t*SR); out[i:i+len(x)]+=x; d=(len(x)/SR)-.9; print('%s %.1fs-%.1fs cut level %d/%d dB'%(l[0],t,t+d,qa,qb),end=' | '); t+=d+(.08 if l[0] in ('N2','R1','N10') else .22)
    out=out[:int((t+.6)*SR)]; w=wave.open(P+'/nvoices.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out,-.97,.97)*32767).astype('<i2').tobytes()); print('\nall voices',round(t,1),'s')
