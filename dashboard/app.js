const $=s=>document.querySelector(s),main=$('main'),all=Object.values(db);
const sections={home:'Overview',BRF:'787 focus',INV:'Inventions',compare:'Compare',graph:'Graph',lab:'Lab',PRB:'Problems',RTE:'Routes',PAT:'Prior art',CMP:'Claims',DEV:'Engineering',timeline:'Timeline',SCI:'Principles',EXP:'Experiments',SIM:'Models',REV:'Reviews',REJ:'Rejected',OPP:'Opportunities',X:'Connections',QUE:'Queue',SRC:'Sources',DEC:'Decisions'};
const esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
const list=k=>all.filter(x=>x.id.startsWith(k+'-'));
const options=(items,sel)=>items.map(x=>'<option value="'+esc(x)+'" '+(x===sel?'selected':'')+'>'+esc(db[x]?x+' · '+db[x].title:x)+'</option>').join('');
function card(x){return '<a class="box" href="#'+x.id+'"><small>'+x.id+' · '+(x.year||x.status)+'</small><h3>'+esc(x.title)+'</h3>'+(x.score?'<span class="tag">'+x.score+'/100 · '+(x.primary?'Study':'Screen')+'</span> ':'')+esc(x.body.replace(/^# .*?\n/,'').replaceAll('**','').trim().slice(0,115))+'…</a>'}
const cards=items=>'<div class="grid">'+items.map(card).join('')+'</div>';
function body(x){
 const inline=line=>esc(line).replace(/\[([^\]]+)\]\((https?:\/\/[^)]+|\.\.\/[^)]+)\)|(https?:\/\/[^\s)]+)/g,(_,label,href,url)=>{
  let dest=href||url;
  if(dest.startsWith('../'))return '<a href="#BRF-0787">'+label+'</a>';
  return '<a target="_blank" rel="noreferrer" href="'+dest+'">'+(label||url)+'</a>'
 }).replace(/\*\*(.+?)\*\*/g,'<b>$1</b>');
 if(!x.body.startsWith('#'))return '<div class="body">'+inline(x.body)+'</div>';
 let code=false,table=false,out='';
 for(let line of x.body.split('\n').slice(1)){
  if(line.startsWith('```')){out+=code?'</pre>':'<pre>';code=!code;continue}
  if(code){out+=esc(line)+'\n';continue}
  if(line.startsWith('|')){
   if(/^\|[- :|]+$/.test(line))continue;
   if(!table)out+='<div class="scroll"><table>';
   let cell=table?'td':'th';table=true;
   out+='<tr>'+line.slice(1,-1).split('|').map(v=>'<'+cell+'>'+inline(v)+'</'+cell+'>').join('')+'</tr>';continue
  }
  if(table){out+='</table></div>';table=false}
  if(line.startsWith('## '))out+='<h2>'+inline(line.slice(3))+'</h2>';
  else if(line)out+='<p>'+inline(line)+'</p>'
 }
 return out+(table?'</table></div>':'')
}
function home(){
main.innerHTML='<section class="hero"><small>COMMERCIAL AVIATION　 /　 787</small><h1>Where fit changes<br>under load</h1><p>Two joints can show the same gap and respond differently to a shift in force. Explore the evidence behind a three-pad measurement study.</p><a href="#REV-ASM">Read the assembly review →</a><svg viewBox="0 0 400 300" fill="none" stroke="#8ad3e0"><g transform="rotate(-18 200 150)">'+Array.from({length:14},(_,i)=>'<path opacity="'+(.2+i*.05)+'" d="M30 '+(160+i*5)+' Q170 '+(5+i*4)+' 380 '+(120+i*6)+'"/>').join('')+'<path d="M60 65V132m-7 -9 7 9 7 -9M200 95V28m-7 9 7 -9 7 9M340 45V106m-7 -9 7 9 7 -9" stroke-width="3"/></g></svg></section><div class="stats">'+[['INV','Concepts'],['DEV','Technical studies'],['PAT','US documents'],['EXP','Test plans']].map(([k,t])=>'<a class="box" href="#'+k+'"><strong>'+list(k).length+'</strong>'+t+'</a>').join('')+'</div><h2>Dreamliner investigations</h2>'+cards(['BRF-0787','REV-SEA','REV-TEC'].map(id=>db[id]))+'<h2>Research funnel</h2><article>'+[['INV','Screened'],['DEV','Developed'],['CMP','Claim screens'],['REV','Eight-perspective reviews']].map(([k,t])=>{let n=list(k).filter(x=>/\d$/.test(x.id)).length;return t+' · '+n+'<progress value="'+n+'" max="'+list('INV').length+'"></progress>'}).join('')+'<p>No disclosure package cleared review. Patent coverage remains incomplete.</p></article><h2>Highest weighted screens</h2>'+cards(rankings['Weighted screen'].slice(0,3).map(id=>db[id]))}
function graph(id){
let x=db[id]||db['INV-0021'],ns=x.links;
main.innerHTML='<h1>Knowledge graph</h1><select id="focus" aria-label="Focus">'+options(Object.keys(db),x.id)+'</select> <a href="#'+x.id+'">Open record →</a><article class="graph"><svg style="max-height:none" viewBox="0 0 860 '+Math.ceil(ns.length/2)*62+'">'+ns.map((k,i)=>{let a=i%2?603:3,b=Math.floor(i/2)*62+3,h=Math.ceil(ns.length/2)*31;return '<path stroke="#94becb" d="M430 '+h+' L'+(i%2?a:a+254)+' '+(b+25)+'"/><a href="#graph/'+k+'"><rect x="'+a+'" y="'+b+'" width="254" height="51" rx="10" fill="#e6f4f7"/><text x="'+(a+10)+'" y="'+(b+19)+'" font-size="13">'+k+'</text><text x="'+(a+10)+'" y="'+(b+39)+'" font-size="13">'+esc(db[k].title.slice(0,31))+'</text></a>'}).join('')+'<rect x="325" y="50%" transform="translate(0,-23)" width="210" height="46" fill="#123853" rx="12"/><text x="430" y="50%" dy="5" fill="white" text-anchor="middle">'+x.id+'</text></svg></article>'+cards(ns.map(k=>db[k]));
$('#focus').onchange=e=>location.hash='graph/'+e.target.value
}
function compare(){
main.innerHTML='<h1>Compare concepts</h1><div class="grid">'+['INV-0021','INV-0009'].map((k,i)=>'<article><select aria-label="Concept '+i+'" id="c'+i+'">'+options(rankings['Weighted screen'],k)+'</select><div id="v'+i+'"></div></article>').join('')+'</div>';
for(let i of [0,1]){let s=$('#c'+i);s.onchange=()=>{let x=db[s.value];$('#v'+i).innerHTML='<h2><a href="#'+x.id+'">'+esc(x.title)+'</a></h2>'+body(x)+cards(x.links.map(k=>db[k]).filter(y=>y.id.startsWith('CMP-')))};s.onchange()}}
function lab(){
main.innerHTML='<h1>Scenario lab</h1><p>Illustrative inputs only. No validated limits or forecast.</p><div class="grid">'+[['Annual impact',['Uses',1000],['Hours saved',.5],['USD per hour',80],['Variable cost per use',15],['Annual support',10000]],['Cure sensitivity',['Core temperature K',301],['Activation factor K',6000],['Baseline hours at 298 K',3]],['Joint response',['Slope μm / load unit',60],['Slip μm',0],['Offset μm',0]]].map(([t,...fields],i)=>'<article id="f'+i+'"><h2>'+t+'</h2>'+fields.map(([n,v])=>'<label>'+n+'<input type="number" step="any" value="'+v+'"></label>').join('')+'<output></output></article>').join('')+'</div>'+cards(list('SIM'));
const formulas=[(n,h,r,c,s)=>'$'+(n*(h*r-c)-s).toLocaleString('en-US')+' net / year',(t,e,h)=>t>0?(h*Math.exp(e*(1/t-1/298))).toFixed(2)+' h · ideal isothermal step':'Enter positive K',(s,h,b)=>'Loop '+(Math.abs(h)>25?'hold':'clear')+' · dual '+(Math.max(Math.abs(h),Math.abs(s))>25?'hold':'clear')+' · first error '+(b-s)+' μm'];
formulas.forEach((f,i)=>{let a=$('#f'+i);a.oninput=()=>{let v=[...a.querySelectorAll('input')].map(x=>x.valueAsNumber);a.querySelector('output').textContent=v.every(Number.isFinite)?f(...v):'Complete inputs'};a.oninput()})}
function catalog(k){
let data=k==='timeline'?list('SRC').sort((a,b)=>a.year-b.year):k==='search'?all:list(k);
if(k==='QUE')data.sort((a,b)=>b.priority-a.priority);
main.innerHTML='<h1>'+esc(sections[k]||'Search')+'</h1>'+(k==='timeline'?'<p>Publication or access year. Open a source for connected research.</p>':'')+'<div class="filters">'+(k==='INV'?'<select aria-label="Ranking" id="rank">'+options(Object.keys(rankings))+'</select><select id="scope" aria-label="Scope"><option>All programs</option><option>787 candidates</option><option>Technical studies</option></select>':'')+'<input type="search" id="local" aria-label="Filter" placeholder="Filter by keyword or ID"></div><div id="items"></div>';
function refresh(){let q=$('#local').value.toLowerCase();let matches=(k==='INV'?rankings[$('#rank').value].map(i=>db[i]).filter(x=>[true,x.program,x.primary][$('#scope').selectedIndex]):data).filter(x=>[x.id,x.title,x.body].join(' ').toLowerCase().includes(q));$('#items').innerHTML='<p>'+matches.length+' records</p>'+cards(matches)}
if(k==='search')$('#local').value=$('#query').value;
$('.filters').oninput=refresh;refresh()}
function render(){
let [k,arg]=location.hash.slice(1).split('/');k=k||'home';let x=db[k];
$('nav').innerHTML=Object.entries(sections).map(([key,label])=>'<a class="'+(key===k.split('-')[0]?'on':'')+'" href="#'+key+'">'+label+'</a>').join('');
if(x){main.innerHTML='<small>'+x.id+' · '+x.status+'</small><h1>'+esc(x.title)+'</h1><a href="#graph/'+x.id+'">Explore connections →</a><article>'+body(x)+'</article><h2>Linked records</h2>'+cards(x.links.map(i=>db[i]))}
else if(k==='home')home();else if(k==='graph')graph(arg);else if(k==='compare')compare();else if(k==='lab')lab();else catalog(k);if(x)interactive(x);window.scrollTo(0,0)}
$('#query').oninput=()=>{if(location.hash!=='#search')location.hash='search';else catalog('search')};
window.onhashchange=render;render();
function interactive(x){
 if(x.diagram){
 const el=document.createElement('article');
 el.innerHTML='<small>FUNCTIONAL PATH · Select a branch</small><h3>'+esc(x.diagram[0])+'</h3><div class="filters"><button>Upper path</button><button>Lower path</button></div><output></output>';
 main.querySelector('article').before(el);
 el.querySelectorAll('button').forEach((b,i)=>b.onclick=()=>el.querySelector('output').textContent=[0,i+1,i+3,5].map(n=>x.diagram[n]).join(' → '));
 el.querySelector('button').click()
 }
 if(!['REV-ASM','INV-0021','BRF-0787'].includes(x.id))return;
 let panel=document.createElement('article');
 panel.innerHTML='<h2>Shift force across three pads</h2><p>Synthetic planar model · Same total load of 9 N, zero net moment. The two mock stacks differ only in their response to bending.</p><label>Load transfer δ (N)<input type="range" min="-1.4" max="1.4" step="0.1" value="1" id="trim"></label><svg viewBox="0 0 500 240" aria-label="Forces and displacements at three pads"></svg><output></output><p>Teal shows stack A. Orange shows stack B. Absolute offsets and other bending modes can escape. See <a href="#REV-ASM">ASM-0003</a> for assumptions.</p>';
 main.querySelector('article').before(panel);
 const range=$('#trim');
 range.oninput=()=>{
 const d=Number(range.value),q=[1,-2,1],p=[90,250,410];
 panel.querySelector('svg').innerHTML='<rect x="30" y="95" width="440" height="10" fill="#dfe8ef"/>'+q.map((v,i)=>'<g transform="translate('+p[i]+',0)"><text y="19" text-anchor="middle">'+(3+d*v).toFixed(1)+' N</text><path d="M0 27V88m-7 -7 7 7 7 -7" stroke="#153b59" stroke-width="'+(3+d*v)+'" fill="none"/></g>').join('')+[2,5].map((k,i)=>'<polyline fill="none" stroke="'+['#007f88','#d75b21'][i]+'" stroke-width="4" points="'+p.map((x,n)=>x+','+(165+4*k*d*q[n])).join(' ')+'"/>').join('');
 panel.querySelector('output').textContent='δ = '+d.toFixed(1)+' N · central travel A '+(6-4*d).toFixed(1)+' μm · B '+(6-10*d).toFixed(1)+' μm'
 };range.oninput()
}
