# The voices of Finn, Patch, Titan, Ryder, Lily and Dad: cut each line in a real pause, shape each character, and lay them on the timeline.
import numpy as np,subprocess,json,sys,os,re
SR=48000; P=sys.argv[1] if len(sys.argv)>1 else '.'
SRC={}
def raw(f):
    if f not in SRC: SRC[f]=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f'voice/{f}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,'<f4').astype(float)
    return SRC[f]
def smooth(x,n): c=np.cumsum(np.concatenate([np.zeros(n//2+1),x,np.zeros(n-n//2)])); return (c[n:]-c[:-n])[:len(x)]/n
def band(x,lo,hi,o=6): L=1<<int(np.ceil(np.log2(len(x)+1))); f=np.fft.rfftfreq(L,1/SR); return np.fft.irfft(np.fft.rfft(x,L)/np.sqrt(1+(lo/np.maximum(f,1e-3))**o)/np.sqrt(1+(f/hi)**o),L)[:len(x)]
def quiet(f,a,b): # quietest instant between two words
    x=raw(f); w=int(.012*SR); i0=max(0,int(a*SR)); i1=max(i0+1,min(len(x)-w,int(b*SR))); c=np.cumsum(np.concatenate([[0],x[i0:i1+w]**2])); e=np.sqrt(np.maximum(0,(c[w:]-c[:-w]))/w); i=int(np.argmin(e)); return (i0+i+w/2)/SR,20*np.log10(e[i]/np.sqrt((x**2).mean())+1e-5)
# line: file, end of the word before, first word, last word end, start of the next word
L={'F1':('r_finn',0,0,4.88,5.36),'F2':('r_finn',4.88,5.36,8.88,9.12),'F3':('r_finn',8.88,9.12,12.2,12.42),'F4':('r_finn',12.2,12.42,13.52,13.92),'F5':('r_finn',13.52,13.92,15.04,15.44),'F6':('r_finn',15.04,15.44,16.84,17.04),'F7':('r_finn',16.84,17.04,19.48,20.0),'F8':('r_finn',19.48,20.0,20.56,20.84),'F9':('r_finn',20.56,20.84,23.84,24.08),'F10':('r_finn',23.84,24.08,24.92,25.12),'F11':('r_finn',24.92,25.12,26.28,26.45),'F12':('r_finn',26.28,26.45,29.28,30.4),'F14':('r_finn',29.4,30.4,32.5,32.68),'F15':('r_finn',32.5,32.68,34.08,34.36),'F16':('r_finn',34.08,34.36,34.88,34.88),
 'P1':('r_patch',0,0,.88,1.36),'P2':('r_patch',.88,1.36,3.84,4.48),'P3':('r_patch',3.84,4.48,6.48,6.72),'P4':('r_patch',6.48,6.72,9.36,9.92),'P6':('r_patch',9.36,9.92,11.7,11.9),'P7':('r_patch',11.7,11.9,13.08,13.24),'P8':('r_patch',13.08,13.24,14.8,15.2),'P9':('r_patch',14.8,15.2,16.72,17.28),'P10':('r_patch',16.72,17.28,17.96,18.12),'P11':('r_patch',17.96,18.12,20.72,21.12),'P12':('r_patch',20.72,21.12,23.52,24.0),'P13':('r_patch',23.52,24.0,25.68,26.16),'P14':('r_patch',25.68,26.16,28.72,29.2),'P15':('r_patch',28.72,29.2,30.32,30.72),'T1':('r_patch',30.32,30.72,33.76,33.76),
 'D1':('r_dad',0,.24,2.64,2.64),'R1':('r_ryder',0,.16,2.32,2.55),'R2':('r_ryder',2.32,2.55,4.88,5.28),'R3':('r_ryder',4.88,5.28,7.68,8.56),'R4':('r_ryder',7.75,8.5,11.76,11.76),'L1':('r_lily',0,0,3.04,3.36),'L2b':('r_lily',3.04,3.36,4.66,4.84),'L3':('r_lily',4.66,4.84,5.84,5.84)}
WHO={'F':(1.17,1.15,.05),'P':(1.26,1.2,.07),'T':(.76,1.12,.16),'R':(1.12,1.1,.06),'L':(1.10,1.05,.06),'D':(1.0,1.0,.42)} # pitch, speed, room
SPEED={'F1':1.2,'F2':1.2,'F3':1.2,'F4':1.18,'F14':1.05,'F15':1.03,'F16':1.0,'P14':1.08,'P15':1.1,'P13':1.12,'F9':1.12}; C={}
def line(n):
    if n in C: return C[n]
    if n=='L2': x=sob(); C[n]=(x,-60,-60); return C[n]
    f,a0,a1,b0,b1=L[n]; (a,qa),(b,qb)=((0,-99) if a1==0 else quiet(f,a0-.02,a1+.03)),((len(raw(f))/SR,-99) if b1==b0 else quiet(f,b0-.03,b1+.02)); p,t,room=WHO[n[0]]; t=SPEED.get(n,t)
    x=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-ss',f'{a:.4f}','-t',f'{b-a:.4f}','-i',f'voice/{f}.mp3','-af',f'rubberband=pitch={p}:tempo={t}:pitchq=quality:formant={"preserved" if n[0] in "FL" else "shifted"}','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,'<f4').astype(float)
    i=np.arange(len(x)); x=x*np.minimum(1,np.minimum(i/(.006*SR),i[::-1]/(.02*SR))); e=smooth(np.abs(x),2400); k=np.where(e>.04*e.max())[0]; x=x[max(0,k[0]-1500):k[-1]+3000]; x=band(x,85,15000); q=np.arange(len(x))/SR
    if n[0]=='P': # a small speaker in a tin body
        D=int(.0085*SR); y=x.copy(); y[D:]+=.42*x[:-D]; y[2*D:]+=.18*x[:-2*D]; x=band(y*(.8+.2*np.sin(2*np.pi*58*q)),190,8200,4)
    if n[0]=='T': x=band(np.tanh(x/np.abs(x).max()*3.2)*(.78+.22*np.sin(2*np.pi*44*q)),110,5200,4)
    if n[0]=='D': x=band(x,140,6800,4) # his voice comes out of the heart
    e=smooth(np.abs(x),2400); x=x*(.16/np.sqrt((x[e>.15*e.max()]**2).mean())); x=np.tanh(x*1.4)/1.4
    if room: r=np.random.default_rng(3); m=int(1.1*SR); ir=band(r.standard_normal(m)*np.exp(-6.9*np.arange(m)/m),200,5000); ir/=np.sqrt((ir**2).sum()); y=np.concatenate([x,np.zeros(m)]); M=1<<int(np.ceil(np.log2(len(y)+m))); x=y+room*np.fft.irfft(np.fft.rfft(y,M)*np.fft.rfft(ir,M),M)[:len(y)]; C[n+'!']=len(y)-m
    C[n]=(x,qa,qb); return C[n]
def sob(): # Lily crying behind the smoke: three shaky breaths
    r=np.random.default_rng(5); o=np.zeros(int(1.5*SR))
    for T,s,f in ((.0,.32,520),(.4,.28,560),(.78,.55,500)):
        t=np.arange(int(s*SR))/SR; ph=np.cumsum(f*(1.12-.35*t/s)*(1+.05*np.sin(2*np.pi*13*t)))/SR; v=2*(ph%1)-1; z=band(v,650,1250,4)+.6*band(v,2300,3300,4)+.5*band(r.standard_normal(len(t)),1500,6000,4); z*=np.sin(np.pi*t/s)**.8; i=int(T*SR); o[i:i+len(z)]+=z/np.abs(z).max()
    C['L2!']=len(o); return o*.085
GAIN={'F1':1.3,'F2':1.25,'P1':1.15,'L3':1.25,'P12':1.5,'F15':1.1,'D1':1.35,'F16':1.25,'P14':1.1,'P15':1.05,'R4':1.05,'F12':1.35,'T1':1.25,'R3':1.3,'F8':1.35,'F11':1.6,'L2':1.0,'P10':1.2,'L2b':1.2,'P11':1.2,'P9':1.8}
def lay(PL,N,SR_):
    V=np.zeros((N,2)); duck=np.ones(N); M={k:[-1]*(N*24//SR+30) for k in 'FPRLTD'}; rep=[]
    for n,w,a,z in PL['lines']:
        x=line(n)[0]*GAIN.get(n,1.15)*(1.32 if n[0]=='P' else 3.2 if n=='L2' else 1.25 if n in ('F2','F3','F4','F11','F14','T1','R3','L1') else 1.1); i=int(a*SR); x=x[:max(0,N-i)]; pan={'R':-.12,'T':-.15,'L':.08}.get(w,0) if n[0]!='F' else 0; V[i:i+len(x)]+=np.stack([x*(1-max(0,pan)),x*(1+min(0,pan))],1); k=C[n+'!']; e=smooth(np.abs(x),int(.22*SR)); e=np.clip(e/(.12*np.abs(x).max()),0,1); deep=.80 if n in ('P12','F12','R3','F1','L3') else .62; duck[i:i+len(x)]=np.minimum(duck[i:i+len(x)],1-deep*e); q=smooth(np.abs(x[:k]),int(.045*SR)); q=q/np.percentile(q[q>.02*q.max()],92)
        for f in range(int(a*24),int((a+k/SR)*24)+1):
            j=int((f/24-a)*SR)
            if 0<=j<len(q) and n!='L2': M[w][f]=round(float(min(1,q[j])),2)
    json.dump(M,open('robot_mouth.json','w')); return V,smooth(duck,int(.09*SR))
if __name__=='__main__':
    s=open('/root/.claude/projects/-home-user-Story-writer/9bb969a2-c576-544d-b9db-e2a30490a181.jsonl').read()
    for i,n in {'NDr2GOTYJF3vlcVqThBD':'r_finn','1GorhtVWAtfsty6b66Qv':'r_patch','J3d5VlG7Tiqhebjyowrg':'r_dad','dFpeMPCNZBd0fFyObIrR':'r_ryder','xNeVeHyYVsmyYEo4hGCK':'r_lily'}.items():
        if not os.path.exists(f'voice/{n}.mp3'): u=re.findall(r'https://storage\.googleapis\.com/xi-backend/[^"\\ ]*/'+i+r'/content\.mp3\?[^"\\ ]+',s)[-1]; print(n,subprocess.run(['curl','-sS','-o',f'voice/{n}.mp3','-w','%{http_code} %{size_download}',u],capture_output=True,text=True).stdout)
    D={}
    for n in list(L)+['L2']: x,qa,qb=line(n); D[n]=round(C[n+'!']/SR,3); print('%s %.2fs %d/%d'%(n,D[n],qa,qb),end=' | ')
    json.dump(D,open('robot_voice.json','w')); print('\ntotal speech',round(sum(D.values()),1))
