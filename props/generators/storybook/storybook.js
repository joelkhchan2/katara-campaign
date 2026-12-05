const D=__DATA__;
const KEY='s3-storybook-v1';let S={pg:0,house:null,dm:false,g:{},pack:[]};
try{const x=JSON.parse(localStorage.getItem(KEY)||'null');if(x&&typeof x==='object')S=Object.assign(S,x)}catch(e){}
function save(){try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}}
const $=id=>document.getElementById(id);
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
function pages(){let p=D.pre.slice();if(S.house&&D.houses[S.house]){const H=D.houses[S.house];p=p.concat(H.pages,D.post.map(x=>x.type==='slot'?H[x.slot]:x).filter(Boolean))}return p}
function gs(id,init){return S.g[id]||(S.g[id]=init())}
function art(k,alt){const u=D.img[k];if(u)return '<div class="art"><img alt="'+esc(alt||k)+'" src="'+u+'"></div>';
  return '<div class="art soon"><div><b>Picture to come</b>'+esc(alt||k)+'</div></div>'}
function go(n){const p=pages();S.pg=Math.max(0,Math.min(p.length-1,n));save();render();window.scrollTo(0,0)}
function pop(msg){const t=$('toast');t.textContent=msg;t.hidden=false;clearTimeout(pop.t);pop.t=setTimeout(()=>{t.hidden=true},2600)}

/* ---------- word lock ---------- */
function score(a,g){const r=Array(5).fill('x'),c={};for(let i=0;i<5;i++){if(g[i]===a[i])r[i]='g';else c[a[i]]=(c[a[i]]||0)+1}
 for(let i=0;i<5;i++){if(r[i]==='g')continue;if(c[g[i]]>0){r[i]='y';c[g[i]]--}}return r}
const ROWS=['QWERTYUIOP','ASDFGHJKL','ZXCVBNM'];
const LI=()=>({g:[],h:0,cur:'',rev:0});
function hintN(t){return Math.max(t.h||0,t.g.length>=5?2:(t.g.length>=3?1:0))}
function lockHTML(p){const L=D.locks[p.game],t=gs('L'+p.game,LI);
 const won=t.g.includes(L.answer),over=won||t.g.length>=6;let b='';
 for(let r=0;r<6;r++){const w=t.g[r],sc=w?score(L.answer,w):null,cu=!w&&r===t.g.length&&!over;b+='<div class="line">';
  for(let i=0;i<5;i++){const ch=w?w[i]:(cu?(t.cur[i]||''):'');b+='<div class="t '+(sc?sc[i]:(cu&&i===t.cur.length?'cur':''))+'">'+ch+'</div>'}b+='</div>'}
 const km={};t.g.forEach(w=>{const sc=score(L.answer,w);for(let i=0;i<5;i++){const q=km[w[i]],v=sc[i];if(!q||(q==='x'&&v!=='x')||(q==='y'&&v==='g'))km[w[i]]=v}});
 const kb=ROWS.map((row,ri)=>'<div class="kbr">'+(ri===2?'<button class="k wide" data-k="ENTER">Enter</button>':'')+row.split('').map(c=>'<button class="k '+(km[c]||'')+'" data-k="'+c+'">'+c+'</button>').join('')+(ri===2?'<button class="k wide" data-k="BACK" aria-label="Backspace">Del</button>':'')+'</div>').join('');
 const hints=L.hints.slice(0,hintN(t));
 return '<div class="riddle">'+esc(L.riddle)+'</div><div class="board">'+b+'</div><div class="msg" aria-live="polite">'+(won?'':(over?'Out of tries. Ask your DM for a hint.':'Guess '+(t.g.length+1)+' of 6'))+'</div>'
  +(won?'<div class="win">Click! The lock opens. The word was '+L.answer+'.</div>':'')
  +(hints.length?'<div style="border-left:4px solid var(--accent);padding:6px 12px;background:var(--soft);border-radius:0 8px 8px 0">'+hints.map(esc).join('<br>')+'</div>':'')
  +(t.rev&&!won?'<div class="win">The word is '+L.answer+'.</div>':'')+kb
  +'<div class="leg"><span><i style="background:var(--wg)"></i>Right letter, right place</span><span><i style="background:var(--wy)"></i>Right letter, wrong place</span><span><i style="background:var(--wx);opacity:.55"></i>Not in the word</span></div>'}
