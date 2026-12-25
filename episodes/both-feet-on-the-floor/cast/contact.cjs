const sharp=require('../../../tools/hyperframes/node_modules/sharp'),fs=require('fs')
process.chdir(__dirname)
const buf=async (k,h)=>sharp('keys/'+k+'.png').resize({height:h}).png().toBuffer()
const place=(input,left,top)=>({input,left:Math.round(left),top:Math.round(top)})
async function run(){
fs.mkdirSync('test',{recursive:true})
let coach=await buf('mikel_arteta_actions_4',720), near=await sharp(coach).extract({left:0,top:432,width:236,height:288}).png().toBuffer()
let back=await sharp({create:{width:1080,height:1152,channels:3,background:'#c0d6e4'}}).composite([{input:Buffer.from('<svg width="1080" height="1152"><rect y="690" width="1080" height="500" fill="#68a379"/><path d="M0 950L1080 970" stroke="#fffcda" stroke-width="14"/><rect x="-10" y="729" width="259" height="55" rx="18" fill="#ae2440"/></svg>')}]).png().toBuffer()
let wait=await buf("bukayo_saka_3",515),pose=await buf('bukayo_saka_5',505),rest=await buf('bukayo_saka_6',515),a=await buf('mikel_arteta_7',704),b=await buf('mikel_arteta_8',720)
let orb=await sharp('../../../assets/props/dugout_team_v3/winter_matchball.png').resize(136).png().toBuffer()
const shadow=Buffer.from('<svg width="150" height="32"><ellipse cx="75" cy="16" rx="72" ry="12" fill="#224938" opacity=".65"/></svg>')
let path=[]
for(let f=449;f<600;f++){
let d=Math.max(0,f-462),x=518+29*d-.11*d*d
let layers=[],k=f<545?coach:f<571?a:b
let kw=(await sharp(k).metadata()).width
layers.push(place(k,733-kw/2,f<545?206:f<571?222:206))
if(x<1151){
 let rot=await sharp(orb).rotate((x-518)*180/(Math.PI*67),{background:'#00000000'}).png().toBuffer({resolveWithObject:true})
 layers.push(place(shadow,x-75,884),place(rot.data,x-rot.info.width/2,838-rot.info.height/2),place(near,733-kw/2,638))
}
if(f<462||f>=515)layers.push(place(f<462?wait:rest,35,405))
else layers.push(place(pose,-12,415))
let frame=await sharp(back).composite(layers).png().toBuffer()
await sharp(frame).resize(540,576).toFile('test/'+f+'.png')
path.push([f,Math.round(x)])
}
fs.writeFileSync('test/path.json',JSON.stringify(path.slice(0,55)))
}
run().catch(e=>{console.error(e);process.exitCode=1})
