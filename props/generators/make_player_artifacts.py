"""Player-facing Claude Artifact pages for Session 3: Hidden Objects (with picture checklist) and Word Locks (green/yellow/grey).
Run from the repo root: python3 -I props/generators/make_player_artifacts.py
Writes props/session-3/artifacts/hidden-objects-players.html and word-locks-players.html. No DM answers on either page."""
import base64, io, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image
from artifacts_common import data_uri, page, ROOT
from make_artifacts import HO_SCENES, WL, OUT

WHAT = {
 'fox': 'A small flat brass tile with a fox on it.', 'owl': 'A small flat brass tile with an owl on it.',
 'hare': 'A small flat brass tile with a hare (a big rabbit) on it.', 'heron': 'A small flat brass tile with a heron (a tall bird with long legs) on it.',
 'thimble': 'A tiny metal cup that goes on your finger so a needle cannot poke you.', 'button': 'A shiny gold button.', 'scissors': 'Sewing scissors.',
 'wheel': 'A round brass wheel you turn, like a tiny steering wheel.', 'gauge': 'A round dial with a needle. It shows how hard the steam is pushing.',
 'cork': 'A cork. It plugs the neck of a bottle.', 'ring': 'A flat brass ring (called a washer) that seals a pipe joint.',
 'whistle': 'A little domed cap that sits on top of a steam whistle.', 'knob': 'A brass knob you twist to open or close something.',
 'hat': 'A big floppy hat with a pin shaped like a moth.', 'coin': 'A gold coin with a tiny moth stamped on it.', 'book': 'A leather notebook with a clasp.'}
FOUND = {
 'fox': 'A brass fox. It fits the fox slot.', 'owl': 'A brass owl, tucked in with the spools.', 'hare': 'A brass hare, poking out of a coat pocket.', 'heron': 'A brass heron, in the umbrella stand.',
 'thimble': 'A silver thimble. Worth 3 gp.', 'button': 'A gold button. Worth 3 gp.', 'scissors': 'Good sewing scissors, hanging on a hook.',
 'wheel': 'A brass wheel, under the big red cushion.', 'gauge': 'A round gauge, in a teacup.', 'cork': 'A cork, hiding in the sugar bowl.',
 'ring': 'A flat brass ring on the spoon hooks.', 'whistle': 'A little domed cap, behind the chair.', 'knob': 'A brass knob, on the windowsill.',
 'hat': 'Bryan\'s hat. The brim is dusty with grey powder, and the lining has a strange sleeve in it.', 'coin': 'A gold coin with a tiny moth stamped on it.', 'book': 'Bryan\'s receipt book, full of addresses.'}
DONE = {'c1': 'All four tiles found. Show your DM.', 'c2': 'All six fittings found. Show your DM.', 'c3': 'All three proofs found. Show your DM.'}


def crop(img, x, y, r, size=150):
    im = Image.open(os.path.join(ROOT, img + '.jpg')).convert('RGB')
    half = max(r * 1.8, 4.8) / 100 * im.width
    cx, cy = x / 100 * im.width, y / 100 * im.height
    box = [cx - half, cy - half, cx + half, cy + half]
    if box[0] < 0: box[0], box[2] = 0, box[2] - box[0]
    if box[1] < 0: box[1], box[3] = 0, box[3] - box[1]
    if box[2] > im.width: box[0], box[2] = box[0] - (box[2] - im.width), im.width
    if box[3] > im.height: box[1], box[3] = box[1] - (box[3] - im.height), im.height
    c = im.crop(tuple(int(v) for v in box)).resize((size, size), Image.LANCZOS)
    b = io.BytesIO(); c.save(b, 'JPEG', quality=80)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()


