const sharp=require('../../../tools/hyperframes/node_modules/sharp'),fs=require('fs');process.chdir(__dirname);
const list=[["0alarm","0disbelief","0dread","0hope","0deflation","0resolve","0relief","0defiance","0desperation"],["2sly-focus","2curiosity","2laugh","3mischief","3snicker","4amusement","7pleasure","7realization","7deadpan"],["0look-up","0look-down","0hug","5anticipation","5laughter","1cold","1worry","0pull","0crash"],["united","arsenal","city","lion","plblue","fa","euro","plred"]];
(async()=>{let tiles=[],i=0;
for(let [j,n] of ['br','cast','third','icons'].entries()){
 let p=n+'.png',{width:w,height:h}=await sharp(p).metadata(); console.log(p,w,h);
 const xs=j==3?[0,463,865,1320,w]:[0,Math.floor(w/3),Math.floor(w*2/3),w],ys=j==3?[0,435,h]:j===1?[0,455,921,h]:[0,507,1010,h];
 for(let [u,k] of list[j].entries()){
 let x=u%(xs.length-1),y=Math.floor(u/(xs.length-1)),a=k+'.png'
 await sharp(p).extract({left:xs[x],top:ys[y],width:xs[x+1]-xs[x],height:ys[y+1]-ys[y]}).linear([1,1,1,1.04],[0,0,0,-3]).png().toFile(a)
 tiles.push({left:i%7*110,top:Math.floor(i/7)*152,input:await sharp(a).resize(110,152,{fit:'contain',background:'#00000000'}).png().toBuffer()});i++
 }}
 await sharp({create:{width:770,height:760,channels:3,background:'#c5d7ec'}}).composite(tiles).png().toFile('grid.png')
})()
