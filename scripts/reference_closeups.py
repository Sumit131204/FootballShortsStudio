"""Selected reaction windows. Largest local change and adjacent exposures."""
from reference_index import D,V,R,cv,np,load
WINDOWS=[(1,9,13,.5,.64),(2,19,22,.55,.4),(3,10.8,13.5,.63,.43),(4,10.4,11.7,.31,.45),(5,17,21,.65,.44),(6,3.3,5,.36,.45),(7,4,6,.5,.42),(8,7,10,.52,.46),(9,23,26,.56,.56),(10,3,6,.35,.43),(11,19,22,.65,.5),(12,9,11,.75,.25),(13,9,13,.52,.47),(14,18,22,.5,.47)]
def build():
    sources={v['id']:R/k for k,v in load(D/'registry.json')['sources'].items()}
    plates=[]
    for i,start,end,x,y in WINDOWS:
        k='R%02d'%i
        cap=cv.VideoCapture(str(sources[k]));f=round(start*30);cap.set(1,f)
        crops=[]
        for j in range(f,round(end*30)):
            ok,t=cap.read()
            if not ok:break
            h,w=t.shape[:2];l=int(w*.24)
            u,v=int(x*w),int(y*h)
            crops.append(cv.resize(t[v-l:v+l,u-l:u+l],(160,160),interpolation=cv.INTER_AREA))
        cap.release()
        diff=[cv.absdiff(a,b).mean() for a,b in zip(crops,crops[1:])]
        peak=int(np.argmax(diff))+1
        row=[]
        for n in (-8,-2,-1,0,1,2,7):
            a=min(len(crops)-1,max(0,peak+n))
            t=crops[a].copy();cv.rectangle(t,(0,0),(84,16),(0,0,0),-1)
            cv.putText(t,'%s %.2f'%(k,(f+a)/30),(1,12),0,.38,(255,255,255),1,cv.LINE_AA)
            row.append(t)
        plates.append(np.hstack(row))
    for i in range(2):cv.imwrite(str(D/'facial-anatomy'/f'reactions{i+1}.jpg'),np.vstack(plates[i*7:i*7+7]))
if __name__=='__main__':build()
