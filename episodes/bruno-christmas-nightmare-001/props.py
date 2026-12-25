from scene import node, label, hold, cast, ladder, bruno, sack, Random, sin

def backdrop(seconds=32):
    rng=Random(44)
    lights=''
    for i in range(19):
        x=i*30
        y=76+int(28*sin(i*.53))
        color=['#ffb22e','#ff666d','#89f2d2'][i%3]
        lights+=f'<circle cx="{x}" cy="{y}" r="8" fill="{color}"/>'
    lights='<svg width="540" height="130"><path d="M0 76Q90 139 180 76T360 76T540 76" fill="none" stroke="#0a1328" stroke-width="6"/>'+lights+'</svg>'
    houses=''
    for i in range(10):
        y=rng.randint(580,760)
        windows=''.join(node('',f'width:9px;height:15px;background:#ffce68;left:{j%3*17+8}px;top:{j//3*30+14}px;opacity:{rng.random():.2f}') for j in range(21))
        houses+=node(windows,f'left:{i*58-15}px;top:{y}px;width:59px;height:280px;background:#14233f;border-top:7px solid white')
    snow=''
    for i in range(140):
        size=rng.randrange(2,7)
        snow+=node('',f'left:{rng.randrange(540)}px;top:{rng.randrange(-450,950)}px;width:{size}px;height:{size}px;opacity:{rng.random():.2f}',cls='glint')
    street=node('','top:811px;left:-120px;width:800px;height:340px;border-radius:49%;background:linear-gradient(#a4d7e8,#5182a8)')
    return houses+street+node(snow,'',[(0,0,0,1,0),(seconds/2,10,seconds*6,1,0),(seconds,0,seconds*13,1,0)])+lights

def interview():
    journalist=cast(0,[(0,350,298,.47,6),(1.2,324,283,.51,3),(2.4,371,301,.48,-3),(4,367,286,.47,1)])
    mic=node('<svg width="170" height="100"><path d="M50 39L160 79" stroke="#091730" stroke-width="24" stroke-linecap="round"/><circle cx="42" cy="39" r="31" fill="#283144" stroke="#0b1123" stroke-width="5"/><path d="M17 36Q22 18 41 17" fill="none" stroke="#71889a" stroke-width="6"/></svg>',
             '',[(0,372,529,1,8),(.7,251,476,1,4),(1.3,280,492,1,2),(1.65,228,461,1,5),(3.8,258,494,1,-3)])
    card=label('20',0,0,90,80,55,'#20162b','#ffcb52')+label('MAN UNITED',93,0,259,80,33,'white','#bc2335')
    card+=label('ARSENAL  3 – 2  MAN UTD',0,77,352,42,21,'#fff3cb','#1e1834')
    board=node(card,'',[(0,68,664,1.15,-4),(.4,83,673,1.05,0),(3.84,83,673,1.05,0),(4,222,712,.72,0)])
    up=node(label('↑',0,0,100,100,81,'#123643','#6df8bf','border:4px solid #fff;border-radius:60px;line-height:86px'),'',[(1.98,300,294,0,8),(2.3,281,161,1.12,-6),(2.54,286,173,1,0),(3.9,285,136,1,0)])
    return node(journalist+mic+node('','left:300px;top:738px;width:260px;height:230px;background:linear-gradient(transparent,#13233e 26%)')+board+up,'',hold(0,4))

def call():
    friend=cast(2,[(15,-5,63,.53,0),(16,10,50,.51,3),(17,-12,56,.54,-2),(18.8,0,62,.52,0),(19.02,-52,23,.73,0),(19.3,-29,54,.62,-2),(21,-30,52,.63,0)])
    phone=node(friend+label('CALLER  •  STAND-IN',5,11,227,32,15,'white','#15283f')+label('●',20,20,12,12,10,'#ef4257','transparent'),'',[(15,565,180,1,7),(15.45,235,177,1.08,-4),(15.68,254,171,1,2),(18.88,250,170,1,2),(19,232,143,1.1,-4),(19.24,248,162,1.03,1),(20.99,243,150,1.04,0)],'center','phone')
    question=node(label('England going well?',0,0,325,61,29,'#152138','#ffedbc'),'',[(15.63,140,624,0,0),(15.9,127,635,1,0),(17.57,127,635,1,0),(17.75,156,629,0,0)],'center')
    answer=node(label('20',0,0,93,91,58,'#161931','#ffcc5b')+label('MAN UTD',94,0,215,91,36,'white','#c91d39'),'',[(17.64,100,980,1,10),(18.24,102,602,1.09,-8),(18.54,109,629,1,-3),(21,112,619,1,2)])
    return node(phone+question+answer,'',hold(15,21))