function lockDM(p){const L=D.locks[p.game],t=gs('L'+p.game,LI);
 return '<div class="row"><button class="btn" data-a="lh" '+(hintN(t)>=L.hints.length?'disabled':'')+'>Passed the check: give hint '+Math.min(L.hints.length,hintN(t)+1)+'</button><button class="btn" data-a="lr">Show the word</button><button class="btn warn" data-a="lz">Reset lock</button></div><p class="small muted" style="margin:6px 0 0">Answer: <b>'+L.answer+'</b>. Hints: '+L.hints.map(esc).join(' / ')+'. They also appear on their own after guess 3 and guess 5.</p><p class="small muted" style="margin:4px 0 0">'+esc(L.reward||'')+'</p>'}
function lockKey(k){const p=pages()[S.pg];if(!p||p.type!=='lock')return;const L=D.locks[p.game],t=gs('L'+p.game,LI);if(t.g.includes(L.answer))return;
 if(k==='BACK')t.cur=t.cur.slice(0,-1);else if(k==='ENTER'){if(t.cur.length<5){pop('Five letters, please.');return}t.g.push(t.cur);t.cur=''}else if(t.cur.length<5)t.cur+=k;save();render()}

/* ---------- hidden objects ---------- */
const REG=['top left','top','top right','left','middle','right','bottom left','bottom','bottom right'];
function cellOf(it){return Math.min(2,Math.floor(it.y/33.34))*3+Math.min(2,Math.floor(it.x/33.34))}
const HI=()=>({f:{},b:{},h:{},rev:{}});
function hst(id){return gs('H'+id,HI)}
function clickable(H){return !!(H.img&&D.img[H.img]&&H.items[0].x!=null)}
function huntHTML(p){const H=D.hunts[p.game],t=hst(p.game),ck=clickable(H);
 let n=0;H.items.forEach(i=>{if(t.f[i.id])n++});
 let h='<div class="bar"><i style="width:'+(n/H.items.length*100)+'%"></i></div>';
 if(ck){h+='<div class="stage" id="stage"><img alt="'+esc(H.title)+'" src="'+D.img[H.img]+'" draggable="false">';
  H.items.forEach(i=>{if(t.f[i.id])h+='<div class="mk found" style="left:'+i.x+'%;top:'+i.y+'%;width:'+(i.r*2)+'%;aspect-ratio:1"></div>';
   else if(t.rev[i.id])h+='<div class="mk rev" style="left:'+i.x+'%;top:'+i.y+'%;width:'+(i.r*2)+'%;aspect-ratio:1"></div>';
   else if((t.h[i.id]||0)>=1){const c=cellOf(i);h+='<div class="cell" style="left:'+(c%3)*33.333+'%;top:'+Math.floor(c/3)*33.333+'%;width:33.333%;height:33.333%"></div>'}});
  (H.bonus||[]).forEach(b=>{if(t.b[b.id])h+='<div class="mk found" style="left:'+b.x+'%;top:'+b.y+'%;width:'+(b.r*2)+'%;aspect-ratio:1"></div>'});
  h+='</div>'}
 else if(H.img&&D.img[H.img])h+=art(H.img,H.title);
 else h+=art('x',H.title+' (the picture arrives soon; the list still works)');
 h+='<div class="list"><b>Find these'+(ck?' (tap the picture)':' (tap a name when you spot it)')+'</b>';
 H.items.forEach(i=>{const d=!!t.f[i.id],hl=t.h[i.id]||0;
  const tp=ck&&i.x!=null;h+=(tp?'<div class="ci'+(d?' done':'')+'">':'<button class="ci'+(d?' done':'')+'" data-a="tick" data-id="'+i.id+'">')+'<span class="bx">'+(d?'&#10003;':'')+'</span><span><span class="nm">'+esc(d?(i.found||i.name):i.name)+'</span>'
   +(!d&&hl>=1?'<span class="hn">'+(i.x!=null&&ck?'Look '+REG[cellOf(i)]+'. ':'')+(hl>=2?esc(i.nudge):'')+'</span>':'')+'</span>'+(tp?'</div>':'</button>')});
 h+='</div><div class="msg" id="hmsg" aria-live="polite"></div>';
 if(n===H.items.length){h+='<div class="win">Everything found!</div>';const hp=H.items.filter(i=>i.helper||i.pack).map(i=>i.pack||i.name);if(H.award)hp.push(H.award);
  if(hp.length)h+='<div class="helper">You take: '+hp.map(esc).join(', ')+'</div>'}
 return h}
