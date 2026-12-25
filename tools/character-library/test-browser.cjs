// Offline rendering logic only. Does not launch a browser or evaluate HTML.
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const html=fs.readFileSync(path.join(__dirname,'index.html'),'utf8');
const fields={};
for(const [,id] of html.matchAll(/id="(\w+)"/g)) fields[id]={value:'',replaceChildren(x){this.values=[x];this.value=''},add(x){this.values.push(x)}};
global.window={scrollTo(){}};
global.document={getElementById:id=>fields[id]};
global.Option=class{constructor(label,value){this.value=value}};
require('./registry.js');require('./browser.js');
const db=window.LIBRARY;
assert.match(fields.cards.innerHTML,/Cristiano Ronaldo/);
fields.search.value='cr7';fields.search.oninput();
assert.match(fields.count.textContent,/^1 of/);
const r=db.people.find(p=>p.full_name==='Cristiano Ronaldo');
fields.cards.onclick({target:{closest:()=>({dataset:{id:r.id}})}});
fields.compare.onclick();assert.equal((fields.results.innerHTML.match(/<article/g)||[]).length,r.assets.filter(a=>a.kind==='master').length);
fields.all.onclick();assert.match(fields.results.innerHTML,/Open file/);
fields.back.onclick();fields.reset.onclick();assert.equal(fields.home.hidden,false);
for(const key of ['club','nation','version','expression','status']){
  fields[key].value=key==='status'?'LEGACY':fields[key].values[1].value;fields[key].oninput();
  assert.ok(fields.cards.innerHTML.includes('data-id='));fields.reset.onclick();
}
fields.status.value='V3_APPROVED';fields.status.oninput();assert.equal(fields.cards.innerHTML.includes('data-id='),db.people.some(p=>p.assets.some(a=>a.status==='V3_APPROVED')));fields.reset.onclick();
for(const p of db.people){
  fields.cards.onclick({target:{closest:()=>({dataset:{id:p.id}})}});
  assert.ok(fields.bio.innerHTML.includes(p.id));
  for(const a of p.assets.concat(p.sources))assert.ok(fs.existsSync(path.resolve(__dirname,'../..',a.path)));
}
console.log('PASS · alias, five filters, version comparison, metadata, links and all '+db.people.length+' dossiers');

