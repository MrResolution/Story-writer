# Finds the real pauses in a narration take, and moves rough cut points onto them.
import numpy as np, subprocess
SR=16000
def load(f): return np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).astype(float)
def env(x,w=.012): n=int(w*SR); return np.sqrt(np.convolve(x**2,np.ones(n)/n,'same')+1e-12)
def pauses(f,db=-34,mn=.045):
    x=load(f); e=20*np.log10(env(x)/np.percentile(env(x),95)); q=e<db; o=[]; i=0
    while i<len(q):
        if q[i]:
            j=i
            while j<len(q) and q[j]: j+=1
            if (j-i)/SR>=mn: o.append((i/SR,j/SR))
            i=j
        else: i+=1
    return x,e,o
def snap(b,ps,reach=.42):
    # nearest pause to the rough boundary, preferring longer ones
    c=[(max(0,p-b,b-q)-.35*min(q-p,.4),p,q) for p,q in ps if max(0,p-b,b-q)<reach]; return min(c)[1:] if c else None
