const $=s=>document.querySelector(s),main=$('main'),all=Object.values(db);
const sections={home:'Overview',R3:'Third round',LAB:'Second round',BRF:'787 focus',INV:'Inventions',compare:'Compare',graph:'Graph',lab:'Lab',PRB:'Problems',RTE:'Routes',PAT:'Prior art',CMP:'Claims',DEV:'Engineering',timeline:'Timeline',SCI:'Principles',EXP:'Experiments',SIM:'Models',REV:'Reviews',REJ:'Rejected',OPP:'Opportunities',X:'Connections',QUE:'Queue',SRC:'Sources',CIT:'Further reading',DEC:'Decisions'};
const esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;');
const list=k=>all.filter(x=>x.id.startsWith(k+'-'));
const options=(items,sel)=>items.map(x=>'<option value="'+esc(x)+'" '+(x===sel?'selected':'')+'>'+esc(db[x]?x+' · '+db[x].title:x)+'</option>').join('');
function card(x){return '<a class="box" href="#'+x.id+'"><small>'+x.id+' · '+(x.year||x.status)+'</small><h3>'+esc(x.title)+'</h3>'+(x.score?'<span class="tag">'+x.score+'/100 · '+(x.primary?'Study':'Screen')+'</span> ':'')+esc(x.body.replace(/^# .*?\n/,'').replaceAll('**','').trim().slice(0,115))+'…</a>'}
const cards=items=>'<div class="grid">'+items.map(card).join('')+'</div>';
function body(x){
 const inline=line=>esc(line).replace(/\[([^\]]+)\]\(([^)]+)\)|(https?:\/\/[^\s)]+)/g,(_,label,href,url)=>{
  let dest=x.local?.[href]||href||url;
  if(dest.startsWith('#'))return '<a href="'+dest+'">'+label+'</a>';
  if(!dest.startsWith('https://') && !dest.startsWith('../'))return label||url;
  if(dest.startsWith('../'))return '<a href="#BRF-0787">'+label+'</a>';
  return '<a target="_blank" rel="noreferrer" href="'+dest+'">'+(label||url)+'</a>'
 }).replace(/\*\*(.+?)\*\*/g,'<b>$1</b>');
 if(!x.body.startsWith('#'))return '<div class="body">'+inline(x.body)+'</div>';
 let code=false,table=false,out='';
 for(let line of x.body.split('\n').slice(1)){
  if(line.startsWith('```')){out+=code?'</pre>':'<pre>';code=!code;continue}
  if(code){out+=esc(line)+'\n';continue}
  if(line.startsWith('!['))continue;
  if(line.startsWith('    ')){out+='<pre>'+esc(line.trimEnd())+'</pre>';continue}
  if(line.startsWith('|')){
   if(/^\|[- :|]+$/.test(line))continue;
   if(!table)out+='<div class="scroll"><table>';
   let cell=table?'td':'th';table=true;
   out+='<tr>'+line.slice(1,-1).split('|').map(v=>'<'+cell+'>'+inline(v)+'</'+cell+'>').join('')+'</tr>';continue
  }
  if(table){out+='</table></div>';table=false}
  if(line.startsWith('- ')||line.startsWith('* '))out+='<p>• '+inline(line.slice(2))+'</p>';
  else if(line.startsWith('### '))out+='<h3>'+inline(line.slice(4))+'</h3>';
  else if(line.startsWith('## '))out+='<h2>'+inline(line.slice(3))+'</h2>';
  else if(line)out+='<p>'+inline(line)+'</p>'
 }
 return out+(table?'</table></div>':'')
}
function home(){
main.innerHTML='<section class="hero"><small>787 RESEARCH　 /　 ROUND 03</small><h1>When two gauges<br>agree by mistake</h1><p>A stiff linkage can make two readings agree even when the overlap is too short. Move the slider to see how.</p><a href="#R3-G3">Test the mechanism →</a><svg viewBox="0 0 400 300" fill="none" stroke="#8ad3e0" aria-hidden="true"><g transform="rotate(-12 200 150)"><rect x="30" y="55" width="340" height="190" rx="12" stroke-opacity=".45"/>'+Array.from({length:31},(_,i)=>'<path opacity=".52" d="M'+(50+i*10)+' 65v'+(i%5===0?25:12)+'"/>').join('')+'<path d="M55 118H240v22H55zM345 168H170v22h175z" fill="#73dace" fill-opacity=".24" stroke-width="2"/><path d="M170 98V220M240 98V220" stroke-dasharray="5 5"/><path stroke="white" stroke-width="2" d="M172 213H238m-8 -6 8 6 -8 6m-50 -12 -8 6 8 6"/></g></svg></section><div class="stats">'+[['R3','New reports'],['LAB','Round two reports'],['PAT','US patent documents'],['INV','Original concepts']].map(([k,t])=>'<a class="box" href="#'+k+'"><strong>'+list(k).length+'</strong>'+t+'</a>').join('')+'</div><h2>Dreamliner investigations</h2>'+cards(['R3-IP3','R3-NX3','R3-NP3','R3-NS3','R3-NA3','R3-NM3'].map(id=>db[id]))+'<h2>Research funnel</h2><article>'+[['INV','Screened'],['DEV','Developed'],['CMP','Claim screens'],['REV','Eight-perspective reviews']].map(([k,t])=>{let n=list(k).filter(x=>/\d$/.test(x.id)).length;return t+' · '+n+'<progress value="'+n+'" max="'+list('INV').length+'"></progress>'}).join('')+'<p>No disclosure package cleared review. Patent coverage remains incomplete.</p></article><h2>Original scores · see later decisions first</h2>'+cards(rankings['Weighted screen'].slice(0,3).map(id=>db[id]))}
function graph(id){
let x=db[id]||db['R3-G3'],ns=x.links;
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
 if(x.id==='R3-G3')opposed(main.querySelector('article'));
 if(x.id==='R3-NX3')couponArray(main.querySelector('article'));
 if(x.id==='LAB-C2')splice(main.querySelector('article'));
 if(x.id==='LAB-M4')sector(main.querySelector('article'));
 if(x.update)main.querySelector('article').before(Object.assign(document.createElement('div'),{innerHTML:'<a class="box" href="#'+x.update+'"><b>Updated decision → </b>'+esc(db[x.update].action)+'</a>'}));
 if(x.diagram){
 const el=document.createElement('article');
 el.innerHTML='<small>FUNCTIONAL PATH · Select a branch</small><h3>'+esc(x.diagram[0])+'</h3><div class="filters"><button>Upper path</button><button>Lower path</button></div><output></output>';
 main.querySelector('article').before(el);
 el.querySelectorAll('button').forEach((b,i)=>b.onclick=()=>el.querySelector('output').textContent=[0,i+1,i+3,5].map(n=>x.diagram[n]).join(' → '));
 el.querySelector('button').click()
 }
 if(!['REV-ASM','INV-0021'].includes(x.id))return;
 let panel=document.createElement('article');
 panel.innerHTML='<h2>Shift force across three pads</h2><a href="#LAB-A2">Why this candidate was set aside →</a><p>Synthetic planar model · Same total load of 9 N, zero net moment. The two mock stacks differ only in their response to bending.</p><label>Load transfer δ (N)<input type="range" min="-1.4" max="1.4" step="0.1" value="1" id="trim"></label><svg viewBox="0 0 500 240" aria-label="Forces and displacements at three pads"></svg><output></output><p>Teal shows stack A. Orange shows stack B. Absolute offsets and other bending modes can escape. See <a href="#REV-ASM">ASM-0003</a> for assumptions.</p>';
 main.querySelector('article').before(panel);
 const range=$('#trim');
 range.oninput=()=>{
 const d=Number(range.value),q=[1,-2,1],p=[90,250,410];
 panel.querySelector('svg').innerHTML='<rect x="30" y="95" width="440" height="10" fill="#dfe8ef"/>'+q.map((v,i)=>'<g transform="translate('+p[i]+',0)"><text y="19" text-anchor="middle">'+(3+d*v).toFixed(1)+' N</text><path d="M0 27V88m-7 -7 7 7 7 -7" stroke="#153b59" stroke-width="'+(3+d*v)+'" fill="none"/></g>').join('')+[2,5].map((k,i)=>'<polyline fill="none" stroke="'+['#007f88','#d75b21'][i]+'" stroke-width="4" points="'+p.map((x,n)=>x+','+(165+4*k*d*q[n])).join(' ')+'"/>').join('');
 panel.querySelector('output').textContent='δ = '+d.toFixed(1)+' N · central travel A '+(6-4*d).toFixed(1)+' μm · B '+(6-10*d).toFixed(1)+' μm'
 };range.oninput()
}
function sector(element){
 const demo=document.createElement('article');
 demo.innerHTML='<h2>Which raised spots disappear?</h2><p>One stationary sector on a curved coupon. Change the contact pattern and spacing. The two outputs describe the ideal geometry with no instrument noise.</p><div class="grid"><label>Raised contacts<select id="feature"><option>Fixed land only</option><option>Land and both near tips</option><option>Land and one near tip</option><option>Near tips at half height</option><option>Uniform layer</option><option>Clean surface</option></select></label><label>Outer / inner spacing<select id="span"><option value="1.4142135623730951">√2 · equal pitches</option><option>1.8</option><option>2</option></select></label><label>Step height (μm)<input id="rise" type="range" min="10" max="80" value="30"></label></div><svg viewBox="0 0 540 215" aria-label="Five sensor positions and relative contact lift"></svg><output></output><p class="verdict"></p>';
 element.before(demo);
 demo.oninput=()=>{
  const t=Number($('#rise').value),k=Number($('#span').value),idx=$('#feature').selectedIndex;
  const d=[[0,0,1,0,0],[0,1,1,1,0],[0,1,1,0,0],[0,.5,1,.5,0],[1,1,1,1,1],[0,0,0,0,0]][idx].map(v=>v*t);
  const points=[-1,-1/k,0,1/k,1],b=1/(k*k-1);
  const h=d[2]-(1+b)*(d[1]+d[3])/2+b*(d[0]+d[4])/2;
  const mismatch=d[4]-d[0]-k*(d[3]-d[1]);
  let svg='<path d="M50 136 Q270 204 490 136" fill="none" stroke="#b1c7d5" stroke-width="4"/>';
  for(let i=0;i<5;i++){
   const x=270+220*points[i],y=170-34*points[i]**2;
   const color=['#087972','#b05118','#173750','#b05118','#087972'][i];
   svg+='<g transform="translate('+x+',0)"><text y="24" text-anchor="middle" fill="'+color+'">'+['Far','Near','Land','Near','Far'][i]+'</text><rect x="-10" width="20" y="34" height="'+(y-d[i]-34)+'" rx="4" fill="'+color+'"/><rect x="-15" width="30" y="'+(y-d[i])+'" height="'+d[i]+'" fill="#ffb34a"/><text y="201" text-anchor="middle">'+d[i]+' μm</text></g>'
  }
  demo.querySelector('svg').innerHTML=svg;
  demo.querySelector('output').textContent='Height '+(Math.abs(h)<1e-8?0:h).toFixed(1)+' μm · scaled angle difference '+mismatch.toFixed(1)+' μm';
  demo.querySelector('.verdict').textContent=idx===5?'Smooth quadratic curvature cancels in both outputs.':Math.abs(h)+Math.abs(mismatch)<1e-8?'Blind spot. Both outputs are zero despite a lifted land.':Math.abs(h)<1e-8?'The height signal cancels. The independent angle reading still changes.':'The ideal geometry produces a signal. Noise, tool compliance and contact width may hide it.';
 };
 demo.oninput()
}
function splice(element){
 const demo=document.createElement('article');
 demo.innerHTML='<h2>Same drawing, different minimum overlap</h2><p>A locating reference can move by one tick. The fourth case adds independent play at both ends. The last case resets the locator between operations. The minimum overlap required in this example is three ticks.</p><label>Physical reference <select id="datum"><option>Separate locators</option><option>Shared locator, same motion</option><option>Shared locator, opposite motion</option><option>Shared locator + ±0.6 play per end</option><option>Reset locator + ±0.6 play per end</option></select></label><label>Nominal overlap <input id="widthTicks" type="range" min="0" max="8" value="4"></label><svg viewBox="0 0 500 148" aria-label="Model of the least overlap between two pieces"></svg><output></output><p>Illustrative translation only. No aircraft dimensions or approved limits.</p>';
 element.before(demo);
 demo.oninput=()=>{
  const mode=$('#datum').selectedIndex, n=Number($('#widthTicks').value), worst=Number((n-[2,0,2,1.2,3.2][mode]).toFixed(1));
  const a=250+worst*12, b=250-worst*12;
  demo.querySelector('svg').innerHTML='<path d="M20 40H'+a+'" stroke="#007e79" stroke-width="36"/><path d="M'+b+' 90H480" stroke="#2a5170" stroke-width="36"/><path d="M'+a+' 15V125M'+b+' 15V125" stroke="#ae5319" stroke-width="2" stroke-dasharray="4 3"/><text x="38" y="46" fill="white">D-1</text><text x="427" y="96" fill="white">D-2</text>';
  demo.querySelector('output').textContent='Nominal '+n+' · minimum '+worst+' · '+(worst<3?'Review splice':'Meets this example only')
 };
 demo.oninput()
}

