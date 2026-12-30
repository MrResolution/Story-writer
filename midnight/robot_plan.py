# Timeline of "I Never Gave You Tears": shots with their spoken lines. Durations come from the recorded voices when they exist.
import json,sys,os
V=json.load(open('robot_voice.json')) if os.path.exists('robot_voice.json') else {}
SAY={'F1':"My robot had three percent left. And he spent it saving my bully's little sister.",'F2':"In this town, every kid has a robot. Except me.",'F3':"So when I found a heart in the trash, still warm...",'F4':"I built my own friend.",'P1':"Hello, Finn.",'F5':"How do you know my name?",'P2':"I do not know. What is a friend?",'F6':"Someone who stays.",'F7':"Be gentle. Small things need us.",'P3':"Gentle. Saved.",'R1':"What is THAT? A toaster?",'P4':"I cannot make toast. I am sorry.",'F8':"Stop it!",'R2':"It's garbage, Finn. Just like you.",'L1':"I like your robot. He's the best one.",'P6':"Finn, are you leaking?",'F9':"It's called crying. It happens when something hurts.",'P7':"Can I fix it?",'F10':"You just did.",'P8':"Why is the sky orange?",'F11':"That's Lily's house!",'R3':"My sister's still inside! Titan, go!",'T1':"Danger too high. Request denied.",'F12':"Patch, no! You only have twelve percent!",'P9':"Then please count for me.",'P10':"Lily?",'L2':"(crying)",'L2b':"Are you scared?",'P11':"I do not know that word. Hold my hand.",'L3':"The roof!",'P12':"A friend is someone who STAYS!",'P13':"Small things need us.",'R4':"He saved her... and I called him garbage.",'P14':"Finn... I finally made toast.",'P15':"I am leaking again.",'F14':"No, Patch. You're crying.",'F15':"I never gave you tears.",'D1':"No, Finn. I did.",'F16':"Dad?"}
dur=lambda k: V.get(k) or (1.0 if k=='L2' else .18+len(SAY[k].split())*(.33 if k[0] in 'PTD' else .27)+.16*SAY[k].count('.'))
# shot, picture, lead-in, [line, gap after]..., tail, minimum length
S=[('H','12',.25,[('F1',0)],.45,4.8),('title','01',.7,[('F2',0)],.35,4.0),('heart','02',.3,[('F3',0)],.35,3.8),('build','n1',.5,[('F4',0)],1.4,3.3),('wake','03',1.05,[('P1',.15),('F5',.2),('P2',.2),('F6',0)],.55,0),('gentle','n2',.6,[('F7',.2),('P3',0)],.4,4.0),('klass','04',.45,[('R1',.45),('P4',0)],.6,0),('arm','05',1.35,[('F8',.35),('R2',0)],.7,0),('star','06',.75,[('L1',0)],1.2,4.2),('leak','07',.5,[('P6',.25),('F9',.25),('P7',.2),('F10',0)],.55,0),('sky','08',.8,[('P8',.6),('F11',0)],.35,0),('run','n3',0,[],0,2.4),('fire','09',.35,[('R3',.25),('T1',.3),('F12',.25),('P9',0)],1.6,0),('search','n4',.9,[('P10',.5),('L2',0)],.55,3.6),('found','10',.6,[('L2b',.4),('P11',0)],.55,0),('roof','n5',.45,[('L3',.35),('P12',0)],.55,3.9),('giant','11',0,[],0,4.7),('fade','n6',1.3,[('P13',0)],.7,3.6),('sorry','13',.45,[('R4',0)],.35,0),('cryy','13',1.2,[('P14',.45),('P15',.3),('F14',0)],.5,0),('dad','14',2.0,[('F15',1.1),('D1',.5),('F16',0)],.7,0),('follow','15',0,[],0,3.3)]
T=0; shots=[]; lines=[]
for k,c,a,L,z,m in S:
    t=T+a
    for n,g in L: lines.append([n,n[0] if n!='L2' else 'L',round(t,3),round(t+dur(n),3)]); t+=dur(n)+g
    e=max(t+z,T+m); shots.append([k,c,round(T*24)/24,round(e*24)/24]); T=round(e*24)/24
json.dump({'shots':shots,'lines':lines},open('robot_plan.json','w'))
if not V: # placeholder mouths until the voices exist
    import math; M={w:[-1]*int(T*24+30) for w in 'FPRLTD'}
    for n,w,a,z in lines:
        for f in range(int(a*24),int(z*24)): M[w][f]=round(abs(math.sin(f*.9))*(.5+.5*abs(math.sin(f*.23))),2)
    json.dump(M,open('robot_mouth.json','w'))
if __name__=='__main__': print('length',round(T,2)); print(' '.join('%s %.1f'%(s[0],s[2]) for s in shots))
