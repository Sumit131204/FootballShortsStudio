const sharp=require('../../../tools/hyperframes/node_modules/sharp');process.chdir(__dirname);
(async()=>{
let {width:w,height:h}=await sharp('finale.png').metadata();console.log(w,h);
for(let [i,n] of ['7chuckle','7siu','nassr'].entries())await sharp('finale.png').extract({left:Math.floor(w*i/3),top:0,width:Math.floor(w/3),height:h}).png().toFile(n+'.png')
let keys='0alarm 0disbelief 0dread 0hope 0deflation 0resolve 0relief 0desperation 0pull 0crash 3mischief 3snicker 5anticipation 5laughter 7pleasure 7realization 7deadpan 2sly-focus 2curiosity 4amusement'.split(' ')
let parts=[]
for(let [i,k] of keys.entries()){
let f='../reframe/'+k+'.png';let {width,height}=await sharp(f).metadata();let y=height-270;
parts.push({left:i%5*180,top:Math.floor(i/5)*111,input:await sharp(f).extract({top:y,left:0,width,height:220}).resize(180,110,{fit:'fill'}).png().toBuffer()});console.log(k,width,y)
}
await sharp({create:{width:900,height:444,channels:3,background:'#a4b6ca'}}).composite(parts).png().toFile('cloth.png')
})()