function opposed(element){
 const panel=document.createElement('article');
 panel.innerHTML=`<h2>Can the linkage create a false pass?</h2>
 <p>The true overlap is 2.95 mm. One reading is high by 0.30 mm. The other starts out correct. Increasing the linkage stiffness draws the two readings together.</p>
 <label>Linkage stiffness ÷ local stiffness <strong id="ratioVal"></strong>
 <input id="ratio" type="range" min="0" max="10" value="8" step=".25"></label>
 <svg viewBox="0 0 520 176" role="img" aria-label="Separate readings and readings pulled toward one another by a linkage"></svg>
 <output aria-live="polite"></output><p id="loaded"></p>
 <p>In this mock test, both readings must exceed 3.06 mm and differ by at most 0.020 mm. The independent readings always flag this case. These are synthetic values from GR3-003.</p>`;
 element.before(panel);
 panel.oninput=()=>{
   const r=$('#ratio').valueAsNumber, gap=.30/(1+2*r), a=3.10+gap/2,b=3.10-gap/2;
   $('#ratioVal').textContent=r.toFixed(2);
   const x=v=>115+(v-2.88)*850;
   let svg='<rect x="'+x(3.06)+'" y="28" width="'+(505-x(3.06))+'" height="112" fill="#ddf3ed"/><path d="M'+x(3.06)+' 26v117" stroke="#0b756d" stroke-dasharray="5 4"/><text x="'+x(3.06)+'" y="18" text-anchor="middle" fill="#0b756d">3.06</text>';
   for(const [label,y,u,v] of [['Free',60,3.25,2.95],['Linked',116,a,b]]){
     svg+='<text x="4" y="'+(y+6)+'" fill="#193a53" font-size="18">'+label+'</text><path d="M108 '+y+'H505" stroke="#9eb4c3"/>';
     for(const [t,dy,color] of [[u,-7,'#116486'],[v,7,'#a24a10']])
       svg+='<circle cx="'+x(t)+'" cy="'+(y+dy)+'" r="7" fill="'+color+'"/>';
   }
   panel.querySelector('svg').innerHTML=svg+'<text x="114" y="166" fill="#567183">2.88</text><text x="505" y="166" text-anchor="end" fill="#567183">3.34 mm</text>';
   panel.querySelector('output').textContent=a.toFixed(4)+' and '+b.toFixed(4)+' mm · gap '+gap.toFixed(4)+' mm';
   $('#loaded').textContent=b>3.06 && gap<=.020?'False pass. The linkage moves the good reading above the threshold.':'Hold. The original error is still detectable.'
 };
 panel.oninput()
}

