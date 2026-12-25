'use strict';
const $=id=>document.getElementById(id), db=window.LIBRARY, people=db.people.slice().sort((a,b)=>a.full_name.localeCompare(b.full_name));
const clean=x=>String(x).toLowerCase().normalize('NFD').replace(/[^a-z0-9]/g,'');
const esc=x=>String(x??'').replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
const file=p=>'../../'+p.split('/').map(encodeURIComponent).join('/');
const tag=a=>'<span class="tag '+(a==='V3_APPROVED'?'approved':'')+'">'+esc(a.replaceAll('_',' '))+'</span>';
const local=(p,t)=>'<a target="_blank" rel="noopener" href="'+file(p)+'">'+esc(t)+'</a>';
const assets=people.flatMap(p=>p.assets);
function fill(id,label,values){
  $(id).replaceChildren(new Option(label,''));
  for(const v of [...new Set(values.filter(Boolean))].sort())$(id).add(new Option(v.replaceAll('_',' '),v));
}
function pic(a){
  if(!a)return '<div class="pic"><b>Research only</b></div>';
  if(db.health.errors.includes(a.path))return '<div class="pic"><b class="warn">Check file</b></div>';
  return '<div class="pic">'+(/\.(png|jpe?g|webp)$/i.test(a.path)?'<img loading="lazy" alt="'+esc(a.label)+'" src="'+file(a.path)+'">':'<b>'+esc(a.kind.toUpperCase())+' · '+esc(a.path.split('.').pop())+'</b>')+'</div>';
}
function cover(p){
  return p.assets.find(a=>a.id===p.active_master)||p.assets.find(a=>a.kind==='master'&&a.status==='V3_CANDIDATE')||p.assets.find(a=>a.kind==='master'&&a.version.includes('race'))||p.assets.find(a=>a.kind==='master')||p.assets.find(a=>a.kind==='pose')||p.assets.find(a=>a.kind==='contact_sheet');
}
function matches(p){
  const v=id=>$(id).value;
  return [p.full_name,p.id,...p.aliases].some(n=>clean(n).includes(clean(v('search'))))&&(!v('club')||p.clubs.includes(v('club')))&&(!v('nation')||p.nationality===v('nation'))&&
    ((!v('status')&&!v('version')&&!v('expression'))||(!p.assets.length&&v('status')==='Research only'&&!v('version')&&!v('expression'))||
    p.assets.some(a=>(!v('status')||v('status')===a.status)&&(!v('version')||v('version')===a.version)&&(!v('expression')||(a.kind==='expression'&&a.label===v('expression')))));
}
function render(){
  const list=people.filter(matches);
  $('count').textContent=list.length+' of '+people.length+' identities';
  $('cards').innerHTML=list.map(p=>'<button class="card" data-id="'+p.id+'">'+pic(cover(p))+'<div class="info"><h3>'+esc(p.full_name)+'</h3><p>'+esc(p.clubs.join(' · ')||p.nationality||(p.fictional?'Fictional role':'Club unverified'))+'</p><footer>'+tag(p.active_master?'V3_APPROVED':p.assets.find(a=>a.status!=='LEGACY')?.status||p.assets[0]?.status||'Research only')+'<small>'+p.assets.length+' files ↗</small></footer></div></button>').join('')||'<p class="empty">No matches. Try another alias or reset the filters.</p>';
}
let current;
function files(){
  const rows=current.assets.filter(a=>(!$('type').value||a.kind===$('type').value)&&(!$('edition').value||a.version===$('edition').value)).sort((a,b)=>Number(a.status==='LEGACY')-Number(b.status==='LEGACY'));
  $('results').innerHTML=rows.map(a=>'<article class="card">'+pic(a)+'<div class="info">'+tag(a.status)+'<h3>'+esc(a.label)+'</h3><small>'+esc(a.kind+' · '+a.version)+'</small><footer>'+local(a.path,'Open file ↗')+(a.study_dir?local(a.study_dir+'/full.png','Full comparison')+local(a.study_dir+'/face.png','Face study'):'')+'</footer><details><summary>Metadata</summary><pre>'+esc(JSON.stringify(a,null,2))+'</pre></details></div></article>').join('')||'<p class="empty">No registered files for this view.</p>';
}
function openPerson(p){
  current=p;$('home').hidden=true;$('detail').hidden=false;
  const research=Object.entries(p.research).map(([k,rows])=>'<h3>'+esc(k)+'</h3>'+rows.map(r=>'<p>'+esc(r.checked+' · '+r.confidence+' · '+(r.period||''))+'</p><p>'+esc(typeof r.finding==='string'?r.finding:JSON.stringify(r.finding))+'</p>'+r.sources.filter(s=>/^https:\/\//.test(s.url)).map(s=>'<a target="_blank" rel="noopener noreferrer" href="'+esc(s.url)+'">'+esc(s.published)+' ↗</a>').join(' · ')).join('')).join('');
  $('bio').innerHTML='<h1>'+esc(p.full_name)+'</h1><p>'+esc([p.nationality,...p.clubs,p.role,p.id].filter(Boolean).join(' · '))+'</p><div class="panel"><p>Aliases · '+esc(p.aliases.join(', ')||'None recorded')+'</p><p>Episode references · '+esc(p.episodes.join(', ')||'None recorded')+'</p><p>Outstanding · '+esc([...new Set([...(p.active_master?[]:['Active V3 master']),...p.missing,...(db.outstanding[p.id]||[])])].join(' · ')||'Check the shot plan')+'</p><details><summary>Research & source references</summary>'+research+p.legacy_research.map(f=>'<p>'+local(f,'Earlier study')+'</p>').join('')+p.sources.map(r=>'<p>'+local(r.path,r.authorization+' · '+r.period)+' '+esc(r.provenance)+'</p>').join('')+'<pre>'+esc(JSON.stringify(p.studies,null,2))+'</pre></details><details><summary>Design and approval history</summary><pre>'+esc(JSON.stringify({history:p.history,design:p.design,meme_ids:p.meme_ids},null,2))+'</pre></details></div>';
  fill('type','All types',p.assets.map(a=>a.kind));fill('edition','All versions',p.assets.map(a=>a.version));
  if($('version').value)$('edition').value=$('version').value;
  if($('expression').value)$('type').value='expression';
  files();window.scrollTo(0,0);
}
$('stats').textContent='Offline   /   '+db.health.people+' identities   /   '+db.health.assets+' files   /   '+people.filter(p=>p.active_master).length+' active V3   /   '+db.health.errors.length+' integrity alerts';
fill('club','All clubs',people.flatMap(p=>p.clubs));fill('nation','Nationality',people.map(p=>p.nationality));
fill('status','Approval',['Research only','LEGACY','V3_APPROVED','V3_CANDIDATE','NEEDS_REVISION','DEPRECATED']);
fill('expression','Expressions',assets.filter(a=>a.kind==='expression').map(a=>a.label));fill('version','Versions',assets.map(a=>a.version));
const filters=['search','club','nation','status','expression','version'];
filters.forEach(id=>$(id).oninput=render);$('reset').onclick=()=>{filters.forEach(id=>$(id).value='');render()};
$('cards').onclick=e=>{const b=e.target.closest('button');if(b)openPerson(people.find(p=>p.id===b.dataset.id))};
$('type').onchange=$('edition').onchange=files;
$('compare').onclick=()=>{$('type').value='master';$('edition').value='';files()};
$('all').onclick=()=>{$('type').value=$('edition').value='';files()};
$('back').onclick=()=>{$('detail').hidden=true;$('home').hidden=false;window.scrollTo(0,0)};
render();
