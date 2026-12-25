const sharp=require('../../../tools/hyperframes/node_modules/sharp'),fs=require('fs')
process.chdir(__dirname)
async function split(){
fs.mkdirSync('keys',{recursive:true})
for (let [slug,ys] of Object.entries({bukayo_saka:[410,831],declan_rice:[412,827],mikel_arteta:[418,836],william_saliba:[418,834],bukayo_saka_actions:[627],mikel_arteta_actions:[611]})){
let n=ys.length+1,src=slug+(n==3?'_v2':'')+'.png'
ys=[0,...ys,1254]
for(let i=0;i<n*n;i++){
let y=Math.floor(i/n),x=i%n
let {data,info}=await sharp(src).extract({left:x*1254/n,top:ys[y],width:1254/n,height:ys[y+1]-ys[y]}).raw().toBuffer({resolveWithObject:true})
let l=info.width,t=info.height,r=0,b=0
for(let j=3;j<data.length;j+=4){
let X=((j-3)/4)%info.width,Y=Math.floor((j-3)/4/info.width)
if(data[j]<24)data[j]=0
if(data[j]>248)data[j]=255
if(data[j]>128){l=Math.min(l,X);r=Math.max(r,X);b=Math.max(b,Y);t=Math.min(t,Y)}
}
let dest='keys/'+slug+'_'+(i+1)+'.png'
await sharp(data,{raw:info}).extract({left:Math.max(l-2,0),top:Math.max(t-2,0),width:Math.min(info.width,r+3)-Math.max(l-2,0),height:Math.min(info.height,b+3)-Math.max(t-2,0)}).png().toFile(dest)
}
}
}
split().catch(err=>{console.error(err);process.exitCode=1})
