async function build(){

const fs=require('fs'),sharp=require('../../tools/hyperframes/node_modules/sharp')
process.chdir(__dirname+'/../..')
const dir='episodes/both-feet-on-the-floor/',ink='#100e1a'
let seed=1225;const rand=()=>((seed=seed*16807%2147483647)/2147483647)
const rep=(n,f)=>Array.from({length:n},(_,i)=>f(i)).join('')
const p=(d,c='none',w=0,line=ink)=>`<path d="${d}" fill="${c}" stroke="${line}" stroke-width="${w}"/>`
const r=(x,y,w,h,c,b=0,t=0)=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${t}" fill="${c}" stroke="${ink}" stroke-width="${b}"/>`
const e=(x,y,a,b,c,w=0)=>`<ellipse cx="${x}" cy="${y}" rx="${a}" ry="${b}" fill="${c}" stroke="${ink}" stroke-width="${w}"/>`
const g=(t,s)=>`<g transform="${t}">${s}</g>`
const svg=(w,h,s,box=`0 0 ${w} ${h}`)=>`<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="${box}" stroke-linejoin="round" stroke-linecap="round">${s}</svg>`
const A={}
async function art(k,w,h,data,anchors,bg=false,plane=false){
 const base=`assets/${bg?'backgrounds':'props'}/dugout_team_v3/`,file=base+k
 fs.mkdirSync(base,{recursive:true})
 const src=svg(w,h,data,plane?'-108 -192 1296 2304':undefined)
 fs.writeFileSync(file+'.svg',src)
 await sharp(Buffer.from(src)).png().toFile(file+'.png')
 A[k]={id:k,category:bg?'background':'prop',path:file+'.png',anchors,method:'local',w,h}
}

const grad=(id,a,b)=>`<defs><linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1"><stop stop-color="${a}"/><stop offset="1" stop-color="${b}"/></linearGradient></defs>`
const stage=(k,s,bg=true)=>art(k,1296,2304,s,{frame_origin:[108,192]},bg,true)
let bowl=grad('sky','#3885ca','#b1e4fa')+r(-111,-195,1302,2308,'url(#sky)')
const band=(y,depth,arc,fill)=>p(`M-240 ${y}Q540 ${y+arc} 1320 ${y-68}v${depth}Q540 ${y+arc+depth} -240 ${y+depth}Z`,fill)
bowl+=band(110,1000,170,'#507cbc')
for(const [y,depth,arc] of [[110,236,210],[421,250,154],[753,347,97]]){
 bowl+=band(y,depth,arc,'#4587c7')
 for(let i=0;i<2600;i++){
 const x=rand()*1480-200,t=(x+240)/1560,base=y+2*t*(1-t)*arc-68*t*t
 const col=['#234c9a','#7fa6cc','#528ac8','#a2c4e5','#3666a9','#6f90ba','#d3c4ae','#5b97d7'][i%8]
 bowl+=e(Math.round(x),Math.round(base+rand()*depth),5+rand()*9,8+rand()*12,col)
 }
 bowl+=band(y+depth,80,arc,'#3a6096')+band(y+depth+9,10,arc,'#86b1d6')+band(y+depth+66,14,arc,'#2a5586')
}
bowl+=band(-243,304,266,'#244d83')+band(-49,81,266,'#336597')+band(42,16,266,'#9ccde2')
for(let x=-200;x<1240;x+=68){
 let t=(x+240)/1560,y=2*t*(1-t)*266-68*t*t
 bowl+=p(`M${x} ${y+32}l${(x-540)*.27} -197`,'none',11,'#5984ab')
 for(let i=0;i<2;i++) bowl+=r(x,y+58+i*28,52,21,'#f1ffff')
}
bowl+=band(1009,120,99,'#6298c1')+band(1040,17,99,'#afcfea')
bowl+=r(-110,240,1300,1000,'url(#mist)').replace('fill="url(#mist)"','fill="url(#mist)"')
bowl=grad('mist','#5286c400','#8ec5ee')+bowl
await stage('stadium',`<defs><filter id="distance" x="-10%" width="120%" y="-10%" height="120%"><feGaussianBlur stdDeviation="12"/></filter></defs><rect x="-110" y="-194" width="1300" height="2310" fill="#698ccd"/><g filter="url(#distance)">${bowl}</g>`)
let grass=grad('pitch','#246425','#28a536')+p('M-110 1103Q560 1090 1190 1082V2114H-110Z','url(#pitch)')
for(let i=0;i<1370;i++){
 let y=1105+rand()*1000,x=rand()*1300-110,z=(y-760)/1520
 grass+=g(`translate(${Math.round(x)} ${Math.round(y)}) scale(${z.toFixed(2)})`,p('M-15 1l-5 -5 9 3 -1 -7 6 7 7 -4 -3 5 M6 -1l7 -5 -4 5',i%5?'#125426':'#75b735'))
}
grass+=p('M-110 1598Q640 1701 1190 1789L1190 1824Q311 1687 -110 1629Z','#fffef6')
await stage('match_grass',grass)
let shell=p('M-110 606L288 577Q428 565 446 700L492 1318L-110 1318Z','#335885',6)+p('M-110 645L299 616Q389 606 407 690L450 1250H-110Z','#7099bd')+p('M-110 615L293 586Q417 577 437 698L482 1298L460 1300L415 700Q397 603 295 612L-110 641Z','#c1def3',4)
shell+=p('M-110 665L301 633L-110 966ZM-110 1027L335 651L-110 1106Z','#99bddd')+p('M-110 1302L483 1285L481 1384L-110 1404Z','#213653',6)
await stage('dugout_shell',g('translate(0 -574) scale(1 1.41)',shell),false)
const seat=(body,hot,side)=>p('M36 464L27 337Q-1 188 42 150L76 124L71 48Q70 21 97 19L198 17Q228 17 229 49L226 124L268 152Q299 177 275 301L287 451L247 498H61Z',side,8)+
p('M53 432Q43 336 42 234Q43 176 88 153L102 125L101 38Q151 28 204 37L209 127L248 170Q275 197 251 332L264 439Z',body,5)+
p('M80 102L78 47Q78 25 102 25L196 24Q213 25 218 46L217 82Q151 64 80 102',hot)+
p('M83 120Q152 108 218 120L227 138L76 142Z',side,4)+
p('M89 165L133 168L129 205Q79 203 75 187Z M173 168L218 164L231 187Q220 202 176 205Z',ink,4)+
p('M88 180L124 183L122 195L85 190ZM182 181L218 176L221 187L183 194Z','#799abd')+
p('M85 213Q113 262 94 385M218 215Q194 289 214 383M100 305Q155 315 204 303M101 355Q158 365 206 353','none',3,side)+
p('M35 208Q4 237 22 333L10 454L73 451L84 326Q62 246 35 208ZM259 216Q291 218 281 307L294 442L228 430L228 313Z',side,6)+
p('M30 248L45 289L38 402L20 414ZM264 245L264 351L248 382L244 324Z',body)+
p('M26 425Q118 389 245 411L291 464Q164 502 10 475Z',body,7)+p('M33 427Q100 402 215 414L120 425L42 455Z',hot)+
p('M60 499L65 641L228 640L234 498Z','#202431',7)+p('M85 515V616H210V517Z','#3a4351')+p('M35 624H248L258 658H25Z','#171d2a',6)+r(17,491,268,32,'#20212b',6,9)+e(238,508,8,8,'#919bb1',3)
const pair=(x,y)=>g('translate(3 11) scale(.94 .976)',x)+g('translate(281 0)',y)
await art('bucket_pair',590,674,pair(seat('#c02136','#ee3545','#711128'),seat('#df2035','#ff4952','#84102b')),{seat:[423,439],neighbor:[135,439],base:[401,661]})
let rim=p('M9 458Q115 472 285 453Q300 488 276 499Q149 512 19 503Q5 494 9 458Z','#a90f2b',7)+p('M14 462Q182 471 285 457L281 474Q153 488 15 477Z','#f73743')+p('M28 492Q149 502 269 487','none',3,'#700f24')
await art('cushion_edge',590,674,pair(rim,rim),{tap:[239,463]})
//
let orb=e(200,200,192,192,'#fff02a',8,'#100d18')+p('M34 278Q210 439 385 175Q394 330 239 384Q96 408 34 278','#f4ca23')
let blue='#4240b5'
for(let i=0;i<5;i++)orb+=g(`rotate(${i*72+19} 200 200)`,p('M115 39Q155 10 208 17L268 29L223 53Q182 40 115 39M129 65L211 73L175 87L120 79ZM253 63Q289 99 272 161L259 125Q270 100 253 63Z',blue)+p('M187 111L216 89L249 128L218 112L174 137Z','#6b65cc')+p('M149 52L196 56M230 74L239 87M246 127L259 157','none',3,ink))
orb+=p('M141 184L207 146L262 197L202 170ZM150 196L179 233L240 240L199 256L159 237ZM233 225L250 198L253 228Z',blue)+p('M49 123Q68 71 109 60L98 83Z','#fff7a1')
await art('winter_matchball',400,400,orb,{pivot:[200,200],crown:[200,4],ground:[200,396]})
let shoe=(base,sole,trim)=>p('M51 92C12 -1 107 -2 80 92','none',21,'#110f16')+p('M51 92C12 -1 107 -2 80 92','none',8,trim)+
p('M26 89Q28 64 56 72Q92 107 130 69L144 52Q154 45 168 63C233 134 319 102 325 161Q331 212 203 197L126 185Q40 200 20 175Z',base,9,'#120e18')+
p('M41 79Q91 120 137 64L154 86Q100 134 46 99Z','#131125')+
p('M34 131Q53 161 106 154L218 120Q183 160 117 172L36 166Z',trim)+
p('M161 77Q202 124 274 123L230 133L190 117Z',sole)+
rep(4,i=>p(`M${136+i*15} ${102+i*8}l22 -21`,'none',11,'#121429')+p(`M${136+i*15} ${102+i*8}l22 -21`,'none',6,'#fffefa'))+
rep(5,i=>g(`translate(${39+i*57} ${179+(i>1?9:0)})`,p('M0 0L7 30L27 27L31 0Z',sole,6)))+
p('M22 163Q51 180 133 166L224 179Q307 185 324 151L320 181Q292 209 202 197L121 184Q62 195 23 181Z',sole,7)+
p('M237 138Q281 129 306 153L274 142Z','#fff')
await art('match_boots',436,296,g('translate(101 25)',shoe('#2850ae','#171b3a','#6ec7fa'))+g('translate(0 69)',shoe('#386adf','#182647','#88d9ff')),{loop:[60,108],far_loop:[161,63],studs:[202,286]})
await art('pitch_contact',620,120,`<g opacity=".46">${p('M7 69Q17 12 313 14Q612 14 614 62Q606 106 305 106Q52 111 7 69Z','#102b25')}</g>`,{center:[310,60]})
await art('stud_contact',436,296,`<g opacity=".65">${e(255,228,168,20,'#480e28')+e(173,278,162,14,'#480e28')}</g>`,{base:[177,278]})
const backSeat=seat('#ae2039','#df4458','#65132a')+rim
await art('rear_row',590,674,pair(backSeat,backSeat),{left:[138,438],right:[423,438]})
const layout={stadium:[-108,-192,1296,2304],match_grass:[-108,-192,1296,2304],pitch_contact:[-91,1349,627,110],dugout_shell:[-108,-192,1296,2304],rear_row:[-2,434,466,532],bucket_pair:[-65,755,590,674],cushion_edge:[-65,755,590,674],stud_contact:[53,1099,157,107],match_boots:[53,1099,157,107],winter_matchball:[450,1430,136,136]}
async function compose(post){
 let pieces=[]
 for(const [k,[x,y,w,h]] of Object.entries(layout)){
 if(k==='winter_matchball'&&post)continue
 if(k==='winter_matchball')pieces.push({input:await sharp(A.pitch_contact.path).resize(156,27,{fit:'fill'}).png().toBuffer(),left:548,top:1741})
 pieces.push({input:await sharp(A[k].path).resize(w,h,{fit:'fill'}).png().toBuffer(),left:(post&&['match_boots','stud_contact'].includes(k)?-4:x)+108,top:y+192})
 }
 return sharp({create:{width:1296,height:2304,channels:4,background:'#ffffff'}}).composite(pieces).png().toBuffer()
}
let raw=await compose(false)
await sharp(raw).extract({left:108,top:192,width:1080,height:1920}).toFile(dir+'stadium-set.png')
await sharp(dir+'stadium-set.png').resize(540).toFile(dir+'set-preview.png')
await sharp(await compose(true)).extract({left:108,top:192,width:1080,height:1920}).resize(320).toFile(dir+'exit-preview.png')
fs.writeFileSync(dir+'visual-layout.json',JSON.stringify({assets:A,layout,units:'x y width height in 1080 x 1920. Outer layers include 108 horizontal and 192 vertical handles on each edge.',boot_end_x:-4,ball_shadow:[440,1549,156,27]},null,2))
//
}
build().catch(e=>{console.error(e);process.exitCode=1})
