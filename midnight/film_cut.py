# The one-minute cut: removes whole beats at shot changes. Output time -> film time.
import json, sys
CUTS=[(2.9,3.4),(5.5,5.9),(8.0,8.4),(18.285,19.45),(37.086,38.16),(40.856,42.7),(50.482,52.822),(58.9,59.48),(67.11,68.275)]
D=69.4; LEN=D-sum(b-a for a,b in CUTS)
def src(t):
    for a,b in CUTS:
        if t>=a-1e-9: t+=b-a
    return t
def frames(fps=24): return [min(round(D*fps)-1,int(src(n/fps)*fps+.5)) for n in range(int(LEN*fps))]
if __name__=='__main__':
    f=frames(); json.dump(sorted(set(f)),open(sys.argv[1],'w')); print(round(LEN,2),len(f),len(set(f)))
