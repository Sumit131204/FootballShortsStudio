exec((__import__('pathlib').Path(__file__).parent/'stills.py').read_text(encoding='utf8').split("scene(45,")[0])
import shutil
ff('-i',dirs[1]/'poses/trap.png','-vf','crop=116:86:481:323',c/'screen.png')
join(dirs[1]/'poses/tap.png',[(dirs[1]/'poses/pay.png',0,0,0),(c/'screen.png',481,323,116)])
join(c/'T180.png',[(c/'table_detail.png',0,0,0),(p/'T_salt.png',191,8,68),(dirs[1]/'poses/tap.png',-27,-20,565),(p/'T_salt.png',191,621,68)])
join(c/'M102.png',[(b/'M.png',0,0,0),(b/'M_front.png',0,984,837),(actor(0,'reach','notice'),-27,476,469),(actor(1,'rest','smug'),375,466,480),(p/'M_bill.png',260,1056,182),(p/'M_cuff.png',-43,1087,340),(p/'M_coffee.png',655,1051,119),(p/'M_salt.png',410,1150,38),(p/'M_fork.png',671,1162,128)])
for i,key,face in [(0,'steady','hope'),(1,'offer','polite')]:
 dst=dirs[i]/'master/front.png'
 src=actor(i,key,face)
 if not dst.exists():shutil.copyfile(src,dst)
 assert src.read_bytes()==dst.read_bytes()
def sheet(names,columns,w,h,name):
 args=[];f=''
 for i,n in enumerate(names):
  args+=['-i',n]
  f+=f'[{i}:v]scale={w}:{h}:force_original_aspect_ratio=decrease,pad={w}:{h}:(ow-iw)/2:(oh-ih)/2:color=black@0,format=rgba,setsar=1[v{i}];'
 f+=''.join('[v%d]'%i for i in range(len(names)))+f'xstack=inputs={len(names)}:layout='+'|'.join(f'{i%columns*(w+6)}_{i//columns*(h+6)}' for i in range(len(names)))+f':fill=0x00000000[mont];color=c=0xffefd3:s={columns*(w+6)-6}x{len(names)//columns*(h+6)-6},format=rgba[mat];[mat][mont]overlay=format=rgb'
 ff(*args,'-filter_complex',f,'-frames:v','1',c/name)
sheet([c/(n+'.png') for n in 'T12 T18 M45 M70 M102 M111 T156 T171 T180 T188 G0 G1 G2 M254 M289'.split()],5,270,480,'contacts.png')
sheet([c/(n+'.png') for n in 'M70 M111 M289'.split()],3,360,640,'cafe.png')
sheet([d/'master/front.png' for d in dirs],2,480,608,'masters.png')
sheet([d/'aligned-sprites'/(n+'.png') for d,ns in zip(dirs,['hope puzzled glare narrow blink notice spark plot laugh','bite polite chew smug shock heavy squeeze side sheepish']) for n in ns.split()],6,240,270,'acting.png')

