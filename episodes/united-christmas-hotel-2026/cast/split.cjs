const sharp=require('../../../tools/hyperframes/node_modules/sharp'),fs=require('fs');
process.chdir(__dirname);
const names=["0alarm","0disbelief","0dread","0hope","0deflation","0resolve","0relief","0defiance","0desperation","1unease","1delight","1effort","6shock","6resolve","6urgency","1worry","6alarm","8focus","2sly-focus","2curiosity","2laughter","3mischief","3snicker","3laughter","4amusement","5anticipation","5laughter","7pleasure","7realization","7deadpan"];
(async()=>{let tiles=[],i=0;
fs.mkdirSync('poses',{recursive:true});
for(const [file,ys,xs] of [['br',[0,421,834,1254],[0,425,850,1254]],['support',[0,419,837,1254],[0,410,827,1254]],['balcony',[0,363,716,1079,1448],[0,371,704,1086]]]){
for(let y=0;y<ys.length-1;y++)for(let x=0;x<3;x++){
let path='poses/'+names[i]+'.png';
await sharp(file+'.png').extract({left:xs[x],top:ys[y],width:xs[x+1]-xs[x],height:ys[y+1]-ys[y]}).png().toFile(path);
tiles.push({left:i%6*135,top:Math.floor(i/6)*135,input:await sharp(path).resize(133,133,{fit:'contain',background:'#00000000'}).png().toBuffer()});i++
}}
await sharp({create:{width:810,height:675,channels:3,background:'#d6e1e2'}}).composite(tiles).png().toFile('check.png')
})()