PH_CSS = '''
.stage{position:relative;line-height:0;border-radius:12px;overflow:hidden;border:1px solid var(--line);cursor:crosshair;touch-action:manipulation;user-select:none}
.stage img{width:100%;height:auto;display:block}
.mk{position:absolute;transform:translate(-50%,-50%);border-radius:50%;pointer-events:none}
.mk.found{border:3px solid #ffd34d;box-shadow:0 0 0 2px #000a,0 0 14px #ffd34d;background:#ffd34d22}
.mk.bonus{border:3px solid #fff;box-shadow:0 0 0 2px #000a,0 0 12px #fff}
.mk.miss{width:22px;height:22px;border:2px solid #fff;background:#0007;animation:fade .8s forwards}
@keyframes fade{to{opacity:0;transform:translate(-50%,-50%) scale(1.8)}}
.cell{position:absolute;background:#ffd34d38;border:2px solid #ffd34d;pointer-events:none;animation:pulse 1.4s ease-in-out infinite}
@keyframes pulse{50%{background:#ffd34d12}}
.layout{display:grid;grid-template-columns:minmax(0,1fr) 340px;gap:14px;align-items:start}
@media(max-width:900px){.layout{grid-template-columns:minmax(0,1fr)}}
.list{display:grid;gap:8px;margin-top:8px}
.card{display:grid;grid-template-columns:76px 1fr;gap:10px;align-items:center;border:2px solid var(--line);border-radius:12px;padding:6px;background:var(--panel)}
.card img{width:76px;height:76px;border-radius:8px;object-fit:cover;display:block;border:1px solid var(--line)}
.card b{font-family:var(--font-head);font-size:1.02rem;display:block}
.card span{font-size:.84rem;color:var(--muted);display:block;line-height:1.35}
.card.done{border-color:var(--good);background:var(--soft)}.card.done img{opacity:.55}.card.done b::after{content:" \\2713";color:var(--good)}
.card .hb{margin-top:5px;font-size:.8rem;padding:4px 9px}
.card.opt{border-style:dashed}
.bar{height:10px;border-radius:99px;background:var(--soft);overflow:hidden;margin:8px 0}.bar i{display:block;height:100%;background:var(--good);width:0;transition:width .3s}
.toast{min-height:1.5em;font-weight:700}
.win{background:var(--soft);border:2px solid var(--good);border-radius:12px;padding:10px 14px;font-weight:700;margin-top:10px}
'''
PH_BODY = '''
<div class="wrap">
<p class="eyebrow">Find it!</p><h1>Hidden Objects</h1>
<p class="lede">Look closely at the picture. When you spot something from the list, tap it. The pictures in the list are cut from the scene, so you know exactly what to look for.</p>
<div class="tabs" role="tablist" id="tabs"></div>
<div class="layout"><div>
 <div class="panel" style="margin-bottom:12px"><p class="eyebrow" id="house"></p><p id="why" style="margin:0"></p></div>
 <div class="stage" id="stage"></div><p class="toast" id="toast" aria-live="polite"></p>
</div>
<div><div class="panel"><h2>Find these</h2><div class="bar"><i id="bar"></i></div><div class="list" id="list"></div>
 <div id="win" class="win" hidden></div>
 <div id="optwrap" hidden><h3 style="margin-top:16px">Extras to spot (optional)</h3><p class="small muted" style="margin:2px 0 0">Not needed, but sharp eyes get a prize.</p><div class="list" id="opt"></div></div></div>
 <p class="small muted" style="margin-top:10px"><label><input type="checkbox" id="hu"> Hints unlocked (DM ticks this after a successful roll)</label></p></div></div></div>
'''
PH_JS = '''
const SC=__SC__;const IM=__IM__;const TH=__TH__;let cur=0;const KEY='s3-hop-v1';let S={},HU=false;
try{S=JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){}
function save(){try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}}
function st(id){return S[id]||(S[id]={found:{},bonus:{},hint:{}})}
const $=id=>document.getElementById(id);
const REG=['top left','top','top right','left','middle','right','bottom left','bottom','bottom right'];
function cellOf(it){return Math.min(2,Math.floor(it.y/33.34))*3+Math.min(2,Math.floor(it.x/33.34))}
function tabs(){$('tabs').innerHTML=SC.map((s,i)=>'<button class="tab" role="tab" aria-selected="'+(i===cur)+'" data-i="'+i+'">'+s.tab+'<small>'+s.house+'</small></button>').join('');
 document.querySelectorAll('.tab').forEach(b=>b.onclick=()=>{cur=+b.dataset.i;$('toast').textContent='';render()})}
function card(it,done,opt,t){const hl=(t.hint[it.id]||0);
 return '<div class="card'+(done?' done':'')+(opt?' opt':'')+'"><img alt="" src="'+TH[it.id]+'"><div><b>'+it.name+'</b><span>'+(done?it.foundp:it.what)+'</span>'
  +(!done&&!opt&&hl>=1?'<span><b style="display:inline;font-size:.84rem">Hint:</b> '+(hl>=1?'look '+REG[cellOf(it)]+'.':'')+(hl>=2?' '+it.nudge:'')+'</span>':'')
  +(!done&&!opt&&HU&&hl<2?'<button class="btn hb" data-id="'+it.id+'">'+(hl?'Another hint':'Hint')+'</button>':'')+'</div></div>'}
function render(){tabs();const s=SC[cur],t=st(s.id);$('house').textContent=s.house;$('why').textContent=s.why;
 let h='<img alt="'+s.tab+'" src="'+IM[s.id]+'" draggable="false">';
 s.items.forEach(it=>{if(t.found[it.id])h+='<div class="mk found" style="left:'+it.x+'%;top:'+it.y+'%;width:'+(it.r*2)+'%;aspect-ratio:1"></div>';
  else if((t.hint[it.id]||0)>=1){const c=cellOf(it);h+='<div class="cell" style="left:'+(c%3)*33.333+'%;top:'+Math.floor(c/3)*33.333+'%;width:33.333%;height:33.333%"></div>'}});
 s.bonus.forEach(b=>{if(t.bonus[b.id])h+='<div class="mk bonus" style="left:'+b.x+'%;top:'+b.y+'%;width:'+(b.r*2)+'%;aspect-ratio:1"></div>'});
 $('stage').innerHTML=h;let n=0;
 $('list').innerHTML=s.items.map(it=>{const d=!!t.found[it.id];if(d)n++;return card(it,d,false,t)}).join('');
 $('bar').style.width=(n/s.items.length*100)+'%';
 $('win').hidden=n<s.items.length;$('win').textContent=s.done;
 $('optwrap').hidden=!s.bonus.length;$('opt').innerHTML=s.bonus.map(b=>card(b,!!t.bonus[b.id],true,t)).join('');
 document.querySelectorAll('.hb').forEach(b=>b.onclick=()=>{t.hint[b.dataset.id]=Math.min(2,(t.hint[b.dataset.id]||0)+1);save();render()});
 $('stage').onpointerdown=click}
function click(e){const s=SC[cur],t=st(s.id),r=$('stage').getBoundingClientRect();
 const px=(e.clientX-r.left)/r.width*100,py=(e.clientY-r.top)/r.height*100,ar=r.height/r.width;
 const it=s.items.find(i=>!t.found[i.id]&&Math.hypot(px-i.x,(py-i.y)*ar)<=i.r);
 if(it){t.found[it.id]=1;save();$('toast').textContent='You found the '+it.name.toLowerCase()+'!';render();return}
 const b=s.bonus.find(i=>!t.bonus[i.id]&&Math.hypot(px-i.x,(py-i.y)*ar)<=i.r);
 if(b){t.bonus[b.id]=1;save();$('toast').textContent='Bonus! You spotted the '+b.name.toLowerCase()+'.';render();return}
 const m=document.createElement('div');m.className='mk miss';m.style.left=px+'%';m.style.top=py+'%';$('stage').appendChild(m);setTimeout(()=>m.remove(),900);
 $('toast').textContent='Not there. Keep looking.'}
$('hu').onchange=e=>{HU=e.target.checked;render()};
render();
'''

