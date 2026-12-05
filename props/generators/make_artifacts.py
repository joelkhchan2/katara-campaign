"""Builds the Session 3 Claude Artifact pages into props/session-3/artifacts/.
Run from the repo root: python3 -I props/generators/make_artifacts.py
Pages: hidden-objects.html, word-locks.html, whos-fibbing.html, gobbet-pantry.html (companion is built by make_companion.py --artifact)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from artifacts_common import data_uri, page

OUT = 'props/session-3/artifacts/'

# ---------------------------------------------------------------- Hidden Objects
HO_SCENES = [
    dict(id='c1', tab='Hall of Coats', house='Thimble Cottage', img='C1-Thimble-Cottage-Hall-of-Coats',
         why='The carved door has four animals and four empty brass slots. The seamstress built it as a lock. Find the four brass tiles, one for each animal.',
         reward='The tiles click into the slots and the door opens. Map piece A is in the seamstress\'s pattern envelope on the sewing table, with 30 gp in a tea tin.',
         items=[dict(id='fox', name='Fox tile', x=67.2, y=90.4, r=4, nudge='Something brassy is peeking out from under the rug.', found='A brass fox. It fits the fox slot.'),
                dict(id='owl', name='Owl tile', x=21.1, y=9.6, r=4, nudge='Look up where the thread lives.', found='A brass owl, tucked in with the spools.'),
                dict(id='hare', name='Hare tile', x=23.7, y=51.7, r=4, nudge='Somebody left something in a coat pocket.', found='A brass hare, poking out of a purple coat.'),
                dict(id='heron', name='Heron tile', x=70.5, y=46.9, r=4, nudge='Rainy-day gear. Look where the umbrellas stand.', found='A brass heron, in the umbrella stand.')],
         bonus=[dict(id='button', name='Gold button', x=96.3, y=61.2, r=3.2, gp=5, found='A gold button. Worth 5 gp.'),
                dict(id='needles', name='Knitting needles', x=14.6, y=65.4, r=4, gp=10, found='A fine pair of brass-tipped knitting needles, stuck in a ball of yarn. Worth 10 gp.'),
                dict(id='scissors', name='Good scissors', x=85.8, y=21, r=4, gp=0, found='The seamstress\'s good scissors, hanging on a hook. No coin value. (This matters later: the Teaspoon says she took them.)')]),
    dict(id='c2', tab='The Steam Valve', house='Cloud-Moored Teahouse', img='C2-Teahouse-Lounge',
         why='The house is sinking an inch a minute. The spout\'s steam valve has lost six brass fittings, scattered around the lounge. Put them back and the spout will breathe again.',
         reward='The valve is whole. A torn piece of paper a moth stuffed into the spout pops out on a rush of cloud: map piece A. The house rises an inch and the chimes ring.',
         items=[dict(id='wheel', name='Valve wheel', x=17.2, y=71.7, r=4.5, nudge='Somebody sat on a cushion with something round and brassy.', found='A brass wheel, under the big red cushion.'),
                dict(id='gauge', name='Pressure gauge', x=37.8, y=61.8, r=4, nudge='One teacup is holding more than tea.', found='A round pressure gauge, in a teacup.'),
                dict(id='cork', name='Cork stopper', x=53.8, y=61.5, r=4, nudge='The sugar bowl has an extra lump.', found='A cork, hiding in the sugar bowl.'),
                dict(id='ring', name='Washer ring', x=77.1, y=22.2, r=4, nudge='Things that hang with the spoons.', found='A flat brass ring on the spoon hooks.'),
                dict(id='whistle', name='Whistle cap', x=86.7, y=56.2, r=4.5, nudge='Behind a chair, down low.', found='A little domed whistle cap, behind the chair.'),
                dict(id='knob', name='Steam knob', x=28.4, y=27.3, r=4, nudge='A windowsill with a view of the clouds.', found='A brass knob, on the windowsill.')],
         bonus=[dict(id='spoon', name='Silver teaspoon', x=41.1, y=72.9, r=4, gp=5, found='A silver teaspoon on a saucer. Worth 5 gp.'),
                dict(id='lantern', name='Brass lantern', x=69.1, y=62.5, r=6, gp=10, found='A small brass candle lantern, still warm. Worth 10 gp.')]),
    dict(id='c3', tab="Bryan's Wagon", house='Proof for the confrontation', img='C3-Bryans-Wagon',
         why='Bryan says he is only a salesman. If you can find proof, he cannot talk his way out. Six things in his wagon will tell you more.',
         reward='Six proofs in hand. The receipt book lists all five addresses and points the party at the other four houses.',
         items=[dict(id='hat', name='Big hat', x=36, y=41, r=7, nudge='Something with a wide brim, half under a rug.', found='Bryan\'s hat. Inside the lining is a sleeve for antennae. The brim is dusty with grey moth powder.'),
                dict(id='coin', name='Moth coin', x=35.7, y=76.8, r=4, nudge='Something shiny on the red rug at the bottom.', found='A gold coin stamped with a tiny moth. It matches the coins Pocket got from the brick on Wobble Lane.'),
                dict(id='book', name='Leather notebook', x=62.8, y=67.5, r=5, nudge='On the cream cloth, with a clasp.', found='Bryan\'s receipt book. All five addresses, with notes: "inner rooms, two pieces, guarded."'),
                dict(id='tag', name='Moth luggage tag', x=72.9, y=40.7, r=4, nudge='Paper tags hang off every crate. Only one has a stamp on it.', found='A luggage tag stamped with the same tiny moth as the coins. It is tied to a crate of "Listington Properties" goods.'),
                dict(id='vial', name='Little glass bottle', x=16.8, y=78.8, r=3.2, nudge='Down low at the left, corked and small.', found='A corked bottle of grey powder. It matches the dust on the hat brim: moth powder.'),
                dict(id='mothlamp', name='Smoky lantern', x=72.9, y=16.1, r=6, nudge='Something hangs from the post, lit, high on the right.', found='Bryan\'s lantern. The glass is scratched with five tally marks, one for each house, and the smoke stain is grey moth dust.')],
         bonus=[dict(id='amethyst', name='Purple crystals', x=13.2, y=70.7, r=3.4, gp=5, found='A cluster of amethyst crystals. Worth 5 gp. (Bryan\'s loss: spoils from a spy.)'),
                dict(id='spoons', name='Silver spoons', x=28.5, y=65.5, r=6, gp=10, found='A set of silver spoons in a brass dish. Worth 10 gp.'),
                dict(id='astrolabe', name='Brass astrolabe', x=63.4, y=24.7, r=5.5, gp=20, found='A brass astrolabe, a star-finding instrument. Worth 20 gp.'),
                dict(id='candles', name='Brass candlesticks', x=55, y=40, r=3.5, gp=10, found='A pair of brass candlesticks. Worth 10 gp.'),
                dict(id='bunny', name='Little rabbit statue', x=59.6, y=46.1, r=3, gp=5, found='A little glazed rabbit statue. Worth 5 gp.')]),
]

HO_CSS = '''
.stage{position:relative;line-height:0;border-radius:12px;overflow:hidden;border:1px solid var(--line);cursor:crosshair;touch-action:manipulation;user-select:none}
.stage img{width:100%;height:auto;display:block}
.mk{position:absolute;transform:translate(-50%,-50%);border-radius:50%;pointer-events:none}
.mk.found{border:3px solid #ffd34d;box-shadow:0 0 0 2px #000a,0 0 14px #ffd34d;background:#ffd34d22}
.mk.rev{border:3px dashed #7fe7ff;box-shadow:0 0 0 2px #000a,0 0 14px #7fe7ff;background:#7fe7ff22}
.mk.bonus{border:2px solid #ffffff;box-shadow:0 0 0 2px #000a}
.mk.key{border:2px dotted #ff6b6b;box-shadow:0 0 0 1px #000a}
.mk.miss{width:22px;height:22px;border:2px solid #fff;background:#0007;animation:fade .8s forwards}
@keyframes fade{to{opacity:0;transform:translate(-50%,-50%) scale(1.8)}}
.cell{position:absolute;background:#ffd34d38;border:2px solid #ffd34d;pointer-events:none;animation:pulse 1.4s ease-in-out infinite}
@keyframes pulse{50%{background:#ffd34d12}}
.layout{display:grid;grid-template-columns:minmax(0,1fr) 330px;gap:14px;align-items:start}
@media(max-width:900px){.layout{grid-template-columns:minmax(0,1fr)}}
.item{border-top:1px solid var(--line);padding:9px 0}
.item:first-of-type{border-top:0}
.item .nm{font-weight:600;display:flex;gap:8px;align-items:center}
.box{width:20px;height:20px;border:2px solid var(--accent);border-radius:5px;display:inline-block;flex:none}
.item.done .box{background:var(--accent)}
.item.done .nm span{text-decoration:line-through;color:var(--muted)}
.item .hint{font-size:.85rem;color:var(--muted);margin:4px 0 0 28px}
.item .btns{margin:6px 0 0 28px}
.bar{height:8px;border-radius:99px;background:var(--soft);overflow:hidden;margin:8px 0}.bar i{display:block;height:100%;background:var(--accent);width:0;transition:width .3s}
.toast{min-height:1.4em;font-weight:600}
'''

HO_BODY = '''
<div class="wrap">
<p class="eyebrow">Session 3 puzzle</p><h1>Hidden Objects</h1>
<p class="lede">Tap or click the picture where you think an item is. Players search by eye. After a passing Investigation or Perception check, the DM taps a hint button to give a region, a nudge, or the answer.</p>
<div class="tabs" role="tablist" id="tabs"></div>
<div class="layout"><div>
 <div class="panel" style="margin-bottom:12px"><p class="eyebrow" id="house"></p><p id="why" style="margin:0"></p></div>
 <div class="stage" id="stage"></div>
 <p class="toast" id="toast" aria-live="polite"></p>
</div>
<div>
 <div class="panel"><h2 id="lh">Find these</h2><div class="bar"><i id="bar"></i></div><div id="list"></div><div id="bonuslist" class="small muted" style="margin-top:8px"></div></div>
 <div class="panel" style="margin-top:12px"><h3>DM tools</h3>
  <div class="row" style="margin-top:8px"><button class="btn" id="keybtn">Show answer key</button><button class="btn warn" id="reset">Reset scene</button></div>
  <div id="reward" class="dm" hidden><b class="l">DM only: reward</b><span id="rewardtxt"></span></div>
  <p class="small muted" style="margin-top:8px">Hint ladder: Region highlights one ninth of the picture. Nudge says it in words. Show marks the item.</p>
 </div>
</div></div></div>
'''

HO_JS = '''
const SCENES=%s;
const IMGS=%s;
let cur=0,key=false;
const KEY='s3-ho-v1';
let S={};try{S=JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){}
function save(){try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}}
function st(id){return S[id]||(S[id]={found:{},rev:{},hint:{},bonus:{}})}
const $=id=>document.getElementById(id);
const REG=['top left','top','top right','left','middle','right','bottom left','bottom','bottom right'];
function cellOf(it){const c=Math.min(2,Math.floor(it.x/33.34)),r=Math.min(2,Math.floor(it.y/33.34));return r*3+c}
function tabs(){$('tabs').innerHTML=SCENES.map((s,i)=>'<button class="tab" role="tab" aria-selected="'+(i===cur)+'" data-i="'+i+'">'+s.tab+'<small>'+s.house+'</small></button>').join('');
 document.querySelectorAll('.tab').forEach(b=>b.onclick=()=>{cur=+b.dataset.i;render()})}
function render(){tabs();const s=SCENES[cur],t=st(s.id);
 $('house').textContent=s.house;$('why').textContent=s.why;
 let h='<img alt="'+s.tab+'" src="'+IMGS[s.id]+'" draggable="false">';
 s.items.forEach((it,i)=>{if(t.found[it.id]||t.rev[it.id])h+='<div class="mk '+(t.found[it.id]?'found':'rev')+'" style="left:'+it.x+'%%;top:'+it.y+'%%;width:'+(it.r*2)+'%%;aspect-ratio:1"></div>';
  else if(key)h+='<div class="mk key" style="left:'+it.x+'%%;top:'+it.y+'%%;width:'+(it.r*2)+'%%;aspect-ratio:1"></div>';
  if(t.hint[it.id]>=1&&!t.found[it.id]&&!t.rev[it.id]){const c=cellOf(it);h+='<div class="cell" style="left:'+(c%%3)*33.333+'%%;top:'+Math.floor(c/3)*33.333+'%%;width:33.333%%;height:33.333%%"></div>'}});
 s.bonus.forEach(b=>{if(t.bonus[b.id])h+='<div class="mk bonus" style="left:'+b.x+'%%;top:'+b.y+'%%;width:'+(b.r*2)+'%%;aspect-ratio:1"></div>'});
 $('stage').innerHTML=h;
 let L='',n=0;
 s.items.forEach(it=>{const d=t.found[it.id]||t.rev[it.id];if(d)n++;const hl=t.hint[it.id]||0;
  L+='<div class="item'+(d?' done':'')+'"><div class="nm"><i class="box"></i><span>'+it.name+'</span></div>'
   +(d?'<div class="hint">'+it.found+'</div>':(hl>=1?'<div class="hint">'+(hl>=1?'Region: '+REG[cellOf(it)]+'.':'')+(hl>=2?' '+it.nudge:'')+'</div>':'')
   +'<div class="btns row"><button class="btn" data-h="1" data-id="'+it.id+'">Region</button><button class="btn" data-h="2" data-id="'+it.id+'">Nudge</button><button class="btn" data-h="3" data-id="'+it.id+'">Show</button></div>')+'</div>'});
 $('list').innerHTML=L;
 $('bar').style.width=(n/s.items.length*100)+'%%';
 const bf=s.bonus.filter(b=>t.bonus[b.id]);
 $('bonuslist').innerHTML=s.bonus.length?('Bonus finds (not on the list): '+bf.length+' of '+s.bonus.length+(bf.length?'<br>'+bf.map(b=>b.name+': '+b.found).join('<br>'):'')):'';
 $('reward').hidden=n<s.items.length;$('rewardtxt').textContent=s.reward;
 $('keybtn').textContent=key?'Hide answer key':'Show answer key';
 document.querySelectorAll('[data-h]').forEach(b=>b.onclick=()=>hint(b.dataset.id,+b.dataset.h));
 $('stage').onpointerdown=click}
function hint(id,lvl){const t=st(SCENES[cur].id);if(lvl===3){t.rev[id]=1;t.hint[id]=3}else t.hint[id]=Math.max(t.hint[id]||0,lvl);save();render()}
function click(e){const s=SCENES[cur],t=st(s.id),r=$('stage').getBoundingClientRect();
 const px=(e.clientX-r.left)/r.width*100,py=(e.clientY-r.top)/r.height*100,ar=r.height/r.width;
 const hit=a=>a.find(it=>!(t.found&&t.found[it.id])&&Math.hypot(px-it.x,(py-it.y)*ar)<=it.r);
 const it=s.items.find(i=>!t.found[i.id]&&!t.rev[i.id]&&Math.hypot(px-i.x,(py-i.y)*ar)<=i.r);
 if(it){t.found[it.id]=1;save();$('toast').textContent='Found: '+it.name+'.';render();return}
 const b=s.bonus.find(i=>!t.bonus[i.id]&&Math.hypot(px-i.x,(py-i.y)*ar)<=i.r);
 if(b){t.bonus[b.id]=1;save();$('toast').textContent='A bonus find: '+b.name+'.';render();return}
 const m=document.createElement('div');m.className='mk miss';m.style.left=px+'%%';m.style.top=py+'%%';$('stage').appendChild(m);setTimeout(()=>m.remove(),900);
 $('toast').textContent='Not there. Keep looking.'}
$('keybtn').onclick=()=>{key=!key;render()};
$('reset').onclick=()=>{S[SCENES[cur].id]={found:{},rev:{},hint:{},bonus:{}};save();$('toast').textContent='';render()};
render();
'''


def build_hidden():
    imgs = {s['id']: data_uri(s['img'], 1200, 74) for s in HO_SCENES}
    return page('Hidden Objects', HO_CSS, HO_BODY, HO_JS % (json.dumps(HO_SCENES), json.dumps(imgs)))


# ---------------------------------------------------------------- Word Locks
WL = [
    dict(id='gate', tab='The Gate Lock', house='Lantern House', img='D1-The-Gate-Lock', answer='FLAME',
         riddle='I am fed at dusk and starve at dawn.\nI climb the wall but have no feet.\nGive me water and I am gone.',
         hints=['What does a lighthouse keeper tend all night?', 'It starts with F.'],
         reward='The gate swings open. A tin box in the gatehouse holds map piece A and 20 gp.'),
    dict(id='trunk', tab='The Trunk Door', house='Old Gnarl Treehouse', img='D2-The-Trunk-Door', answer='GLADE',
         riddle='Where the trees step back and the sun comes in,\ndeer step out to feed.\nWhat is this place?',
         hints=['A clearing in the forest.', 'It starts with G.'],
         reward='In a hollow knot beside the door, an acorn-cap pouch holds map piece A and 20 gp.'),
    dict(id='cabin', tab='The Cabin Lock', house='Stranded Galleon', img='D3-The-Cabin-Lock', answer='RUNES',
         riddle='What the shipwright cut to keep the sea honest.',
         hints=['What are the marks the dwarves carve called?', 'It starts with R.'],
         reward='The door opens. The chart chest holds map piece A and 20 gp. The captain\'s coat and unfinished letter are here too. Dormir can read the dwarven runes.'),
]

WL_CSS = '''
.layout{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:14px;align-items:start}
@media(max-width:860px){.layout{grid-template-columns:minmax(0,1fr)}}
.door{border-radius:12px;overflow:hidden;border:1px solid var(--line);line-height:0}.door img{width:100%;height:auto;display:block}
.riddle{white-space:pre-line;font:italic 1.15rem/1.45 var(--font-head);text-align:center;padding:12px 16px;background:var(--soft);border-radius:10px;margin:12px 0}
.board{display:grid;gap:6px;justify-content:center;margin:10px 0}
.line{display:grid;grid-template-columns:repeat(5,minmax(0,56px));gap:6px;justify-content:center}
.t{aspect-ratio:1;border:2px solid var(--line);border-radius:8px;display:grid;place-items:center;font:700 1.6rem var(--font-head);background:var(--panel);text-transform:uppercase}
.t.g{background:var(--gold);border-color:var(--gold);color:#241a00}.t.s{background:var(--silver);border-color:var(--silver);color:#141a1d}.t.d{background:var(--charcoal);border-color:var(--charcoal);color:#fff}
.guess{display:flex;gap:8px;justify-content:center;margin:8px 0}
.guess input{width:9.5em;padding:9px 12px;border:2px solid var(--line);border-radius:8px;background:var(--panel);color:var(--ink);font:700 1.2rem var(--font-head);letter-spacing:.3em;text-transform:uppercase;text-align:center}
.kb{display:flex;flex-wrap:wrap;gap:4px;justify-content:center;margin:8px 0}
.k{width:30px;height:34px;border-radius:6px;display:grid;place-items:center;font:700 .85rem var(--font-body);border:1px solid var(--line);background:var(--panel)}
.k.g{background:var(--gold);color:#241a00;border-color:var(--gold)}.k.s{background:var(--silver);color:#141a1d;border-color:var(--silver)}.k.d{background:var(--charcoal);color:#fff;border-color:var(--charcoal);opacity:.7}
.leg{display:flex;gap:12px;flex-wrap:wrap;font-size:.82rem;color:var(--muted);justify-content:center}.leg i{display:inline-block;width:14px;height:14px;border-radius:4px;vertical-align:-2px;margin-right:4px}
.msg{text-align:center;font-weight:600;min-height:1.5em}
'''

WL_BODY = '''
<div class="wrap">
<p class="eyebrow">Session 3 puzzle</p><h1>Word Locks</h1>
<p class="lede">Five letters, six guesses. Gold means the right letter in the right place. Silver means the right letter in the wrong place. Dark means it is not in the word. No penalty for a miss.</p>
<div class="tabs" role="tablist" id="tabs"></div>
<div class="layout"><div><div class="door" id="door"></div><div class="riddle" id="riddle"></div></div>
<div class="panel"><div class="board" id="board"></div><div class="guess"><input id="g" maxlength="5" autocomplete="off" autocapitalize="characters" spellcheck="false" aria-label="Your five-letter guess" placeholder="GUESS"><button class="btn primary" id="go">Try it</button></div>
<div class="msg" id="msg" aria-live="polite"></div><div class="kb" id="kb"></div>
<div class="leg"><span><i style="background:var(--gold)"></i>Right place</span><span><i style="background:var(--silver)"></i>Wrong place</span><span><i style="background:var(--charcoal)"></i>Not in word</span></div>
<hr style="border:0;border-top:1px solid var(--line);margin:14px 0">
<h3>DM tools</h3><p class="small muted">Hints are due after guess 3 and guess 5, or any time a player passes an Insight or Investigation check.</p>
<div class="row"><button class="btn" id="hint">Give next hint</button><button class="btn" id="ans">Show answer</button><button class="btn warn" id="reset">Reset lock</button></div>
<div id="hints" class="dm" hidden><b class="l">Hints given</b><div id="hl"></div></div><div id="rew" class="dm" hidden><b class="l">DM only: reward</b><span id="rt"></span></div></div></div></div>
'''

WL_JS = '''
const L=%s;const IM=%s;let cur=0;const KEY='s3-wl-v1';let S={};try{S=JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){}
const $=id=>document.getElementById(id);function save(){try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}}
function st(id){return S[id]||(S[id]={g:[],h:0,show:false})}
function score(a,g){const r=Array(5).fill('d'),c={};for(let i=0;i<5;i++){if(g[i]===a[i])r[i]='g';else c[a[i]]=(c[a[i]]||0)+1}
 for(let i=0;i<5;i++){if(r[i]==='g')continue;if(c[g[i]]>0){r[i]='s';c[g[i]]--}}return r}
function tabs(){$('tabs').innerHTML=L.map((s,i)=>'<button class="tab" role="tab" aria-selected="'+(i===cur)+'" data-i="'+i+'">'+s.tab+'<small>'+s.house+'</small></button>').join('');document.querySelectorAll('.tab').forEach(b=>b.onclick=()=>{cur=+b.dataset.i;render()})}
function render(){tabs();const s=L[cur],t=st(s.id);$('door').innerHTML='<img alt="'+s.tab+'" src="'+IM[s.id]+'">';$('riddle').textContent=s.riddle;
 const won=t.g.some(x=>x===s.answer),over=won||t.g.length>=6&&!won;
 let b='';for(let r=0;r<6;r++){const w=t.g[r];const sc=w?score(s.answer,w):null;b+='<div class="line">';for(let i=0;i<5;i++)b+='<div class="t '+(sc?sc[i]:'')+'">'+(w?w[i]:'')+'</div>';b+='</div>'}$('board').innerHTML=b;
 const km={};t.g.forEach(w=>{const sc=score(s.answer,w);for(let i=0;i<5;i++){const p=km[w[i]],v=sc[i];if(!p||(p==='d'&&v!=='d')||(p==='s'&&v==='g'))km[w[i]]=v}});
 $('kb').innerHTML='ABCDEFGHIJKLMNOPQRSTUVWXYZ'.split('').map(c=>'<span class="k '+(km[c]||'')+'">'+c+'</span>').join('');
 $('msg').textContent=won?'The lock opens: '+s.answer+'.':(t.g.length>=6?'Out of guesses. The answer is '+s.answer+'. Say it plainly, or let them keep going.':(t.g.length>=3&&t.h<1?'A hint is due.':(t.g.length>=5&&t.h<2?'The second hint is due.':'')));
 $('g').disabled=won;$('go').disabled=won;
 const due=(t.g.length>=3?1:0)+(t.g.length>=5?1:0);
 $('hint').textContent='Give next hint ('+t.h+' of 2)'+(due>t.h?' (due)':'');$('hint').disabled=t.h>=2;
 $('hints').hidden=t.h<1&&!t.show;$('hl').innerHTML=s.hints.slice(0,t.h).map((h,i)=>'<p style="margin:2px 0"><b>Hint '+(i+1)+':</b> '+h+'</p>').join('')+(t.show?'<p style="margin:2px 0"><b>Answer:</b> '+s.answer+'</p>':'');
 $('rew').hidden=!won;$('rt').textContent=s.reward}
function go(){const s=L[cur],t=st(s.id),w=$('g').value.toUpperCase().replace(/[^A-Z]/g,'');
 if(w.length!==5){$('msg').textContent='Five letters, please.';return}if(t.g.length>=6)return;t.g.push(w);$('g').value='';save();render()}
$('go').onclick=go;$('g').onkeydown=e=>{if(e.key==='Enter')go()};
$('hint').onclick=()=>{const t=st(L[cur].id);if(t.h<2)t.h++;save();render()};
$('ans').onclick=()=>{const t=st(L[cur].id);t.show=!t.show;save();render()};
$('reset').onclick=()=>{S[L[cur].id]={g:[],h:0,show:false};save();render()};
render();
'''


def build_locks():
    imgs = {s['id']: data_uri(s['img'], 1000, 72) for s in WL}
    return page('Word Locks', WL_CSS, WL_BODY, WL_JS % (json.dumps(WL), json.dumps(imgs)))


# ---------------------------------------------------------------- Who's Fibbing
FIB = [
    dict(id='spoons', tab='The Teaspoon Brigade', house='Thimble Cottage', intro='Three spoons hover over a laid tea table. Each says two things. Exactly one of the six is false.',
         groups=[dict(who='The Teaspoon', says=[dict(t='"Madam left on a Tuesday."', ok=True, ev='The calendar by the hall door is crossed out up to a Tuesday.'),
                                                dict(t='"She took her good scissors with her."', ok=False, ev='The good scissors hang on the hook in the Hall of Coats.')]),
                 dict(who='The Dessert Spoon', says=[dict(t='"The letters on the hall table are all for her."', ok=True, ev='Every envelope is addressed to the seamstress.'),
                                                     dict(t='"The smithy got too loud, so she left."', ok=True, ev='Soot on the walls and a loud old forge. The smithy really is loud.')]),
                 dict(who='The Ladle', says=[dict(t='"Nobody has come to tea in a month."', ok=True, ev='Dust on the cups and a stale loaf.'),
                                             dict(t='"She always locks the pantry."', ok=True, ev='The pantry has a heavy lock.')])],
         hints=['Compare what a spoon says to something you actually saw in the hall.', 'One statement is about an object. Where did you see that object?'],
         confession='The Teaspoon wobbles. "A man in a big hat gave me a sugar cube. He said to tell everyone she took her scissors and moved to the country. He never came past the hall. She ran out the back, sneezing dust." The spoons now answer questions freely.'),
    dict(id='bryan', tab='Bryan at the gate', house='After the finale', intro='Bryan arrives to congratulate you and asks for "the paperwork". He makes three claims. Exactly one is false.',
         groups=[dict(who='Bryan Listington', says=[dict(t='"I never set foot inside any of those houses."', ok=False, ev='The receipt book lists inner rooms. His boots have moth dust. The parrots and the Teaspoon both quote him.'),
                                                    dict(t='"The harbor office gave me the keys."', ok=True, ev='They are real harbor-office keys on a tagged ring.'),
                                                    dict(t='"I have never met the owners."', ok=True, ev='He made the owners up. This is the lie the slips told. It is true that he never met them.')])],
         hints=['Which claim do the parrots and the Teaspoon contradict?', 'Look at the receipt book and his boots.'],
         confession='Bryan sweats and fiddles with the hat. "Fine. Fine. A client pays, I do not ask what for. A winged one, never signs a name. You can have the book. Please do not tell the client." (Unmask, chase or fight: see the Bryan section.)'),
]

FB_CSS = '''
.layout{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,.8fr);gap:14px;align-items:start}
@media(max-width:860px){.layout{grid-template-columns:minmax(0,1fr)}}
.who{font-size:.74rem;letter-spacing:.12em;text-transform:uppercase;color:var(--brass);font-weight:700;margin:14px 0 6px}
.say{display:flex;gap:12px;width:100%;text-align:left;align-items:flex-start;border:2px solid var(--line);background:var(--panel);color:var(--ink);padding:12px 14px;border-radius:10px;margin:6px 0;cursor:pointer;font:italic 1.05rem/1.4 var(--font-head)}
.say:hover{border-color:var(--accent)}
.say .c{width:22px;height:22px;border-radius:50%;border:2px solid var(--accent);flex:none;margin-top:3px}
.say.true{border-color:var(--good);background:var(--soft)}.say.true .c{background:var(--good);border-color:var(--good)}
.say.false{border-color:var(--warn);background:var(--soft)}.say.false .c{background:var(--warn);border-color:var(--warn)}
.say .ev{display:block;font:normal .85rem/1.4 var(--font-body);color:var(--muted);margin-top:4px}
'''

FB_BODY = '''
<div class="wrap"><p class="eyebrow">Session 3 puzzle</p><h1>Who's Fibbing</h1>
<p class="lede">Each speaker says things. Exactly one statement is false. Players tap the one they think is a fib. The page tells them if it checks out.</p>
<div class="tabs" role="tablist" id="tabs"></div>
<div class="layout"><div class="panel"><p id="intro" style="margin:0"></p><div id="stm"></div></div>
<div><div class="panel"><h3>Result</h3><p id="res" class="muted">Pick a statement.</p><div id="conf" class="read" hidden></div></div>
<div class="panel" style="margin-top:12px"><h3>DM tools</h3><p class="small muted">After a passing Insight or Investigation check, give a hint. Wrong guesses are free.</p><div class="row"><button class="btn" id="hint">Give next hint</button><button class="btn" id="key">Show answer</button><button class="btn warn" id="reset">Reset</button></div><div id="hh" class="dm" hidden><b class="l">Hints given</b><div id="hl"></div></div></div></div></div></div>
'''

FB_JS = '''
const C=%s;let cur=0;const KEY='s3-fb-v1';let S={};try{S=JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){}
const $=id=>document.getElementById(id);function save(){try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}}
function st(id){return S[id]||(S[id]={tried:{},h:0,key:false,won:false})}
function tabs(){$('tabs').innerHTML=C.map((s,i)=>'<button class="tab" role="tab" aria-selected="'+(i===cur)+'" data-i="'+i+'">'+s.tab+'<small>'+s.house+'</small></button>').join('');document.querySelectorAll('.tab').forEach(b=>b.onclick=()=>{cur=+b.dataset.i;render()})}
function render(){tabs();const c=C[cur],t=st(c.id);$('intro').textContent=c.intro;let h='',n=0;
 c.groups.forEach((g,gi)=>{h+='<div class="who">'+g.who+'</div>';g.says.forEach((s,si)=>{const k=gi+'-'+si,tr=t.tried[k];let cl='say';if(tr)cl+=s.ok?' true':' false';else if(t.key&&!s.ok)cl+=' false';
  h+='<button class="'+cl+'" data-k="'+k+'"><i class="c"></i><span>'+s.t+(tr||t.key?'<span class="ev">'+(s.ok?'Checks out. ':'A fib. ')+s.ev+'</span>':'')+'</span></button>'})});
 $('stm').innerHTML=h;document.querySelectorAll('.say').forEach(b=>b.onclick=()=>pick(b.dataset.k));
 $('res').textContent=t.won?'Caught.':(Object.keys(t.tried).length?'Not that one. Try another.':'Pick a statement.');
 $('conf').hidden=!t.won;$('conf').textContent=c.confession;
 $('hint').textContent='Give next hint ('+t.h+' of '+c.hints.length+')';$('hint').disabled=t.h>=c.hints.length;
 $('hh').hidden=t.h<1;$('hl').innerHTML=c.hints.slice(0,t.h).map((x,i)=>'<p style="margin:2px 0"><b>'+(i+1)+'.</b> '+x+'</p>').join('');$('key').textContent=t.key?'Hide answer':'Show answer'}
function pick(k){const c=C[cur],t=st(c.id),[g,s]=k.split('-').map(Number);t.tried[k]=1;if(!c.groups[g].says[s].ok)t.won=true;save();render()}
$('hint').onclick=()=>{const t=st(C[cur].id);t.h++;save();render()};$('key').onclick=()=>{const t=st(C[cur].id);t.key=!t.key;save();render()};
$('reset').onclick=()=>{S[C[cur].id]={tried:{},h:0,key:false,won:false};save();render()};render();
'''


def build_fib():
    return page("Who's Fibbing", FB_CSS, FB_BODY, FB_JS % json.dumps(FIB))


# ---------------------------------------------------------------- Gobbet's Pantry
FORMS = {
    'base': dict(name='Gobbet (hungry)', hp=10, ac=10, spd=20, tag='Base form', acts=['<b>Hungry Pat.</b> Pats its belly and nudges the nearest creature holding food. No damage.']),
    'soup': dict(name='Weak Baby', hp=6, ac=8, spd=10, tag='Weak', acts=['<b>Bonk.</b> +1 to hit, 1 bludgeoning (never more than 1).', '<b>Bonus: Wail.</b> One creature within 10 ft, Wis DC 10. On a fail it cannot take reactions until its next turn.']),
    'pizza': dict(name='Mamma Mia', hp=14, ac=12, spd=20, tag='Medium', acts=['<b>Meatball Toss.</b> Ranged +4, 20/40 ft, 1d6+2 bludgeoning.', '<b>Bonus: Scold.</b> One creature within 30 ft, Wis DC 11. On a fail, disadvantage on its next attack.', '<b>Hint (once, on its first turn):</b> "Eh! Wrong-a food! A door-a wants a KEY. Feed-a me the LIME!" Big, friendly Italian-style accent.']),
    'chicken': dict(name='Chicken', hp=12, ac=11, spd=30, tag='Medium', acts=['<b>Peck Peck.</b> Two attacks, +4, 1d4+2 piercing each.', '<b>Bonus: Cluck Dash.</b> Dash toward the nearest creature. It must chase. It only clucks.']),
    'cheese': dict(name='Mouse', hp=6, ac=13, spd=30, tag='Weak', acts=['<b>Nibble.</b> +3, 1d4 piercing.', '<b>Bonus: Squeak Scramble.</b> Disengage or Hide.', '<b>Tiny Squeeze.</b> Fits through gaps 3 inches wide.']),
    'honey': dict(name='Honey Bear', hp=24, ac=13, spd=25, tag='Strong', acts=['<b>Claw.</b> +5, <b>2d6+2</b> slashing. The target is sticky (speed -10 until the end of its next turn).', '<b>Bonus: Bear Hug.</b> Grab a creature it hit this turn (escape DC 12). A grabbed creature takes 1d6 bludgeoning at the start of the bear’s turn.']),
    'pepper': dict(name='Spark Sneezer', hp=14, ac=11, spd=20, tag='Strong', acts=['<b>Sneeze.</b> 15-ft cone, Dex DC 12. 2d6 fire on a fail, half on a success. It ignites nothing.', '<b>Bonus: Wind-up.</b> The next Sneeze deals 3d6. The wind-up is obvious, so it is dodgeable.']),
    'cake': dict(name='Birthday Bouncer', hp=18, ac=13, spd=25, tag='Medium', acts=['<b>Slam.</b> +5, 1d8+3 bludgeoning.', '<b>Bonus: Pop Confetti.</b> 10-ft burst, Con DC 12 or blinded until the end of its next turn.', '<b>Bouncy.</b> Leaps 20 ft with no run-up.']),
    'pie': dict(name='The Key', hp=1, ac=15, spd=0, tag='The answer', acts=['A Tiny brass key with a lime-green ribbon. An object, immune to all damage, takes no actions. Picking it up is a free object interaction. It fits the round door.']),
}
SNACKS = [('soup', 'Barley Soup', 'Thin, warm and sleepy. It smells like a nap.'), ('pizza', 'Pizza', 'Cheese, sauce, and a great many opinions.'),
          ('chicken', 'Roast Chicken', 'Golden and glossy. It looks like it might run.'), ('cheese', 'Cheese', 'A small wedge, full of holes. Somebody has nibbled the corner.'),
          ('honey', 'Honey', 'A jar of gold, dripping. It will not stay off your fingers.'), ('pepper', 'Hot Pepper', 'One tiny red pepper. A very bad idea.'),
          ('cake', 'Cake', 'Three layers and one candle. It wants a party.'), ('pie', 'Key Lime Pie', 'A pale green pie with a curl of lime rind on top.')]

GB_CSS = '''
.layout{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:14px;align-items:start}
@media(max-width:860px){.layout{grid-template-columns:minmax(0,1fr)}}
.form{border:2px solid var(--accent)}.form.key{border-color:var(--gold);background:var(--soft)}
.big{font:700 1.7rem var(--font-head)}
.stats{display:flex;gap:10px;flex-wrap:wrap;margin:8px 0}.st{background:var(--soft);border-radius:8px;padding:6px 12px;text-align:center}.st b{display:block;font:700 1.3rem var(--font-head)}.st span{font-size:.7rem;letter-spacing:.1em;text-transform:uppercase;color:var(--muted)}
.hpbar{height:12px;background:var(--soft);border-radius:99px;overflow:hidden;margin:6px 0}.hpbar i{display:block;height:100%;background:var(--good);transition:width .25s}
.acts{margin:8px 0 0 18px;padding:0}.acts li{margin:5px 0}
.pill{display:inline-block;font:700 .7rem var(--font-body);letter-spacing:.08em;text-transform:uppercase;padding:2px 8px;border-radius:99px;background:var(--soft);border:1px solid var(--line);color:var(--muted)}
.pill.warn{color:var(--warn);border-color:var(--warn)}.pill.good{color:var(--good);border-color:var(--good)}
.cart{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:10px}
.sn{border:2px solid var(--line);border-radius:12px;background:var(--panel);padding:10px 12px}
.sn b{font:700 1.05rem var(--font-head);display:block}.sn i{display:block;font-size:.85rem;color:var(--muted);margin:3px 0 8px}
.log{max-height:240px;overflow:auto;font-size:.88rem;margin:6px 0 0;padding:0;list-style:none}.log li{padding:4px 0;border-top:1px solid var(--line)}.log li:first-child{border-top:0}
.win{background:var(--gold);color:#241a00;border-radius:10px;padding:10px 14px;font-weight:700;margin:10px 0}
'''

GB_BODY = '''
<div class="wrap"><p class="eyebrow">Session 3 puzzle: Teahouse room 2</p><h1>Gobbet's Pantry</h1>
<p class="lede">Gobbet turns into whatever it eats. Eight snacks sit on Gran's cart. Seven make a funny or grumpy form. Only one turns Gobbet into the key that opens the round door.</p>
<div class="layout"><div>
 <div class="panel form" id="form"></div>
 <div class="panel" style="margin-top:12px"><h3>Round control</h3>
  <div class="row" style="margin-top:8px"><span class="pill" id="rd">Round 0</span><button class="btn primary" id="next">Next round</button><button class="btn" id="lull">Lullaby worked</button><button class="btn" id="rigfail">Rig failed: swipe random</button><button class="btn warn" id="reset">Reset</button></div>
  <p class="small muted" style="margin:8px 0 0">Gobbet swipes a snack every other round (rounds 1, 3, 5). Any change of form restarts the count. Sleeping Gobbet does not swipe.</p>
  <div class="row" style="margin-top:8px"><span class="small">Damage to the current form:</span><button class="btn" data-d="1">-1</button><button class="btn" data-d="3">-3</button><button class="btn" data-d="5">-5</button><button class="btn" data-d="9">-9</button><button class="btn" data-d="-3">+3</button></div></div>
 <div class="panel" style="margin-top:12px"><h3>Log</h3><ul class="log" id="log"></ul></div>
</div>
<div><div class="panel"><h3>Gran's cart</h3><p class="small muted" style="margin:4px 0 10px"><b>Feed it</b>: a creature next to Gobbet uses its action, no roll. <b>Rig it</b>: Sleight of Hand DC 12 within 10 ft of the cart. On a pass, the chosen snack is Gobbet's next swipe.</p><div class="cart" id="cart"></div></div>
<div class="panel" style="margin-top:12px"><h3>How to steer it</h3><ul style="margin:6px 0 0 18px;padding:0"><li><b>Feed It.</b> Adjacent, an action, no roll. It changes form at once.</li><li><b>Rig the Snack.</b> Sleight of Hand DC 12, within 10 ft. A second creature can Help for advantage. A failure means a random d8 snack.</li><li><b>Lullaby.</b> Performance, Persuasion or Animal Handling DC 10 puts the current form to sleep.</li><li><b>Nap Time.</b> At 0 HP Gobbet falls asleep. It never dies.</li></ul>
<div class="dm"><b class="l">Clue ladder</b>1. Lime carvings on the door and a pie tin with lime rind. 2. Gran's sign: "The little door wants a KEY." 3. Match the rind to the carvings (Nature or Investigation DC 10). 4. Mamma Mia's hint. 5. You: "What kind of pie has a door thing in its name?"</div></div></div></div></div>
'''

GB_JS = '''
const F=%s;const SN=%s;const $=id=>document.getElementById(id);
let G={round:0,form:'base',hp:10,asleep:false,next:null,nextSwipe:1,log:[],won:false};
const KEY='s3-gobbet-v1';try{const x=JSON.parse(localStorage.getItem(KEY)||'null');if(x&&x.form)G=x}catch(e){}
function save(){try{localStorage.setItem(KEY,JSON.stringify(G))}catch(e){}}
function log(t){G.log.unshift('R'+G.round+': '+t);G.log=G.log.slice(0,40)}
const ORDER=SN.map(s=>s[0]);
function setForm(id,why){G.form=id;G.hp=F[id].hp;G.asleep=false;G.nextSwipe=G.round+2;G.next=null;if(id==='pie'){G.won=true;log(why+' It becomes the key.')}else log(why+' Now: '+F[id].name+'.')}
function swipe(){const id=G.next||ORDER[Math.floor(Math.random()*8)];const how=G.next?'Rigged swipe':'Random swipe (d8)';setForm(id,how+': '+SN.find(s=>s[0]===id)[1]+'.')}
function nextRound(){if(G.won)return;G.round++;if(G.asleep){log('Asleep. No swipe.');}else if(G.round>=G.nextSwipe)swipe();else log('No swipe. Acts in '+F[G.form].name+'.');save();render()}
function feed(id){if(G.won)return;setForm(id,'Fed: '+SN.find(s=>s[0]===id)[1]+'.');save();render()}
function rig(id){G.next=id;log('Rigged: next swipe is '+SN.find(s=>s[0]===id)[1]+'.');save();render()}
function dmg(n){if(G.won||G.asleep)return;G.hp=Math.min(F[G.form].hp,G.hp-n);if(G.hp<=0){G.hp=0;G.asleep=true;G.form='base';G.hp=F.base.hp;log('Knocked out. Gobbet falls asleep and returns to base form.')}save();render()}
function render(){const f=F[G.form];const el=$('form');el.className='panel form'+(G.form==='pie'?' key':'');
 let h='<div class="row"><span class="pill '+(G.asleep?'warn':(G.won?'good':''))+'">'+(G.won?'Door unlocked':G.asleep?'Asleep':f.tag)+'</span></div><div class="big">'+f.name+'</div>';
 if(G.won)h+='<div class="win">The key forms. Pick it up (a free object interaction) and turn it in the round door. The door swings open. Gobbet pops back, burps, and falls asleep content.</div>';
 h+='<div class="stats"><div class="st"><b>'+f.ac+'</b><span>AC</span></div><div class="st"><b>'+(G.asleep?'0':G.hp)+' / '+f.hp+'</b><span>HP</span></div><div class="st"><b>'+f.spd+'</b><span>Speed</span></div></div>'
 +'<div class="hpbar"><i style="width:'+(f.hp?Math.max(0,G.hp/f.hp*100):0)+'%%"></i></div>';
 h+=G.asleep?'<p>Gobbet is asleep in base form. It does not act or swipe. Feed it to wake it in a new form.</p>':'<ul class="acts">'+f.acts.map(a=>'<li>'+a+'</li>').join('')+'</ul>';
 if(G.next)h+='<p class="small"><span class="pill good">Rigged</span> The next swipe is '+SN.find(s=>s[0]===G.next)[1]+'.</p>';
 el.innerHTML=h;
 $('rd').textContent='Round '+G.round+' (next swipe: round '+G.nextSwipe+')';
 $('cart').innerHTML=SN.map(s=>'<div class="sn"><b>'+s[1]+'</b><i>'+s[2]+'</i><div class="row"><button class="btn primary" data-f="'+s[0]+'">Feed it</button><button class="btn" data-r="'+s[0]+'">Rig: passed</button></div></div>').join('');
 document.querySelectorAll('[data-f]').forEach(b=>b.onclick=()=>feed(b.dataset.f));document.querySelectorAll('[data-r]').forEach(b=>b.onclick=()=>rig(b.dataset.r));
 $('log').innerHTML=G.log.map(l=>'<li>'+l+'</li>').join('')||'<li class="muted">Nothing yet. Press Next round.</li>'}
$('next').onclick=nextRound;
$('lull').onclick=()=>{if(G.won)return;G.asleep=true;G.form='base';G.hp=F.base.hp;log('Lullaby worked. Gobbet falls asleep.');save();render()};
$('rigfail').onclick=()=>{if(G.won)return;G.next=null;log('Rig failed. The next swipe is random.');save();render()};
$('reset').onclick=()=>{G={round:0,form:'base',hp:10,asleep:false,next:null,nextSwipe:1,log:[],won:false};save();render()};
document.querySelectorAll('[data-d]').forEach(b=>b.onclick=()=>dmg(+b.dataset.d));
render();
'''


def build_gobbet():
    return page("Gobbet's Pantry", GB_CSS, GB_BODY, GB_JS % (json.dumps(FORMS), json.dumps(SNACKS)))


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for n, f in [('hidden-objects', build_hidden), ('word-locks', build_locks), ('whos-fibbing', build_fib), ('gobbet-pantry', build_gobbet)]:
        s = f()
        open(OUT + n + '.html', 'w').write(s)
        print(n, len(s) // 1024, 'KB')