function huntDM(p){const H=D.hunts[p.game],t=hst(p.game),ck=clickable(H);let h='';
 H.items.forEach(i=>{if(t.f[i.id])return;const hl=t.h[i.id]||0;
  h+='<div class="it"><div><b>'+esc(i.name)+(i.helper?' (helper)':(i.pack?' (loot)':''))+'</b><small>'+esc(i.nudge)+'</small></div><div class="row">'
   +(ck?'<button class="btn" data-a="hr" data-id="'+i.id+'" '+(hl>=1?'disabled':'')+'>Region</button>':'')
   +'<button class="btn" data-a="hn" data-id="'+i.id+'" '+(hl>=2?'disabled':'')+'>Nudge</button>'
   +(ck?'<button class="btn" data-a="hs" data-id="'+i.id+'">Show</button>':'')
   +'<button class="btn" data-a="hf" data-id="'+i.id+'">Found</button></div></div>'});
 if(!h)h='<p class="small muted">All found.</p>';
 return h+'<div class="row"><button class="btn warn" data-a="hz">Reset scene</button></div><p class="small muted" style="margin:6px 0 0">Ladder: Region (one ninth of the picture), then Nudge (in words), then Show (marks it). Give one rung per passed check.</p><p class="small muted" style="margin:4px 0 0">'+esc(H.reward||'')+'</p>'}
function huntClick(e){const p=pages()[S.pg],H=D.hunts[p.game],t=hst(p.game),st=$('stage');if(!st)return;
 const r=st.getBoundingClientRect(),px=(e.clientX-r.left)/r.width*100,py=(e.clientY-r.top)/r.height*100,ar=r.height/r.width;
 const it=H.items.find(i=>!t.f[i.id]&&Math.hypot(px-i.x,(py-i.y)*ar)<=i.r);
 if(it){found(H,t,it);return}
 const b=(H.bonus||[]).find(i=>!t.b[i.id]&&Math.hypot(px-i.x,(py-i.y)*ar)<=i.r);
 if(b){t.b[b.id]=1;save();pop(b.name+(b.gp?': '+b.gp+' gp. ':'. ')+(b.found||''));render();return}
 const m=document.createElement('div');m.className='mk miss';m.style.left=px+'%';m.style.top=py+'%';st.appendChild(m);setTimeout(()=>m.remove(),900);$('hmsg').textContent='Not there. Keep looking.'}
function found(H,t,it){t.f[it.id]=1;const lb=it.pack||it.name;if((it.helper||it.pack)&&!S.pack.includes(lb))S.pack.push(lb);save();pop('Found: '+(it.found||it.name));render()}