function couponArray(element){
 const panel=document.createElement('article');
 panel.innerHTML=`<h2>Test the eight-site layout</h2>
 <p>Each cell lists preparations A and B. Teal pairs contribute positively to the interaction estimate. Orange pairs subtract. A single dot marks an unused site.</p>
 <label>Press bias <select id="bias"><option>Cubic gradient</option><option>Stable fourth-order gradient</option><option>Fourth-order gradient changes sign</option></select></label>
 <div class="grid" id="arrays"></div><output aria-live="polite"></output>
 <p>The true interaction is zero. Reversing A cancels a stable position effect across pressings. A changing effect can survive the reversal.</p>`;
 element.before(panel);
 panel.oninput=()=>{
   const positions=[-3,-1,1,3],mode=$('#bias').selectedIndex, values=[];
   $('#arrays').innerHTML=[0,1].map(flip=>{
     let sum=0, rows='';
     for(const x of positions)for(const y of positions){
       const blank=Math.abs(x)===Math.abs(y), a=Number(x>0)^flip, b=Number((y>0)===(Math.abs(y)===1));
       const field=mode===0?x*x*y:x*x*x*y/8*(mode===2&&flip?-1:1);
       if(!blank)sum+=(a===b?1:-1)*field/2;
       rows+='<span style="padding:11px 0;text-align:center;border-radius:4px;background:'+(blank?'#edf2f6':a===b?'#086860':'#9f491f')+';color:'+(blank?'#758999':'white')+'">'+(blank?'·':''+a+b)+'</span>'
     }
     values.push(sum);
     return '<div><h3>Press '+(flip+1)+'</h3><div style="display:grid;grid-template-columns:repeat(4,1fr);gap:5px">'+rows+'</div></div>'
   }).join('');
   panel.querySelector('output').textContent='Press 1 = '+values[0]+' · Press 2 = '+values[1]+' · Mean = '+(values[0]+values[1])/2
 };
 panel.oninput()
}