PW_CSS = '''
.layout{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:14px;align-items:start}
@media(max-width:860px){.layout{grid-template-columns:minmax(0,1fr)}}
.door{border-radius:12px;overflow:hidden;border:1px solid var(--line);line-height:0}.door img{width:100%;height:auto;display:block}
.riddle{white-space:pre-line;font:italic 1.2rem/1.45 var(--font-head);text-align:center;padding:12px 16px;background:var(--soft);border-radius:10px;margin:12px 0}
:root{--wg:#3f9b5a;--wy:#e3b92b;--wx:#8d979a}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--wg:#3f9b5a;--wy:#c9a024;--wx:#4a5457}}
:root[data-theme="dark"]{--wg:#3f9b5a;--wy:#c9a024;--wx:#4a5457}
.board{display:grid;gap:6px;justify-content:center;margin:6px 0 10px}
.line{display:grid;grid-template-columns:repeat(5,minmax(0,58px));gap:6px;justify-content:center}
.t{aspect-ratio:1;border:2px solid var(--line);border-radius:8px;display:grid;place-items:center;font:700 1.7rem var(--font-head);background:var(--panel);text-transform:uppercase}
.t.cur{border-color:var(--accent)}
.t.g{background:var(--wg);border-color:var(--wg);color:#fff}.t.y{background:var(--wy);border-color:var(--wy);color:#1f1700}.t.x{background:var(--wx);border-color:var(--wx);color:#fff;opacity:.5}
.kbr{display:flex;gap:4px;justify-content:center;margin:4px 0}
.k{min-width:30px;height:44px;flex:1;max-width:40px;border-radius:6px;display:grid;place-items:center;font:700 .95rem var(--font-body);border:1px solid var(--line);background:var(--panel);color:var(--ink);cursor:pointer;padding:0}
.k.wide{max-width:64px;font-size:.75rem}
.k.g{background:var(--wg);color:#fff;border-color:var(--wg)}.k.y{background:var(--wy);color:#1f1700;border-color:var(--wy)}.k.x{background:var(--wx);color:#fff;border-color:var(--wx);opacity:.4}
.leg{display:flex;gap:12px;flex-wrap:wrap;font-size:.85rem;color:var(--muted);justify-content:center;margin-top:8px}.leg i{display:inline-block;width:14px;height:14px;border-radius:4px;vertical-align:-2px;margin-right:4px}
.msg{text-align:center;font-weight:700;min-height:1.5em}
.win{background:var(--soft);border:2px solid var(--wg);border-radius:12px;padding:10px 14px;font-weight:700;text-align:center;margin:8px 0}
'''
PW_BODY = '''
<div class="wrap">
<p class="eyebrow">Crack the lock</p><h1>Word Locks</h1>
<p class="lede">Read the riddle, then guess the five-letter word. You get six tries, and a wrong guess costs you nothing.</p>
<div class="tabs" role="tablist" id="tabs"></div>
<div class="layout"><div><div class="door" id="door"></div><div class="riddle" id="riddle"></div></div>
<div class="panel"><div class="board" id="board"></div><div class="msg" id="msg" aria-live="polite"></div><div id="win" class="win" hidden></div><div id="kb"></div>
<div class="leg"><span><i style="background:var(--wg)"></i>Right letter, right place</span><span><i style="background:var(--wy)"></i>Right letter, wrong place</span><span><i style="background:var(--wx);opacity:.5"></i>Not in the word</span></div>
<hr style="border:0;border-top:1px solid var(--line);margin:14px 0"><div id="hints" class="read" hidden></div>
<p class="small muted"><label><input type="checkbox" id="hu"> Hints unlocked (DM ticks this after a successful roll)</label></p><button class="btn" id="hint" hidden>Show a hint</button></div></div></div>
'''
PW_JS = '''
const L=__L__;const IM=__IM__;let cur=0,HU=false;const KEY='s3-wlp-v1';let S={};try{S=JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){}
const $=id=>document.getElementById(id);function save(){try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}}
function st(id){return S[id]||(S[id]={g:[],h:0,cur:''})}
function score(a,g){const r=Array(5).fill('x'),c={};for(let i=0;i<5;i++){if(g[i]===a[i])r[i]='g';else c[a[i]]=(c[a[i]]||0)+1}
 for(let i=0;i<5;i++){if(r[i]==='g')continue;if(c[g[i]]>0){r[i]='y';c[g[i]]--}}return r}
function tabs(){$('tabs').innerHTML=L.map((s,i)=>'<button class="tab" role="tab" aria-selected="'+(i===cur)+'" data-i="'+i+'">'+s.tab+'<small>'+s.house+'</small></button>').join('');document.querySelectorAll('.tab').forEach(b=>b.onclick=()=>{cur=+b.dataset.i;render()})}
const ROWS=['QWERTYUIOP','ASDFGHJKL','ZXCVBNM'];
function render(){tabs();const s=L[cur],t=st(s.id);$('door').innerHTML='<img alt="'+s.tab+'" src="'+IM[s.id]+'">';$('riddle').textContent=s.riddle;
 const won=t.g.includes(s.answer),over=won||t.g.length>=6;
 let b='';for(let r=0;r<6;r++){const w=t.g[r],sc=w?score(s.answer,w):null,isCur=!w&&r===t.g.length&&!over;b+='<div class="line">';
  for(let i=0;i<5;i++){const ch=w?w[i]:(isCur?(t.cur[i]||''):'');b+='<div class="t '+(sc?sc[i]:(isCur&&i===t.cur.length?'cur':''))+'">'+ch+'</div>'}b+='</div>'}
 $('board').innerHTML=b;
 const km={};t.g.forEach(w=>{const sc=score(s.answer,w);for(let i=0;i<5;i++){const p=km[w[i]],v=sc[i];if(!p||(p==='x'&&v!=='x')||(p==='y'&&v==='g'))km[w[i]]=v}});
 $('kb').innerHTML=ROWS.map((row,ri)=>'<div class="kbr">'+(ri===2?'<button class="k wide" data-k="ENTER">Enter</button>':'')+row.split('').map(c=>'<button class="k '+(km[c]||'')+'" data-k="'+c+'">'+c+'</button>').join('')+(ri===2?'<button class="k wide" data-k="BACK">Del</button>':'')+'</div>').join('');
 document.querySelectorAll('.k').forEach(k=>k.onclick=()=>key(k.dataset.k));
 $('msg').textContent=won?'':(t.g.length>=6?'Out of tries. Ask your DM for a hint and have another go.':'Guess '+(t.g.length+1)+' of 6');
 $('win').hidden=!won;$('win').textContent='Click! The lock opens. The word was '+s.answer+'.';
 $('hint').hidden=!HU||t.h>=2||won;$('hint').textContent=t.h?'Show another hint':'Show a hint';
 $('hints').hidden=t.h<1;$('hints').textContent=s.hints.slice(0,t.h).join('  ')}
function key(k){const s=L[cur],t=st(s.id);if(t.g.includes(s.answer))return;
 if(k==='BACK')t.cur=t.cur.slice(0,-1);
 else if(k==='ENTER'){if(t.cur.length<5){$('msg').textContent='Five letters, please.';return}t.g.push(t.cur);t.cur=''}
 else if(t.cur.length<5)t.cur+=k;
 save();render()}
document.addEventListener('keydown',e=>{if(e.ctrlKey||e.metaKey||e.altKey)return;if(e.key==='Enter')key('ENTER');else if(e.key==='Backspace')key('BACK');else if(/^[a-zA-Z]$/.test(e.key))key(e.key.toUpperCase())});
$('hu').onchange=e=>{HU=e.target.checked;render()};
$('hint').onclick=()=>{const t=st(L[cur].id);if(t.h<2)t.h++;save();render()};
render();
'''