/* ---------- traps ---------- */
function trapHTML(p){const s=gs('T'+p.key,()=>({call:0,res:''})),T=p.trap;let h='';
 if(s.call)h+='<div class="helper">Make a <b>'+T.ability+'</b> saving throw. Roll a d20 and add your '+T.ability+' modifier. Beat <b>DC '+T.dc+'</b> to succeed.<br><span class="small">'+esc(T.teach)+'</span></div>';
 if(s.res==='ok')h+='<div class="win">Success! '+esc(T.ok)+'</div>';
 if(s.res==='fail')h+='<div class="win" style="border-color:var(--warn)">Failed. '+esc(T.fail)+'</div>';
 return h}
function trapDM(p){const s=gs('T'+p.key,()=>({call:0,res:''}));
 return '<div class="row"><button class="btn" data-a="tc">Call for the '+p.trap.ability+' save</button><button class="btn" data-a="tok">Success</button><button class="btn" data-a="tfail">Failed</button><button class="btn warn" data-a="tz">Reset</button></div><p class="small muted" style="margin:6px 0 0">Success shows: '+esc(p.trap.ok)+'<br>Failure shows: '+esc(p.trap.fail)+'</p>'}

/* ---------- papers ---------- */
function paperHTML(p){const open=!p.hide||S.g['P'+p.key];
 if(!open)return '<div class="helper">There is something here to read. Your DM shows it when you find it.</div>';
 return '<div class="paper '+p.paper.kind+'">'+p.paper.html+'</div>'}
function paperDM(p){const o=!!S.g['P'+p.key];return '<div class="row"><button class="btn" data-a="'+(o?'ph':'ps')+'">'+(o?'Hide the paper':'They found it: show the paper')+'</button></div>'}

/* ---------- pages ---------- */
function body(p){let h='';
 if(p.type==='choose'){h+='<div class="cards">'+D.order.map(k=>'<button class="hc" data-a="pick" data-id="'+k+'" aria-pressed="'+(S.house===k)+'"><img alt="" src="'+(D.img[D.houses[k].slip]||D.img[D.houses[k].ext]||'')+'"><span>'+esc(D.houses[k].name)+'</span></button>').join('')+'</div>';
  if(!S.house)h+='<p class="small muted">Count to three and everyone points at their top choice. Tap the house the table picks.</p>'}
 else if(p.type==='lock')h+=lockHTML(p);
 else if(p.type==='hunt')h+=huntHTML(p);
 else if(p.type==='trap')h+=trapHTML(p);
 else if(p.type==='link')h+='<a class="btn primary big" href="'+p.url+'" target="_blank" rel="noopener">'+esc(p.label)+'</a>';
 if(p.paper)h+=paperHTML(p);
 if(p.pack&&S.pack.length)h+='<div><b class="small">The party carries:</b><div class="pack">'+S.pack.map(x=>'<span class="chip">'+esc(x)+'</span>').join('')+'</div></div>';
 return h}
function dmBlock(p){let h='<div class="dmp"><h3>DM only</h3>';
 if(p.type==='lock')h+=lockDM(p);else if(p.type==='hunt')h+=huntDM(p);else if(p.type==='trap')h+=trapDM(p);
 if(p.paper&&p.hide)h+=paperDM(p);
 if(p.dm)h+='<details class="dmx"'+(p.type==='story'||p.type==='choose'?' open':'')+'><summary>Notes for this page</summary>'+p.dm+'</details>';
 return h+'</div>'}
