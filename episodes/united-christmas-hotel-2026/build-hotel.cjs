const fs=require('fs'),sharp=require('../../tools/hyperframes/node_modules/sharp')
process.chdir(__dirname+'/../..')
const D='episodes/united-christmas-hotel-2026/visuals-v1/',A={},scenes=[],ink='#211728',gold='#ffc34e',cream='#fff6dd',red='#e9263e',navy='#22304b'
const many=(n,f)=>Array.from({length:n},(_,i)=>f(i)).join('')
const p=(d,c='none',w=3,l=ink)=>'<path d="'+d+'" fill="'+c+'" stroke="'+l+'" stroke-width="'+w+'"/>'
const r=(x,y,w,h,c,b=0,t=0,l=ink)=>'<rect x="'+x+'" y="'+y+'" width="'+w+'" height="'+h+'" rx="'+t+'" fill="'+c+'" stroke="'+l+'" stroke-width="'+b+'"/>'
const e=(x,y,a,b,c,w=0,l=ink)=>'<ellipse cx="'+x+'" cy="'+y+'" rx="'+a+'" ry="'+b+'" fill="'+c+'" stroke-width="'+w+'" stroke="'+l+'"/>'
const g=(x,y,s,v,t=0)=>'<g transform="translate('+x+' '+y+') rotate('+t+') scale('+s+')">'+v+'</g>'
const txt=(x,y,s,t,c=cream)=>'<text x="'+x+'" y="'+y+'" font-family="Arial" font-weight="900" font-size="'+s+'" text-anchor="middle" fill="'+c+'">'+t+'</text>'
const shadow=(x,y,w)=>e(x,y,w,w*.14,'#21172942')
const grad=(a,b)=>'<defs><linearGradient id="wall" x2="0" y2="1"><stop stop-color="'+a+'"/><stop offset="1" stop-color="'+b+'"/></linearGradient></defs>'+r(-54,-96,648,1152,'url(#wall)')
const glow=(x,y,w,c)=>'<defs><radialGradient id="G'+x+'"><stop stop-color="'+c+'"/><stop offset="1" stop-color="'+c+'" stop-opacity="0"/></radialGradient></defs>'+e(x,y,w,w,'url(#G'+x+')')
const star=(x,y,s)=>g(x,y,s,p('M0 -22L6 -7L22 -6L10 5L14 21L0 12L-15 21L-10 5L-22 -6L-6 -8Z',gold,2))
function add(k,v,b=false,anchors={}){A[k]={v,anchors,path:'assets/'+(b?'backgrounds':'props')+'/league_hotel_v1/'+k+'.png',type:b?'background':'prop'}}
const put=(k,x=0,y=0,s=1,t=0)=>[k,x,y,s,t]
const shot=(title,...layers)=>scenes.push({title,layers})
const rails=(y,c)=>r(-60,y,660,18,c,3)+r(-60,y+5,660,3,'#ffffff60')
function tiles(y,c,l){return r(-60,y,660,1060-y,c)+many(9,i=>p('M'+(i*94-104)+' 1062L'+(100+i*43)+' '+y,'none',2,l))+[28,73,148,262].map(i=>p('M-60 '+(y+i)+'h660','none',2,l)).join('')+rails(y-14,l)}
const holly=g(0,0,1,p('M0 0Q-27 2 -33 -16Q-11 -20 0 0Q10 -20 32 -18Q25 1 0 0','#258054',2)+e(0,0,6,6,red,2)+e(9,-5,5,5,red,2))
function lights(y){return p('M-60 '+y+' q330 120 660 0','none',3)+many(13,i=>{let u=(i+1)/14,x=-60+660*u,h=y+240*u*(1-u);return g(x,h,1,r(-3,0,6,9,ink)+e(0,13,5,8,[gold,cream,'#6ce1d0',red][i%4],1.6),15-i*2)})}
add('lift',grad('#711330','#ce4350')+r(95,107,381,682,'#9d2539',4,9)+r(115,141,340,605,'#ba3243',2,4,'#f69960')+many(3,i=>r(127+i*109,222,99,473,'#ae273b',2,7,'#852136'))+rails(603,'#d39c4e')+tiles(756,'#cc8d7e','#945257'),true)
add('jambs',[-40,476].map(x=>r(x,-100,146,1156,'#612037',4)+r(x+5,-100,127,1156,'#812640')+r(x===476?x:x+124,-100,19,1156,'#db9d50',3)+r(x===476?x+4:x+128,-100,4,1156,cream)).join('')+r(99,755,386,22,'#f1c583',3)+many(3,i=>r(107,759+i*5,368,2,'#8b5b4e')))
add('fairy_lights',lights(20))
add('doors',r(105,110,370,644,'#b78f6f',3)+r(286,110,6,644,navy)+r(294,110,4,644,cream))
for(let i=15;i<=20;i++)add('counter_'+i,r(-77,-39,154,78,'#e5a348',4,14)+r(-68,-31,136,62,'#291d2d',2,10)+txt(-12,19,54,i,gold)+p('M34 -5h23L45 9Z',red,0))
for(let on of [0,1])add('score_'+on,r(-80,-65,160,130,'#d69647',4,13)+r(-72,-57,144,114,on?'#ef2939':'#702039',3,9)+txt(0,-30,21,'ARSENAL')+txt(0,10,40,'3-2',gold)+txt(0,40,20,'MAN UNITED'),false,{press:[0,0]})
add('cable',r(-6,-175,12,350,'#8a8b91',3)+many(32,i=>p('M-5 '+(-172+i*11)+'l10 7','none',2)))
add('fray',p('M-6 -120V0l-7 17M0 -120V0l3 11M6 -120V0l10 8','none',5))
add('cake',shadow(0,55,93)+e(0,45,98,15,cream,3)+p('M-76 -29V34C-68 61 72 61 76 34V-29Z','#693036',4)+p('M-76 4Q-70 32 76 4V16Q0 45 -76 16Z','#eea27e',2)+p('M-76 -29C-90 -57 80 -60 77 -29V-3Q69 15 62 -3Q55 -15 47 3Q37 35 26 0Q23 -10 11 -1Q3 6 -14 -5Q-22 -7 -30 6Q-42 20 -47 -2Q-50 -13 -59 -7Q-74 7 -76 -9Z',cream,3)+g(0,-34,1.3,holly),false,{palms:[[-63,51],[63,51]]})
add('icing',p('M-74 -49Q0 -74 76 -36L62 -17Q48 -34 45 6Q35 27 29 -10Q21 -36 8 -19Q-7 6 -13 -23Q-39 -41 -47 -8Q-55 16 -66 -27Z',cream,3)+g(0,-45,1,holly))
shot('Going down',put('lift'),put('fairy_lights'),put('jambs'),put('counter_20',285,172),put('letter_strip',285,102,.76),put('score_1',94,412,.94),put('cake',298,516,.95))
let wall=grad('#354469','#92bbd9')+many(12,i=>many(5,j=>r(-120+144*j+(i%2)*72,22+i*61,139,56,['#ffffff0d','#19295613','#ffffff19'][(i+j)%3],0,6)))+tiles(743,'#829fc1','#536e95')+p('M46 320l57 33 -15 28 42 42 -22 57m-20 -99l-63 6M489 740l-20 -86 28 -24 -21 -39','none',3,'#354264')
add('cellar',wall,true)
add('frost_pipe',r(-60,91,660,42,'#5b7694',4)+r(-60,98,660,9,'#a4cee0')+[64,375].map(x=>r(x,84,30,57,'#7791aa',3,3)).join('')+p('M-60 92Q20 64 89 89T244 84T420 80T600 86V103H462L448 174L441 103H422L412 141L401 102H168L151 144L143 103H91L82 166L71 102H-60Z','#d0f3ff',2))
add('cracks',p('M267 789L189 799L164 824L94 837M189 799L122 780M265 789L372 797L399 831L457 827','none',4,'#27375a'))
add('calendar',p('M-65 -68L0 -108L65 -68','none',3)+e(0,-108,5,5,ink)+r(-93,-65,192,149,'#26365550',0,6)+r(-100,-74,192,147,cream,4,6)+r(-100,-74,192,42,'#b92236',3,4)+txt(-4,-45,23,'DECEMBER')+txt(-5,43,68,'1936',navy)+p('M63 73L92 47H63Z','#d6bea0',2))
add('candle',glow(0,-87,186,'#ffb447bf')+shadow(0,3,61)+e(0,-4,46,10,navy,3)+r(-17,-74,34,70,'#ffda87',3,6)+p('M0 -74V-87')+p('M0 -83Q-22 -91 4 -130Q28 -94 0 -83Z','#ffae2d',2)+e(1,-94,6,11,cream))
add('blanket',p('M-116 70Q-102 -41 -78 -55L-32 -84Q-22 -33 0 -7Q21 -37 31 -84L92 -45L109 85Q-50 103 -116 70Z','#ae1635',4)+p('M-109 51Q-40 80 105 61','none',11,cream)+txt(0,42,30,'UNITED'))
add('rat',shadow(0,0,38)+p('M-21 -10Q-53 -31 -63 -11T-95 -15','none',3,'#562a44')+p('M-34 -9Q-17 -46 10 -25L42 -8Q12 6 -34 -9Z','#5a5268',3)+e(10,-26,8,8,'#b88990',2)+e(24,-15,3,3,cream)+e(42,-8,4,4,ink))
const bones=p('M-25 -53L-67 53L-52 147L-85 154M18 -49L73 30L70 133L95 145M-46 -182L-109 -78L-94 -9M45 -184L97 -106L95 -29','none',19)+p('M-25 -53L-67 53L-52 147L-85 154M18 -49L73 30L70 133L95 145M-46 -182L-109 -78L-94 -9M45 -184L97 -106L95 -29','none',11,'#e4d6b8')
add('last_guest',shadow(0,162,116)+bones+p('M-38 -218L-96 -170L-69 -134L-49 -147L-55 -40Q-4 -26 57 -40L52 -147L73 -136L99 -177L40 -218Z','#bd2438',4)+txt(0,-142,25,'UNITED')+txt(0,-71,61,'36')+g(-6,-246,1,e(0,-19,60,54,'#efe1c5',4)+r(-32,4,64,46,'#efe1c5',3,15)+e(-24,-16,17,21,ink)+e(23,-16,16,20,ink)+p('M-5 10L0 -1L7 10Z',ink,1)+p('M-29 30H30M-17 23V39M0 23V40M16 23V39'),-13))
const cellar=[put('cellar'),put('frost_pipe'),put('cracks'),put('last_guest',414,635,.79),put('calendar',380,294,.88,-5)]
shot('The last guest',...cellar,put('candle',103,747,.97),put('rat',223,832))
const ball=e(0,0,17,17,cream,2)+p('M-7 -3L0 -9L8 -4L5 5L-4 6Z',ink,1)+p('M0 -9L0 -16M8 -4L16 -4M5 5L10 13M-4 6L-10 13M-7 -3L-15 -6','none',2)
const tree=r(-13,-36,26,45,'#643826',3)+many(4,i=>g(0,-32-i*55,1-i*.14,p('M0 -163L-111 0Q-63 -3 -59 -10Q-10 27 22 0Q77 17 105 -7Z',i%2?'#188353':'#136648',3)+p('M-71 -60Q0 -6 65 -65','none',5,gold)+g(-46,-29,1,ball)+e(32,-29,11,11,red,2)+e(-9,-80,7,7,gold)))+star(0,-302,1.34)
add('football_tree',tree)
add('suite',grad('#8f1236','#ef6852')+r(-54,370,650,80,'#b5503e')+rails(397,'#cb873b')+r(-54,414,650,700,'#2d273f')+many(9,i=>r(-50+82*i,416,8,670,'#514458'))+r(-54,484,246,265,'#569bd2',4)+r(366,482,230,260,'#62a7dd',4)+r(195,413,169,670,'#17172c',3)+r(208,413,5,670,'#565772')+r(348,413,5,670,'#565772'),true)
add('velvet',p('M-60 -100H600V71Q470 170 399 83Q267 154 146 82Q42 155 -60 78Z','#9f1232',4)+p('M-28 94Q85 153 146 82Q267 154 399 83Q470 170 565 89','none',7,gold)+lights(-13))
add('balcony',[-25,365].map(x=>g(x,0,1,many(7,i=>r(33*i,657,9,93,'#9bdaff',2))+r(0,643,218,17,'#bbebff',3,6)+r(0,738,221,46,'#3979b9',3))).join('')+txt(92,772,30,'2ND')+txt(444,772,25,'CITY'))
add('spyglass',p('M-49 -14H45V16H-49Z',gold,3)+r(-56,-22,25,43,'#a95e21',3,4)+r(19,-22,52,44,'#df932e',3,4)+r(63,-26,13,52,'#ffdd77',3,3)+e(77,0,9,24,'#a3ddfc',3)+p('M-19 -6H46','none',4,cream))
add('box',r(-78,-47,156,112,'#fdc352',4,6)+r(-78,-47,156,29,'#da7229')+r(-15,-42,30,105,red,2)+r(-85,-66,170,39,'#ffe586',4,5)+r(-16,-65,32,37,red,2)+p('M0 -65Q-87 -63 -56 -106Q-35 -126 0 -65Q43 -132 61 -96Q73 -59 0 -65Z',red,4)+e(1,-72,15,13,'#fb5254',3)+p('M-47 -93L-19 -75M49 -94L22 -76','none',4,'#aa1533'),false,{base:[0,65],bow:[0,-72]})
add('torn_box',p('M-80 -22L-120 -53L-42 -62L0 -44L81 -62L119 -29L75 -10L75 60H-80Z','#c97634',4)+r(-80,-20,155,80,'#ffc951',3)+r(-14,-20,26,80,red,2)+p('M-80 -20L-112 13L-35 8L-4 -20L38 17L101 11L75 -20Z','#ffed97',3))
add('suite_sign',r(-126,-26,252,52,'#722336',3,22,gold)+txt(0,9,24,'1  /  ARSENAL',gold))
shot('Special delivery',put('suite'),put('velvet'),put('suite_sign',258,149),put('football_tree',84,394,.73),put('spyglass',333,304,.86,45),put('balcony'),put('box',278,543,.65,13))
add('ladder',p('M-22 -136L-61 0H-48L-8 -136M23 -136L70 0H58L9 -136','#9d6135',3)+many(4,i=>r(-32-i*4,-119+i*31,68+i*8,11,'#ffd572',3,3))+p('M-30 -140L-53 0H-38L-16 -140M29 -140L56 0H42L14 -140','#ee9730',3)+r(-35,-147,70,16,gold,3,4)+e(-24,-139,3,3,ink),false,{hinge:[0,-140],base:[0,0]})
add('ladder_folded',r(-21,-142,39,142,gold,3,3)+many(4,i=>r(-15,-105+28*i,26,6,'#98541b'))+e(0,-130,5,5,ink))
add('fantasy',glow(260,483,440,'#ffce44')+txt(260,424,93,'+3','#fffad6')+many(3,i=>g(161+98*i,510,1,e(0,0,38,38,'#d7760a',3)+e(-3,-3,33,33,gold,3)+star(-3,-3,.9)))+star(169,348,.55)+star(351,387,.5))
shot('Three precious points',...cellar,put('candle',103,747,.97),put('torn_box',166,811,.72),put('ladder',294,814,.85))
const fire=p('M0 0Q-56 -14 -28 -72Q-7 -47 -3 -111Q48 -70 34 -47Q76 -10 0 0','#ff6533',3)+p('M-9 0Q-32 -19 1 -55Q39 -16 -9 0',gold,1)
add('dining',grad('#d1a66f','#fff2ce')+many(12,i=>r(i*53,0,3,655,'#9e532327'))+r(-54,482,648,210,'#356558')+tiles(682,'#a86348','#743e36')+r(217,345,322,329,'#b26a4c',4)+r(248,388,255,274,'#633939',4)+p('M266 656V520Q367 357 484 520V656Z','#351d29',4)+glow(374,594,174,'#ff9a3088')+g(340,648,1.25,fire)+g(408,652,.97,fire)+r(194,323,369,37,'#75503a',4,5)+r(194,317,369,14,'#efc27a',2,4)+g(263,356,.9,holly)+g(451,356,.9,holly),true)
add('team_photo',r(-104,-63,208,126,'#7b402b',4,4)+r(-94,-53,188,106,'#e4d392',3)+r(-85,-45,170,90,'#455367')+many(2,j=>many(7,i=>g(-71+23*i,-14+32*j,1,r(-10,-3,20,23,'#b6323a',1,4)+e(0,-10,8,10,'#d39868',1)))))
add('hairdryer',p('M-19 4L0 72H23L14 3Z','#232139',3)+p('M-62 -22L16 -38Q69 -42 62 6Q57 34 18 29L-62 10Z',red,4)+e(33,-5,25,26,'#7c2236',3)+many(5,i=>r(16+8*i,-20,3,29,ink))+r(-75,-23,25,35,navy,3,4)+r(-37,-15,35,5,'#ff907b'),false,{grip:[4,44]})
add('table',p('M-60 679H602V1090H-60Z','#552e29',3)+p('M-60 654Q236 588 603 658V866Q224 808 -60 878Z','#fff2d6',4)+p('M33 645L233 632L289 875L-18 904Z','#bc2b44',3)+many(5,i=>p('M'+(44+i*43)+' 644l'+(i*21-44)+' 226','none',7,'#134638'))+many(8,i=>p('M28 '+(667+i*27)+'l'+(206+i*6)+' -9','none',3,'#fff099')))
add('cup',shadow(0,8,61)+e(0,0,61,10,cream,3)+e(36,-30,21,18,'none',7,cream)+p('M-40 -48Q-38 1 0 -3Q35 -3 38 -48Z',cream,3)+e(0,-48,39,9,'#713127',3)+p('M-9 -66Q-24 -80 -7 -99M9 -62Q26 -85 17 -94','none',5,'#fffbeaaf'),false,{handle:[52,-29]})
add('shards',many(7,i=>g(i*23-75,i%2*20,1,p('M-12 -15L16 -4L4 8Z',cream,2),i*63)))
add('napkin',p('M-57 -20L50 -33L74 8L-6 29Z','#fffefa',3)+p('M-6 29L13 -17L53 -31'))
shot('One call left',put('dining'),put('team_photo',174,175,.92,-3),put('hairdryer',393,241,1),put('table'),put('cup',147,735),put('napkin',363,732))
const skyline=many(14,i=>{let h=48+(i*73)%152;return g(-60+49*i,528-h,1,r(0,0,52,h,'#1a274d')+many(3,j=>many(3,k=>r(6+j*15,13+k*18,7,10,(i+j+k)%3?'#465675':'#ffcf74'))))})
const night=grad('#16234d','#9087bb')+e(340,193,118,118,'#fff4c9')+skyline+many(65,i=>e((i*167)%618-30,(i*97)%467,1+i%3,1+i%3,'#ffffffcc'))
add('roof',night+r(-54,524,648,556,'#93b6dd')+p('M-60 506Q78 478 233 519T600 501V583H-60Z','#eaf6ff',2),true)
add('sleigh',p('M-135 47L-167 -71Q-95 -94 -78 -31L76 -24Q141 -28 130 -84Q191 -31 116 47Z','#c11639',4)+p('M-127 15Q14 27 137 8M-104 48V71M88 44V71M-143 75H113Q162 73 151 44','none',9,gold)+star(3,0,1.23),false,{anchor:[111,13]})
add('shaft',grad('#262535','#485169')+many(5,i=>g(0,i*283-94,1,p('M-21 14L100 242M562 14L436 242','none',20,'#1b2133')+p('M-21 15L100 243M562 15L436 243','none',10,'#64758e')+rails(0,'#26344c')))+[40,492].map(x=>r(x,-96,24,1152,'#617089',3)+r(x+4,-96,4,1152,'#afbbcb')+many(13,i=>e(x+14,i*87,5,5,navy,1))).join(''),true)
for(let i=17;i<=20;i++)add('floor_'+i,r(-60,-39,660,78,i==17?'#0baa69':'#a72c44',4)+r(-60,-32,660,4,'#ffffff6b')+txt(143,17,45,i+'TH'))
add('rope',p('M0 -616V640','none',18)+p('M0 -616V640','none',12,'#ffc773')+many(82,i=>p('M-6 '+(-612+15*i)+'l12 7','none',2,'#915332')))
add('rescue_line',r(-7,0,14,485,'#ffc773',3)+many(32,i=>p('M-6 '+(i*15+3)+'l12 7','none',2,'#915332')),false,{cleat:[0,0],knot:[0,485]})
add('loop',e(0,0,78,39,'none',17)+e(0,0,78,39,'none',11,'#f9bd67')+r(-13,-53,26,25,'#dead65',3,5))
add('snap',p('M-57 -7l26 5M-35 -32l14 17M22 14l21 23M35 0l29 7M25 -13l18 -10','none',6,gold)+p('M-3 -55L-4 -23L-13 -10M6 -55V-27L13 -19M-3 57V25L-10 14M6 57V27L14 18','none',6,'#efbd68'))
shot('Rooftop rescue',put('roof'),put('sleigh',194,292,.94,-6),put('shaft_mask'),put('snow'),put('floor_17',0,649),put('rescue_line',299,270),put('loop',299,795))
add('shaft_mask',r(-60,552,660,555,'#282d43')+rails(544,'#dae8fa')+[22,490].map(x=>r(x,562,25,537,'#7e8ca3',3)).join(''))
const cup=p('M-17 -22Q-38 -25 -31 -8L-13 2M17 -22Q38 -25 31 -8L13 2','none',5,gold)+p('M-22 -28H22Q19 -1 4 4V16L18 22H-18L-4 16V4Q-20 -1 -22 -28Z',gold,2)+p('M-13 -21L-10 -9','none',5,cream)+r(-19,22,38,8,'#af5831',2)
add('cabinet',r(-207,-181,414,368,'#96502c',5,11)+r(-189,-156,378,256,'#382133',4)+many(4,i=>g(0,-125+i*63,1,many(5,j=>g(-145+72*j,0,.89,cup))+r(-197,27,394,9,'#dfa444',2)))+r(-215,-199,430,34,'#e0a457',4,7)+r(-216,174,432,24,'#cc8535',4,4)+r(-185,102,370,65,gold,3,6)+txt(-133,153,51,'20',ink)+txt(43,132,24,'ENGLISH LEAGUE',ink)+txt(43,158,26,'TITLES',ink)+p('M-77 -199V-225H77V-199','none',12,gold),false,{handle:[0,-225],hug:[-168,0]})
shot('The weight of history',put('shaft'),put('floor_17',0,124),put('rope',257,-75),put('cabinet',254,608,.98))
add('lounge',night+r(-55,0,160,600,'#e3c1a4')+r(405,-96,210,700,'#efdabc')+[99,392].map(x=>r(x,-96,17,676,'#563953',3)).join('')+rails(519,'#efd6a5')+tiles(730,'#ca9d83','#986969'),true)
add('sofa',shadow(271,791,226)+r(46,501,452,258,'#e4bf9d',4,64)+r(69,516,191,161,cream,3,36)+r(268,516,197,161,cream,3,36)+r(52,649,430,111,'#f4d9bc',4,25)+r(24,596,66,173,'#ffefd9',4,34)+r(445,596,66,173,'#ffefd9',4,34))
add('table_screen',r(-119,-75,238,150,ink,4,9)+r(-109,-64,218,127,navy)+txt(0,-34,20,'PREMIER LEAGUE')+r(-103,-15,206,62,'#c8213e')+txt(-62,25,27,'20')+txt(30,24,20,'MAN UTD'))
function phone(words,mode){return r(-114,-208,228,416,'#413d53',6,35)+r(-102,-196,204,392,mode==2?'#282948':'#113556',2,29)+r(-32,-184,64,10,ink,0,5)+(mode==1?txt(0,-138,21,'MANCHESTER')+txt(0,-109,21,'UNITED'):txt(0,-115,18,words[0]))+(mode==2?e(0,0,77,77,gold,3)+p('M-8 -22V-54Q0 -72 8 -54V-22L57 11V23L8 7V43L23 56V63L0 57L-23 63V56L-8 43V7L-57 23V11Z',cream,2):txt(0,-64,26,words[1])+e(0,18,46,46,'#cd223d',3)+g(0,18,1.95,ball)+[-52,52].map(x=>g(x,129,1,e(0,0,27,27,x>0?'#32b56f':red)+g(0,0,.65,p('M-25 -5Q0 -24 25 -5V7H13L10 0H-10L-13 7H-25Z',cream,0),x>0?133:0))).join(''))+r(-36,174,72,5,cream,0,3)}
for(let [k,v,i] of [['sos',['EMERGENCY','SIR ALEX'],0],['calling',['MANCHESTER UNITED','CALLING'],1],['plane',['',''],2]])add('phone_'+k,phone(v,i),false,{hand:[-99,87],tap:i==2?[0,0]:[52,129]})
shot('Airplane mode',put('lounge'),put('sofa'),put('table_screen',336,224,.88),put('phone_plane',244,525,.98,-7))
add('phone_table',r(-115,-206,230,412,ink,4,32)+r(-103,-193,206,386,navy,2,28)+txt(0,-115,22,'LEAGUE TABLE')+many(4,i=>r(-94,-80+i*55,188,47,i===0?'#1fa464':'#b02b43',2,5)+txt(-63,-47+i*55,25,17+i)+txt(23,-47+i*55,19,i===3?'MAN UTD':['SAFE','DROP','DROP'][i]))+r(-40,168,80,6,cream,0,4))
add('call_tile',r(-106,-39,212,78,navy,4,19)+txt(0,10,28,'RONALDO'))
add('point',e(0,0,39,39,'#d7760a',3)+e(-3,-3,33,33,gold,3)+star(-3,-3,.9))
add('floor_shadow',shadow(0,0,108))
add('sleigh_lip',p('M-118 4Q30 16 138 -5L116 47H-135Z','#c11639',3)+p('M-127 15Q14 27 137 8','none',8,gold)+star(3,0,1.23))
add('snow',many(140,i=>e((i*193)%640-50,(i*83)%1100-80,1+(i*17)%4,1+(i*17)%4,'#fffef9c9')))
add('beams',many(5,i=>g(0,i*283-94,1,rails(0,'#26344c'))))
add('upper_cable',g(0,0,1,r(-8,-390,16,390,'#755537',3)+many(25,i=>p('M-7 '+(-387+i*15)+'l14 8','none',4,gold))+p('M-5 0L-12 15M2 0L7 19M8 0L18 7','none',4,gold)))
add('canopy',p('M-60 -98H600V44Q555 33 516 83L483 184L452 156Q424 74 352 78H174Q101 67 78 171L42 149Q29 70 -60 63Z','#76233a',4))
add('party_lights',lights(12))
add('letter_strip',r(-141,-25,282,50,'#301e34',3,12,gold)+txt(0,9,25,'PREMIER LEAGUE',gold))
function svg(v,box,w,h){return Buffer.from('<svg xmlns="http://www.w3.org/2000/svg" width="'+w+'" height="'+h+'" viewBox="'+box+'" stroke-linejoin="round" stroke-linecap="round">'+v+'</svg>')}
async function build(){
fs.mkdirSync(D,{recursive:true})
let html='<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>League Hotel | Visual review</title><style>body{background:#161522;color:#fff4e0;font:16px system-ui;margin:4%}h1{font: bold 42px Georgia;margin:10px 0}main{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(245px,100%),1fr));gap:22px}img{width:100%;border-radius:8px}p{color:#d5cedb}small{color:#ffca64}a{color:inherit}section{display:flex;flex-wrap:wrap;gap:14px}figure{margin:0;width:172px;font-size:14px}figure img{object-fit:contain;background:#46455b;height:155px}</style><small>02 &nbsp; / &nbsp; SETS &amp; PROPS</small><h1>Manchester United’s Christmas Disaster</h1><p>Vertical staging studies. Open any frame for detail. The actors and their gestures come in Step 4.</p><main>'
for(let [k,a] of Object.entries(A)){
 const bg=a.type=='background',box=bg?[-54,-96,648,1152]:[-660,-740,1320,1850]
 fs.mkdirSync(require('path').dirname(a.path),{recursive:true})
 let pic=sharp(svg(a.v,box.join(' '),box[2]*2,box[3]*2))
 if(!bg)pic=pic.trim({threshold:1})
 const meta=await pic.png().toFile(a.path)
 if(!bg){
 const border=await sharp(a.path).extend({top:2,left:2,right:2,bottom:2,background:'#00000000'}).png().toBuffer()
 fs.writeFileSync(a.path,border);meta.width+=4;meta.height+=4;meta.trimOffsetLeft+=2;meta.trimOffsetTop+=2
 }
 a.w=meta.width;a.h=meta.height;a.origin=[-box[0]*2+(meta.trimOffsetLeft||0),-box[1]*2+(meta.trimOffsetTop||0)]
 a.sha256=require('crypto').createHash('sha256').update(fs.readFileSync(a.path)).digest('hex')
 delete a.v
}
let strip=[]
for(let [i,sc] of scenes.entries()){
 let layers=[]
 for(let [k,x,y,s,t] of sc.layers){
 const a=A[k],w=Math.round(a.w*s),h=Math.round(a.h*s)
 let {data,info}=await sharp(a.path).resize(w,h).rotate(t,{background:'#00000000'}).png().toBuffer({resolveWithObject:true})
 let vx=w/2-a.origin[0]*s,vy=h/2-a.origin[1]*s,c=Math.cos(t*Math.PI/180),d=Math.sin(t*Math.PI/180)
 let left=Math.round(2*x+vx*c-vy*d-info.width/2),top=Math.round(2*y+vx*d+vy*c-info.height/2)
 let X=Math.max(0,-left),Y=Math.max(0,-top)
 layers.push({input:await sharp(data).extract({left:X,top:Y,width:Math.min(info.width-X,1080-left-X),height:Math.min(info.height-Y,1920-top-Y)}).png().toBuffer(),left:left+X,top:top+Y})
 }
 let file='S0'+(i+1)+'.jpg'
 await sharp({create:{width:1080,height:1920,channels:3,background:ink}}).composite(layers).jpeg({quality:95}).toFile(D+file)
 html+='<article><a href="'+file+'"><img src="'+file+'"></a><p><small>0'+(i+1)+'</small> &nbsp;'+sc.title+'</p></article>'
 strip.push({input:await sharp(D+file).resize(243,432).png().toBuffer(),left:i%4*249,top:Math.floor(i/4)*438})
}
await sharp({create:{width:990,height:870,channels:3,background:ink}}).composite(strip).jpeg({quality:95}).toFile(D+'sets.jpg')
html+='</main><h2>Individual layers and alternate states</h2><section>'
for(let [name,a] of Object.entries(A))html+='<figure><a href="../../../'+a.path+'"><img src="../../../'+a.path+'"></a>'+name.replaceAll('_',' ')+'</figure>'
fs.writeFileSync(D+'index.html',html+'</section>')
fs.writeFileSync(D+'layout.json',JSON.stringify({units:'540x960 authoring units. PNGs 2x. Centre local origin in pixels at scene position x,y before scale and clockwise rotation.',assets:A,scenes},null,2))
console.log(Object.keys(A).length)
}
build().catch(e=>{console.error(e);process.exitCode=1})