def build_hidden_players():
    sc, th, im = [], {}, {}
    for s in HO_SCENES:
        s = json.loads(json.dumps(s))
        for it in s['items'] + s['bonus']:
            it['what'] = WHAT[it['id']]; it['foundp'] = FOUND[it['id']]
            th[it['id']] = crop(s['img'], it['x'], it['y'], it['r'])
            for k in ('found', 'nudge'):
                it.pop(k, None) if k == 'found' else None
        s['done'] = DONE[s['id']]; s.pop('reward', None); s['bonus'] = s['bonus']
        im[s['id']] = data_uri(s['img'], 1200, 74)
        sc.append(s)
    return page('Hidden Objects Players', PH_CSS, PH_BODY, PH_JS.replace('__SC__', json.dumps(sc)).replace('__IM__', json.dumps(im)).replace('__TH__', json.dumps(th)))


def build_locks_players():
    L = [dict(id=w['id'], tab=w['tab'], house=w['house'], answer=w['answer'], riddle=w['riddle'], hints=w['hints']) for w in WL]
    im = {w['id']: data_uri(w['img'], 1000, 72) for w in WL}
    return page('Word Locks Players', PW_CSS, PW_BODY, PW_JS.replace('__L__', json.dumps(L)).replace('__IM__', json.dumps(im)))


if __name__ == '__main__':
    for n, f in (('hidden-objects-players', build_hidden_players), ('word-locks-players', build_locks_players)):
        open(OUT + n + '.html', 'w').write(f())
        print(n, os.path.getsize(OUT + n + '.html') // 1024, 'KB')