function render(){const P=pages();if(S.pg>=P.length)S.pg=P.length-1;const p=P[S.pg];
 $('dmb').setAttribute('aria-pressed',S.dm);$('pgn').textContent=(S.pg+1)+' / '+P.length+(S.house?'':' (more after you pick a house)');
 $('prog').style.width=((S.pg+1)/P.length*100)+'%';
 const keys=p.img?(Array.isArray(p.img)?p.img:[p.img]):[];
 const hunt=p.type==='hunt';
 const left=(hunt||p.type==='choose')?'':(keys.length?'<div style="min-width:0">'+keys.map(k=>art(k,String(k).startsWith('soon:')?k.slice(5):(p.alt||p.title))).join('')+'</div>':'');
 const single=hunt||p.type==='choose'||!keys.length;
 $('page').innerHTML='<div class="book" style="'+(single?'grid-template-columns:minmax(0,1fr);max-width:'+(hunt?'980':'760')+'px;margin:0 auto':'')+'">'+left
  +'<div class="txt"><div><p class="eyebrow">'+esc(p.ch||'')+'</p><h1>'+esc(p.title)+'</h1></div>'+(p.cap?'<div class="cap'+(!keys.length&&!hunt&&p.type!=='choose'?' bigtext':'')+'">'+p.cap+'</div>':'')+body(p)+'</div></div>'
  +(S.dm?dmBlock(p):'');
 const last=S.pg>=P.length-1;
 $('prev').disabled=S.pg===0;$('next').disabled=last||(p.type==='choose'&&!S.house);
 bind()}
function bind(){const sg=$('stage');if(sg)sg.onpointerdown=huntClick;
 document.querySelectorAll('[data-k]').forEach(k=>k.onclick=()=>lockKey(k.dataset.k));
 document.querySelectorAll('[data-a]').forEach(b=>b.onclick=()=>act(b.dataset.a,b.dataset.id))}
function act(a,id){const p=pages()[S.pg];
 if(a==='pick'){if(S.house!==id){S.house=id;S.pack=[];S.g={}}save();render();go(S.pg+1);return}
 if(a==='lh'){const t=gs('L'+p.game,LI);t.h=Math.min(D.locks[p.game].hints.length,hintN(t)+1)}
 else if(a==='ps'){S.g['P'+p.key]=1}
 else if(a==='ph'){delete S.g['P'+p.key]}
 else if(a==='lr'){gs('L'+p.game,LI).rev=1}
 else if(a==='lz'){delete S.g['L'+p.game]}
 else if(a==='tc'||a==='tok'||a==='tfail'||a==='tz'){const s=gs('T'+p.key,()=>({call:0,res:''}));if(a==='tc')s.call=1;else if(a==='tok'){s.call=1;s.res='ok'}else if(a==='tfail'){s.call=1;s.res='fail'}else delete S.g['T'+p.key]}
 else if(p.type==='hunt'){const H=D.hunts[p.game],t=hst(p.game),it=H.items.find(i=>i.id===id);
  if(a==='hr')t.h[id]=Math.max(t.h[id]||0,1);
  else if(a==='hn')t.h[id]=2;
  else if(a==='hs')t.rev[id]=1;
  else if(a==='hf'||a==='tick'){if(it&&!t.f[id]){found(H,t,it);return}}
  else if(a==='hz'){delete S.g['H'+p.game];S.pack=S.pack.filter(x=>!H.items.some(i=>(i.helper||i.pack)&&(i.pack||i.name)===x))}}
 save();render()}
$('prev').onclick=()=>go(S.pg-1);$('next').onclick=()=>go(S.pg+1);
$('dmb').onclick=()=>{S.dm=!S.dm;save();render()};
document.addEventListener('keydown',e=>{if(e.ctrlKey||e.metaKey||e.altKey)return;const p=pages()[S.pg];
 if(p&&p.type==='lock'){if(/^(Enter|Backspace|[a-zA-Z])$/.test(e.key)){e.preventDefault();if(document.activeElement&&document.activeElement.blur)document.activeElement.blur()}if(e.key==='Enter'){lockKey('ENTER');return}if(e.key==='Backspace'){lockKey('BACK');return}if(/^[a-zA-Z]$/.test(e.key)){lockKey(e.key.toUpperCase());return}}
 if(e.key==='ArrowRight'&&!$('next').disabled)go(S.pg+1);else if(e.key==='ArrowLeft'&&!$('prev').disabled)go(S.pg-1)});
render();
