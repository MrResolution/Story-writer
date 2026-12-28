# The short cut of Part 2: what comes out, in seconds of the long version.
import json,sys
D=92.1; CUTS=[(0,.2),(7.0,8.3),(13.35,13.6),(23.8,23.95),(25.7,27.0),(33.0,33.25),(45.95,46.65),(47.3,50.25),(52.15,52.6),(57.93,58.65),(59.1,60.7),(64.6,65.1),(79.0,80.1),(83.65,85.6),(88.4,88.9),(91.2,91.7)]
LEN=D-sum(b-a for a,b in CUTS)
def src(t):
    for a,b in CUTS:
        if t>=a-1e-9: t+=b-a
    return t
def frames(fps=24): return [min(round(D*fps)-1,int(src(n/fps)*fps+.5)) for n in range(int(LEN*fps))]
if __name__=='__main__': f=frames(); json.dump(sorted(set(f)),open(sys.argv[1],'w')); print(round(LEN,2),len(f))
