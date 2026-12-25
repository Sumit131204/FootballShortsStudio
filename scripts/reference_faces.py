"""Timestamped study plates from registered sources only."""
from reference_index import D,V,R,load,cv,np
shots=[(1,2,.5,.63),(1,12,.5,.64),(2,8,.48,.42),(2,22,.6,.36),(3,13,.53,.44),(4,11.4,.42,.49),(5,21,.48,.43),(6,6,.43,.48),(7,4,.55,.43),(7,21,.54,.45),(8,9,.6,.41),(9,24,.55,.45),(9,36,.4,.4),(10,3,.35,.436),(10,51,.66,.68),(11,10,.43,.66),(12,9,.68,.3),(12,18,.49,.52),(13,12,.49,.39),(13,28,.5,.48),(14,16,.5,.48),(14,20,.51,.47),(14,27,.47,.59),(14,38,.53,.64)]
def build():
    sources={v['id']:R/k for k,v in load(D/'registry.json')['sources'].items()}
    for b in range(0,len(shots),12):
        plate=[]
        for i,s,x,y in shots[b:b+12]:
            k='R%02d'%i
            cap=cv.VideoCapture(str(sources[k]));cap.set(0,s*1000)
            ok,t=cap.read();cap.release()
            h,w=t.shape[:2]; l=int(w*.45)
            u=max(l,min(w-l,int(w*x)));v=max(l,min(h-l,int(h*y)))
            crop=cv.resize(t[v-l:v+l,u-l:u+l],(300,300),interpolation=cv.INTER_AREA)
            cv.rectangle(crop,(0,0),(112,19),(0,0,0),-1)
            cv.putText(crop,f'{k} {s}s',(2,15),0,.5,(255,255,255),1)
            plate.append(crop)
        out=D/'facial-anatomy';out.mkdir(exist_ok=True)
        cv.imwrite(str(out/f'plate{1+b//12}.jpg'),np.vstack([np.hstack(plate[j:j+3]) for j in range(0,12,3)]))
if __name__=='__main__':build()
