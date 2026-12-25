const sharp=require('../../../tools/hyperframes/node_modules/sharp');
process.chdir(__dirname);
(async()=>{let {width,height}=await sharp('hug.png').metadata();console.log(width,height);for(let [i,name] of ['look-up','look-down','hug'].entries()) await sharp('hug.png').extract({left:Math.floor(width*i/3),top:0,width:Math.floor(width/3),height}).png().toFile('poses/0'+name+'.png')})()
