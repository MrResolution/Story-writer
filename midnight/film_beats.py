# One beat map for the whole film: Funk 2 (Voltar), Funk 1 (Gorr), Funk 3 (Solon)
import json
exec(open('songs.py').read().split("if __name__")[0])
SEG=[('funk_2_long_drop.mp3',16,0,28.79,0,16.556,.5826,15.66),('funk_1_first_pick.mp3',18,28.79,41.93,31.70-17.42,17.42,.5386,17.42),('funk_3_hardest_hit.mp3',11,41.93,54.76,45.40-9.83,9.83+.40,.5852,9.83),('funk_2_long_drop.mp3',16,100,102.33,100-28.79,28.79,.5826,15.66),('funk_1_first_pick.mp3',18,110,112.154,110-28.19,28.19,.5386,17.42)]
FPS=24; NF=int(113*FPS); K=[]; G=[15.66]; B=[[0]*NF for _ in range(8)]
for f,ref,a,b,off,g0,per,drop in SEG:
    x,S,fq,T,fl=an(f)
    ks=[(round(t+off,3),v) for t,v in kicks(T,fl,ref) if a<=t+off<b and t>drop-.03]; K+=ks
    g=[drop+off] if off and a<90 else []; g+=[g0+off+i*per for i in range(200)]; G+=[round(q,3) for q in g if max(a,drop+off)-.001<=q<b-.1]
    for n,(lo,hi) in enumerate(((30,90),(90,180),(180,350),(350,700),(700,1400),(1400,2800),(2800,5500),(5500,10000))):
        v=S[:,(fq>=lo)&(fq<hi)].mean(1); v=np.convolve(v,np.ones(5)/5,'same')/np.percentile(v[T>ref],97)
        for i in range(int(a*FPS),min(NF,int(b*FPS))): B[n][i]=round(float(np.clip(np.interp(i/FPS-off,T,v),0,1.2)),2)
G=sorted(set(G)); G=[q for i,q in enumerate(G) if i==0 or q-G[i-1]>.2]
json.dump({'kicks':K,'grid':G,'bands':B},open('/home/user/Story-writer/midnight/film_beats.json','w')); print(len(K),len(G),[q for q in G if q>28],[k for k in K if 31<k[0]<33 or 45<k[0]<47])
