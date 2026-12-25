"""Compare captured frames without encoding any moving media."""
from reference_v3 import D,paths,c,n,tile,sheet
import itertools
times=[[3,6,15,25,35,43,51],[4,8,10,17,19,22,26],[2,7,9,11,14,17,20],[2,5,7,12,21,27,36],[2,5,7,12,21,27,36],[0,1,2,3,4,5,5.7],[1,2,3,4,5,6,9],[0,2,3,4,5,6,7],[1,2,3,4,5,6,9]]
ranges=[(36,39),(16,19),(13,16),(19,22),(19,22),(2,5),(3,6),(4,7),(2,5)]
faces=[(3,.35,.436),(10,.43,.66),(9,.73,.21),(5,.68,.52),(5,.68,.52),(4,.49,.39),(1,.32,.33),(6,.5,.398),(3,.36,.37)]
def run():
    rows=[]; moves=[]; details=[]; sounds=[]; notes=[]
    for key,p,ts,(a,b),(t,x,y) in zip('ABCVFEDXT',paths,times,ranges,faces):
        data=n.loadtxt(D/(key+'.csv'),skiprows=1,delimiter=',')
        au=n.loadtxt(D/(key+'-audio.csv'),delimiter=',')
        seg=data[a*30:b*30]

        quiet=[]
        for off,grp in itertools.groupby(enumerate(au[:,1]),lambda e:e[1]<-50):
            g=list(grp)
            if off and len(g)>=6: quiet.append((g[0][0]/20,(g[-1][0]+1)/20))
        notes.append(f"{key} {a}-{b} "+str([round(float((seg[:,3]>v).sum()/3),1) for v in [.002,.01,.05]])+' quiet '+str(quiet))
        strip=n.full((100,980,3),24,n.uint8)
        for i,(_,db,fl,hz) in enumerate(au):
            u=int(i*980/len(au));c.line(strip,(u,94),(u,int(94-max(0,65+db))),(191,180,46),2)
            if fl>n.percentile(au[:,2],98):c.line(strip,(u,20),(u,34),(80,130,255),2)
        c.putText(strip,key+'   0 - %.2fs'%(len(data)/30),(2,15),0,.5,(245,245,245),1)
        sounds.append(strip)
        v=c.VideoCapture(str(p)); cache={}
        wanted={round(s*30) for s in ts+[t]}|set(range(a*30,b*30,9))
        if key in 'ABC': wanted.update(range(a*30,b*30))
        for i in range(max(wanted)+1):
            v.grab()
            if i in wanted: cache[i]=v.retrieve()[1]
        rows.extend(tile(cache[round(s*30)],f'{key} {s}',156,277) for s in ts)
        moves.extend(tile(cache[i],f'{key} {i}',106,188) for i in range(a*30,b*30,9))
        if key in 'ABC':sheet(key+'motion',[tile(cache[i],str(i),85,151) for i in range(a*30,b*30)],15)
        im=cache[round(t*30)];h,w=im.shape[:2];r=int(.29*w);u=max(0,min(w-2*r,int(x*w)-r));j=max(0,min(h-2*r,int(y*h)-r))
        details.append(tile(im[j:j+r*2,u:u+r*2],f'{key} {t}',248,248))
    for name,ims,m in [('compare',rows,7),('movement',moves,10),('faces',details,3),('audio',sounds,1)]: sheet(name,ims,m)
    for key,p,times in zip('ABC',paths,[[3,15.5,25,35,51],[10,19.6,26],[2,9,17]]):
        v=c.VideoCapture(str(p))
        ims=[]
        for t in times:
            v.set(1,int(t*30))
            ims.append(tile(v.read()[1],str(t),336,594))
        sheet(key+'detail',ims,len(ims))
    for key,p,times in zip('ABC',paths,[[41.5,42,42.25,42.6,42.8,43.1,44,46,47.9,48.5],[11,11.5,12,12.5,13,13.5,14,19,20,21],[9.8,10,10.4,10.7,11,11.4,11.7,12,16.5,17.5]]):
        v=c.VideoCapture(str(p))
        ims=[]
        for t in times:
            v.set(1,int(t*30))
            ims.append(tile(v.read()[1],str(t),140,248))
        sheet(key+'action',ims,10)
    (D/'metrics.txt').write_text('\n'.join(notes))
if __name__=='__main__':run()

