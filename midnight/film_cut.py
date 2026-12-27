# The edit of Part 1: pieces of film time in playing order. 100+ and 110+ are extra fight shots.
import json, sys
D=69.4; SEGS=[(0,2.9),(3.4,5.5),(5.9,8.0),(8.4,19.45),(100,102.33),(19.45,38.16),(110,112.154),(38.16,58.9),(59.48,67.11),(68.275,69.4)]
LEN=sum(b-a for a,b in SEGS)
def src(t):
    for a,b in SEGS:
        if t<b-a-1e-9: return a+t
        t-=b-a
    return SEGS[-1][1]-1/24
def out(T):
    o=0
    for a,b in SEGS:
        if a-1e-6<=T<b: return o+T-a
        o+=b-a
    raise ValueError(T)
def frames(fps=24): return [int(src(n/fps)*fps+.5) for n in range(int(LEN*fps))]
if __name__=='__main__': f=frames(); json.dump(sorted(set(f)),open(sys.argv[1],'w')); print(round(LEN,2),len(f),len(set(f)))