def present():
    santa=cast(1,[(21,550,307,.53,-5),(21.63,242,302,.5,2),(22.5,257,252,.51,4),(23.8,232,326,.51,1),(25.7,254,303,.5,1),(26.25,297,306,.45,7),(27.45,283,305,.45,6),(27.9,343,303,.43,2),(28.3,340,298,.43,2),(28.75,395,333,.4,-6),(29.3,424,330,.39,-4),(29.94,590,356,.32,0)])
    box=node('','',[(21.35,570,583,1,-8),(22.16,287,556,1,3),(23.5,148,613,1,0),(25.4,148,613,1,0),(25.58,140,628,1.08,0,1,.85),(25.77,153,600,.96,0),(26,148,613,1,0),(29.8,148,613,1,0),(30,163,1000,1,0)],'center','gift')
    bow='<svg width="210" height="79"><path d="M105 70Q5 62 37 24Q64 5 105 70Q150 4 176 22Q198 63 105 70" fill="#ffcf34" stroke="#61253b" stroke-width="6"/></svg>'
    lid=node(bow+node('','top:62px;width:210px;height:46px;border-radius:8px;border:5px solid #491632;background:linear-gradient(90deg,#f33546 42%,#ffca2e 42% 58%,#f33546 58%)'),'',[(21.35,560,501,1,-8),(22.16,277,472,1,3),(23.5,138,529,1,0),(25.4,138,529,1,0),(25.58,128,550,1.08,3),(26.12,780,-160,1,118)])
    wish=node(label('+3 POINTS',0,0,244,82,39,'#24354a','#fff6d8','border:5px solid #ffb831;border-radius:44px;line-height:72px')+node('','left:60px;top:76px;width:25px;height:25px;background:#fff4d9;border-radius:50%'),'',[(22.64,83,187,0,0),(23,57,121,1.1,-7),(23.3,54,129,1,-4),(25.5,54,129,1,-4),(25.72,37,146,0,0)],'center')
    route="""<svg width="330" height="230"><path d="M6 20Q170 22 137 87T327 151" stroke="#84bec1" stroke-width="13" fill="none"/><path d="M52 44C116 8 325 80 163 98S95 159 229 134" fill="none" stroke="#923645" stroke-dasharray="11 6" stroke-width="7"/><circle cx="52" cy="44" r="12" fill="#143849"/><path d="M204 112l48 44m-45 0l44 -44" stroke="#d52132" stroke-width="13"/></svg>"""
    paper=node(route+label('CHAMPIONSHIP',8,166,313,52,32,'white','#9e2537'),'',[(25.65,252,630,0,0),(26,76,551,1.18,-7),(26.28,92,553,1,-4),(27.3,83,538,1.06,3),(29.96,96,563,1,-5),(30.1,137,990,1,5)],'center','map')
    bank=node('','left:228px;top:661px;width:430px;height:370px;border-radius:55% 0 0 0;background:linear-gradient(#c8ecf4,#5790ac 80%)')
    return node(santa+bank+box+lid+wish+paper,'',hold(21,30.15))

def stage():
    dream=node('','width:540px;height:960px;background:radial-gradient(circle,#fff9cd,#aeece3)',[(3.81,0,0,1,0,0),(4.05,0,0,1,0,1),(4.44,0,0,1,0,0)])
    stars=''.join(node('','width:7px;height:330px;background:linear-gradient(#fff6b4,transparent);border-radius:100%;left:270px;top:446px;transform-origin:0 0;transform:rotate('+str(i*15)+'deg) translateY(285px)') for i in range(24))
    impact=node(stars,'',[(29.97,0,0,1,0,0),(30.12,0,0,1,0,1),(30.45,0,0,1.15,3,.4),(32,0,0,1.11,5,.28)],'270px 446px')
    banner=label('FICTIONAL PARODY   /   MOTION DRAFT',65,28,410,37,17,'#fff0c5','#10192edb')
    return backdrop()+node(ladder(),'',hold(4.08,15))+bruno()+node(sack(),'',hold(8.5,15))+interview()+call()+present()+dream+impact+banner

def validation_stage():
    # Adapt the Christmas gift and map to the six-second reaction insert.
    present_box=node('','',[(0,584,625,1,4),(1.35,564,610,1,3),(1.9,319,559,.94,-5),
                             (2.65,303,596,.96,1),(3.95,297,603,1,0),(4.49,340,792,1,15),(5,510,1050,1,29)],'center','gift')
    lid=node('','width:206px;height:52px;background:#fa4042;border:5px solid #46152c;border-radius:9px',
             [(0,580,594,1,4),(1.35,558,579,1,3),(1.9,311,531,.94,-5),(2.4,299,560,1,1),(2.8,609,194,1,87)])
    card=node(label('CHAMPIONSHIP',0,0,304,65,31,'#fff5d3','#a51d37','border:5px solid #ffdd86'),
              '',[(2.49,404,619,0,0),(2.9,182,571,1.03,-7),(3.25,193,573,1,-4),
                  (4.14,190,571,1,-4),(4.6,200,773,1,9),(5.04,327,1060,1,15)],'center')
    return backdrop(6)+bruno(True)+present_box+lid+card
