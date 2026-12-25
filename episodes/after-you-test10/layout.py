from motion import *
o=Image.new('RGB',(540*3,510*3),'#279856')
for k,f in enumerate([0,60,69,98,108,146,166,226,285]):
 a=Image.new('RGBA',(540,960),'#18994d')
 for i in range(2):
  b,c,(x,y,ang,s,h)=player(i,f)
  a.alpha_composite(Image.fromarray(b[:,:,[2,1,0,3]]).resize((472,474)),(round(c-236),261))
  head=Image.open(D/f'{i}{h}.png').resize((round(s),round(s)))
  tmp=Image.new('RGBA',a.size);tmp.alpha_composite(head,(round(x-s/2),round(y-s)));a.alpha_composite(tmp.rotate(-ang,center=(x,y)))
 o.paste(a.crop((0,240,540,750)),(k%3*540,k//3*510))
o.resize((1080,1020)).save(D/'layout.png')
