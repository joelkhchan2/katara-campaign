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
 'button': 'A shiny gold button.', 'needles': 'Two long thin sticks with points, used to knit wool into scarves.', 'scissors': 'Sewing scissors.',
 'spoon': 'A small spoon for stirring tea.', 'lantern': 'A little lamp with a handle and a candle inside.', 'amethyst': 'A cluster of purple crystals.', 'spoons': 'A set of matching spoons.', 'astrolabe': 'A round brass instrument with rings, used to find stars.', 'candles': 'Two tall metal holders for candles.', 'bunny': 'A small glazed statue of a rabbit.', 'tag': 'A small paper tag tied on with string, with a tiny stamp on it.', 'vial': 'A small glass bottle with a cork, with powder inside.', 'mothlamp': 'A lamp that hangs from a post. The glass has scratches on it.',
 'wheel': 'A round brass wheel you turn, like a tiny steering wheel.', 'gauge': 'A round dial with a needle. It shows how hard the steam is pushing.',
 'cork': 'A cork. It plugs the neck of a bottle.', 'ring': 'A flat brass ring (called a washer) that seals a pipe joint.',
 'whistle': 'A little domed cap that sits on top of a steam whistle.', 'knob': 'A brass knob you twist to open or close something.',
 'hat': 'A big floppy hat.', 'coin': 'A gold coin with a tiny moth stamped on it.', 'book': 'A leather notebook with a clasp.'}
FOUND = {
 'fox': 'A brass fox. It fits the fox slot.', 'owl': 'A brass owl, tucked in with the spools.', 'hare': 'A brass hare, poking out of a coat pocket.', 'heron': 'A brass heron, in the umbrella stand.',
 'button': 'A gold button.', 'needles': 'A fine pair of brass-tipped knitting needles.', 'scissors': 'Good sewing scissors, hanging on a hook.', 'spoon': 'A silver teaspoon on a saucer.', 'lantern': 'A small brass candle lantern.', 'amethyst': 'A cluster of amethyst crystals.', 'spoons': 'A set of silver spoons in a brass dish.', 'astrolabe': 'A brass astrolabe, a star-finding instrument.', 'candles': 'A pair of brass candlesticks.', 'bunny': 'A little glazed rabbit statue.', 'tag': 'A tag stamped with a tiny moth, the same as the coins.', 'vial': 'A bottle of grey moth powder, like the dust on the hat.', 'mothlamp': 'Bryan\'s lantern, scratched with five tally marks.',
 'wheel': 'A brass wheel, under the big red cushion.', 'gauge': 'A round gauge, in a teacup.', 'cork': 'A cork, hiding in the sugar bowl.',
 'ring': 'A flat brass ring on the spoon hooks.', 'whistle': 'A little domed cap, behind the chair.', 'knob': 'A brass knob, on the windowsill.',
 'hat': 'Bryan\'s hat. The brim is dusty with grey powder, and the lining has a strange sleeve in it.', 'coin': 'A gold coin with a tiny moth stamped on it.', 'book': 'Bryan\'s receipt book, full of addresses.'}
DONE = {'c1': 'All four tiles found. Show your DM.', 'c2': 'All six fittings found. Show your DM.', 'c3': 'All six proofs found. Show your DM.'}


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


BR, BD, DK = '#d9a83c', '#7a5412', '#4a3208'
def _svg(inner): return '<svg viewBox="0 0 64 64" width="76" height="76" role="img" aria-hidden="true">' + inner + '</svg>'
def _tile(fig): return _svg('<rect x="7" y="7" width="50" height="50" rx="6" fill="%s" stroke="%s" stroke-width="3"/>%s' % (BR, BD, fig))
ICONS = {
 'fox': _tile('<path d="M18 17 L27 28 L37 28 L46 17 L46 38 L32 52 L18 38 Z" fill="%s"/><circle cx="26" cy="34" r="2.5" fill="%s"/><circle cx="38" cy="34" r="2.5" fill="%s"/><path d="M29 44 L32 48 L35 44 Z" fill="%s"/>' % (DK, BR, BR, BR)),
 'owl': _tile('<path d="M20 16 L25 24 L39 24 L44 16 L46 40 Q32 54 18 40 Z" fill="%s"/><circle cx="26" cy="31" r="5" fill="%s"/><circle cx="38" cy="31" r="5" fill="%s"/><circle cx="26" cy="31" r="2" fill="%s"/><circle cx="38" cy="31" r="2" fill="%s"/><path d="M29 36 L32 42 L35 36 Z" fill="%s"/>' % (DK, BR, BR, DK, DK, BR)),
 'hare': _tile('<ellipse cx="25" cy="19" rx="4" ry="11" fill="%s"/><ellipse cx="39" cy="19" rx="4" ry="11" fill="%s"/><ellipse cx="32" cy="39" rx="13" ry="12" fill="%s"/><circle cx="27" cy="37" r="2" fill="%s"/><circle cx="37" cy="37" r="2" fill="%s"/><circle cx="32" cy="43" r="2" fill="%s"/>' % (DK, DK, DK, BR, BR, BR)),
 'heron': _tile('<path d="M24 14 Q33 14 33 24 Q33 32 36 36 L26 36 Q28 28 28 24 Q28 19 24 18 Z" fill="%s"/><ellipse cx="38" cy="39" rx="10" ry="6" fill="%s"/><path d="M24 15 L14 17 L24 19 Z" fill="%s"/><path d="M34 44 L34 53 M40 44 L40 53" stroke="%s" stroke-width="2.5"/>' % (DK, DK, DK, DK)),
 'tag': _svg('<path d="M18 12 H40 L48 20 V54 H18 Z" fill="#e8d7ac" stroke="#8a6b34" stroke-width="3"/><circle cx="38" cy="18" r="2.5" fill="#8a6b34"/><path d="M33 36 L33 48 M33 40 Q24 30 22 40 Q25 46 33 44 M33 40 Q42 30 44 40 Q41 46 33 44" fill="none" stroke="#4a3208" stroke-width="2.2" stroke-linecap="round"/>'),
 'vial': _svg('<rect x="26" y="8" width="12" height="10" rx="2" fill="#c99a62" stroke="#7a5a30" stroke-width="2.5"/><path d="M26 18 H38 L50 52 Q50 58 44 58 H20 Q14 58 14 52 Z" fill="#dbe9ee" stroke="#5c7480" stroke-width="3"/><path d="M20 46 H44 L47 54 Q47 55 44 55 H20 Q17 55 17 54 Z" fill="#a5adb0"/>'),
 'mothlamp': _svg('<path d="M24 14 Q32 4 40 14" fill="none" stroke="#4a3208" stroke-width="3"/><rect x="20" y="14" width="24" height="6" fill="#4a3208"/><rect x="22" y="20" width="20" height="28" fill="#d9d4c4" stroke="#4a3208" stroke-width="3"/><path d="M26 28 L38 28 M26 33 L38 33 M26 38 L38 38" stroke="#4a3208" stroke-width="2"/><rect x="18" y="48" width="28" height="6" fill="#4a3208"/>'),
 'candles': _svg('<rect x="14" y="22" width="8" height="26" fill="#f3ecd6" stroke="#8a6b34" stroke-width="2"/><rect x="38" y="14" width="8" height="34" fill="#f3ecd6" stroke="#8a6b34" stroke-width="2"/><path d="M18 22 Q14 16 18 12 Q22 16 18 22 Z M42 14 Q38 8 42 4 Q46 8 42 14 Z" fill="#e28a2c"/><path d="M10 48 H26 L22 58 H14 Z M34 48 H50 L46 58 H38 Z" fill="%s" stroke="%s" stroke-width="2.5"/>' % (BR, BD)),
 'bunny': _svg('<ellipse cx="24" cy="16" rx="4" ry="11" fill="#e9e0cc" stroke="#8a8068" stroke-width="2.5"/><ellipse cx="38" cy="16" rx="4" ry="11" fill="#e9e0cc" stroke="#8a8068" stroke-width="2.5"/><ellipse cx="31" cy="34" rx="11" ry="9" fill="#e9e0cc" stroke="#8a8068" stroke-width="2.5"/><ellipse cx="32" cy="50" rx="15" ry="9" fill="#e9e0cc" stroke="#8a8068" stroke-width="2.5"/><circle cx="27" cy="33" r="1.6" fill="#4a3208"/><circle cx="35" cy="33" r="1.6" fill="#4a3208"/>'),
 'needles': _svg('<line x1="14" y1="54" x2="46" y2="12" stroke="#a9794a" stroke-width="4" stroke-linecap="round"/><line x1="26" y1="56" x2="54" y2="20" stroke="#a9794a" stroke-width="4" stroke-linecap="round"/><circle cx="46" cy="12" r="4" fill="%s"/><circle cx="54" cy="20" r="4" fill="%s"/>' % (BR, BR)),
 'spoon': _svg('<ellipse cx="32" cy="18" rx="9" ry="12" fill="#c9d1d6" stroke="#6b767c" stroke-width="3"/><path d="M32 30 V56" stroke="#6b767c" stroke-width="5" stroke-linecap="round"/>'),
 'spoons': _svg('<ellipse cx="32" cy="44" rx="24" ry="10" fill="%s" stroke="%s" stroke-width="3"/><ellipse cx="24" cy="24" rx="5" ry="8" fill="#c9d1d6" stroke="#6b767c" stroke-width="2"/><ellipse cx="38" cy="24" rx="5" ry="8" fill="#c9d1d6" stroke="#6b767c" stroke-width="2"/><path d="M24 32 L28 44 M38 32 L34 44" stroke="#6b767c" stroke-width="3"/>' % (BR, BD)),
 'lantern': _svg('<path d="M24 14 Q32 4 40 14" fill="none" stroke="%s" stroke-width="3"/><rect x="20" y="14" width="24" height="6" fill="%s"/><rect x="22" y="20" width="20" height="28" fill="#f6dc8b" stroke="%s" stroke-width="3"/><path d="M32 24 Q27 34 32 42 Q37 34 32 24 Z" fill="#e28a2c"/><rect x="18" y="48" width="28" height="6" fill="%s"/>' % (BD, BD, BD, BD)),
 'amethyst': _svg('<path d="M14 54 L20 28 L26 54 Z M24 54 L32 14 L40 54 Z M38 54 L46 30 L52 54 Z" fill="#9b6fc4" stroke="#5b3a82" stroke-width="2.5" stroke-linejoin="round"/>'),
 'astrolabe': _svg('<circle cx="32" cy="30" r="20" fill="none" stroke="%s" stroke-width="4"/><ellipse cx="32" cy="30" rx="20" ry="8" fill="none" stroke="%s" stroke-width="3"/><ellipse cx="32" cy="30" rx="8" ry="20" fill="none" stroke="%s" stroke-width="3"/><circle cx="32" cy="30" r="4" fill="%s"/><path d="M24 56 H40 M32 50 V56" stroke="%s" stroke-width="4"/>' % (BR, BR, BR, BD, BD)),
 'button': _svg('<circle cx="32" cy="32" r="22" fill="%s" stroke="%s" stroke-width="3"/><circle cx="32" cy="32" r="15" fill="none" stroke="%s" stroke-width="2"/>' % (BR, BD, BD) + ''.join('<circle cx="%d" cy="%d" r="2.6" fill="%s"/>' % (x, y, DK) for x, y in ((27, 27), (37, 27), (27, 37), (37, 37)))),
 'scissors': _svg('<circle cx="20" cy="48" r="8" fill="none" stroke="#6b767c" stroke-width="4"/><circle cx="44" cy="48" r="8" fill="none" stroke="#6b767c" stroke-width="4"/><path d="M24 41 L42 8 L38 40 Z M40 41 L22 8 L26 40 Z" fill="#c9d1d6" stroke="#6b767c" stroke-width="2.5" stroke-linejoin="round"/>'),
 'wheel': _svg('<circle cx="32" cy="32" r="22" fill="none" stroke="%s" stroke-width="5"/><circle cx="32" cy="32" r="5" fill="%s"/>' % (BR, BD) + ''.join('<line x1="32" y1="32" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="4"/>' % (32 + 21 * __import__('math').cos(a * 1.0472), 32 + 21 * __import__('math').sin(a * 1.0472), BR) for a in range(6))),
 'gauge': _svg('<circle cx="32" cy="32" r="23" fill="#f3ecd6" stroke="%s" stroke-width="5"/>' % BR + ''.join('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="2"/>' % (32 + 17 * __import__('math').cos(a), 32 + 17 * __import__('math').sin(a), 32 + 21 * __import__('math').cos(a), 32 + 21 * __import__('math').sin(a), DK) for a in [2.4 + i * 0.6 for i in range(7)]) + '<line x1="32" y1="32" x2="42" y2="22" stroke="#a3392b" stroke-width="3" stroke-linecap="round"/><circle cx="32" cy="32" r="3" fill="%s"/>' % DK),
 'cork': _svg('<path d="M20 12 H44 L40 54 H24 Z" fill="#c99a62" stroke="#7a5a30" stroke-width="3" stroke-linejoin="round"/><circle cx="30" cy="26" r="1.8" fill="#7a5a30"/><circle cx="36" cy="38" r="1.8" fill="#7a5a30"/><circle cx="29" cy="45" r="1.5" fill="#7a5a30"/>'),
 'ring': _svg('<circle cx="32" cy="32" r="22" fill="%s" stroke="%s" stroke-width="3"/><circle cx="32" cy="32" r="10" fill="var(--soft)" stroke="%s" stroke-width="3"/>' % (BR, BD, BD)),
 'whistle': _svg('<path d="M12 50 Q12 16 32 16 Q52 16 52 50 Z" fill="%s" stroke="%s" stroke-width="3"/><rect x="26" y="26" width="12" height="5" rx="2" fill="%s"/><rect x="10" y="50" width="44" height="5" rx="2" fill="%s"/>' % (BR, BD, DK, BD)),
 'knob': _svg('<rect x="28" y="40" width="8" height="16" fill="%s"/><circle cx="32" cy="28" r="17" fill="%s" stroke="%s" stroke-width="3"/><line x1="32" y1="28" x2="32" y2="14" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % (BD, BR, BD, DK)),
 'hat': _svg('<ellipse cx="32" cy="42" rx="28" ry="9" fill="#6b4a2b" stroke="#3b2814" stroke-width="3"/><path d="M18 42 Q18 14 32 14 Q46 14 46 42 Z" fill="#7d5a36" stroke="#3b2814" stroke-width="3"/><rect x="18" y="34" width="28" height="5" fill="#3b2814"/><path d="M40 34 L45 30 L45 38 Z M50 34 L45 30 L45 38 Z" fill="#cfd4d8"/>'),
 'coin': _svg('<circle cx="32" cy="32" r="23" fill="%s" stroke="%s" stroke-width="3"/><path d="M32 22 L32 44 M32 30 Q18 18 16 30 Q18 40 32 36 M32 30 Q46 18 48 30 Q46 40 32 36" fill="none" stroke="%s" stroke-width="3" stroke-linecap="round"/>' % (BR, BD, DK)),
 'book': _svg('<rect x="14" y="8" width="38" height="48" rx="4" fill="#8a5a34" stroke="#3b2814" stroke-width="3"/><rect x="14" y="8" width="7" height="48" fill="#6b4222"/><rect x="40" y="26" width="16" height="8" rx="2" fill="%s" stroke="%s" stroke-width="2"/><rect x="26" y="16" width="16" height="3" fill="#d9c08f"/>' % (BR, BD)),
}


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
.ico{width:76px;height:76px;border-radius:8px;background:var(--soft);border:1px solid var(--line);display:grid;place-items:center}
.card img{width:76px;height:76px;border-radius:8px;object-fit:cover;display:block;border:1px solid var(--line)}
.card b{font-family:var(--font-head);font-size:1.02rem;display:block}
.card span{font-size:.84rem;color:var(--muted);display:block;line-height:1.35}
.card.done{border-color:var(--good);background:var(--soft)}.card.done img{opacity:.55}.card.done b::after{content:" \\2713";color:var(--good)}
.card .hb{margin-top:5px;font-size:.8rem;padding:4px 9px}
.card.opt{border-style:dashed}
.bar{height:10px;border-radius:99px;background:var(--soft);overflow:hidden;margin:8px 0}.bar i{display:block;height:100%;background:var(--good);width:0;transition:width .3s}
.toast{min-height:1.5em;font-weight:700}
.pop{position:fixed;left:50%;top:22%;transform:translateX(-50%);z-index:50;background:var(--panel);border:3px solid var(--gold);border-radius:16px;padding:14px 26px;text-align:center;font:700 1.35rem var(--font-head);box-shadow:0 8px 30px #0006;pointer-events:none;animation:popin .3s ease-out}
.pop small{display:block;font:700 1.05rem var(--font-body);color:var(--brass);margin-top:2px}
@keyframes popin{from{transform:translateX(-50%) scale(.6);opacity:0}}
.coin{position:fixed;top:-30px;z-index:49;width:16px;height:16px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff3a8,#e0b030 60%,#9a6a14);box-shadow:0 0 0 1px #7a5412;pointer-events:none;animation:fall linear forwards}
@keyframes fall{to{transform:translateY(110vh) rotate(540deg)}}
.cf{position:fixed;z-index:49;pointer-events:none;will-change:transform,opacity;animation:cf var(--d) cubic-bezier(.15,.7,.4,1) forwards}
@keyframes cf{0%{transform:translate(0,0) rotate(0);opacity:1}70%{opacity:1}100%{transform:translate(var(--dx),var(--dy)) rotate(var(--r));opacity:0}}
.sp{clip-path:polygon(50% 0,62% 38%,100% 50%,62% 62%,50% 100%,38% 62%,0 50%,38% 38%)}
.gold{font-weight:700;color:var(--brass)}
.win{background:var(--soft);border:2px solid var(--good);border-radius:12px;padding:10px 14px;font-weight:700;margin-top:10px}
'''
PH_BODY = '''
<div class="wrap">
<p class="eyebrow">Find it!</p><h1>Hidden Objects</h1>
<p class="lede">Look closely at the picture. When you spot something from the list, tap it. The pictures in the list are drawings of what to look for. The real thing in the scene will look a little different.</p>
<div class="tabs" role="tablist" id="tabs"></div>
<div class="layout"><div>
 <div class="panel" style="margin-bottom:12px"><p class="eyebrow" id="house"></p><p id="why" style="margin:0"></p></div>
 <div class="stage" id="stage"></div><p class="toast" id="toast" aria-live="polite"></p>
</div>
<div><div class="panel"><h2>Find these</h2><p class="gold" id="gold"></p><div class="bar"><i id="bar"></i></div><div class="list" id="list"></div>
 <div id="win" class="win" hidden></div>
 <div id="optwrap" hidden><h3 style="margin-top:16px">Extras to spot (optional)</h3><p class="small muted" style="margin:2px 0 0">Not needed, but sharp eyes win gold.</p><div class="list" id="opt"></div></div></div>
 <p class="small muted" style="margin-top:10px"><label><input type="checkbox" id="hu"> Hints unlocked (DM ticks this after a successful roll)</label></p></div></div></div>
'''
PH_JS = '''
const SC=__SC__;const IC=__IC__;const IM=__IM__;const TH=__TH__;let cur=0;const KEY='s3-hop-v1';let S={},HU=false;
try{S=JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){}
function save(){try{localStorage.setItem(KEY,JSON.stringify(S))}catch(e){}}
function st(id){return S[id]||(S[id]={found:{},bonus:{},hint:{}})}
const RM=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
function shower(n){if(RM)return;for(let i=0;i<n;i++){const c=document.createElement('div');c.className='coin';c.style.left=Math.random()*100+'vw';c.style.animationDuration=(1.2+Math.random()*1.4)+'s';c.style.animationDelay=(Math.random()*.5)+'s';c.style.width=c.style.height=(10+Math.random()*10)+'px';document.body.appendChild(c);setTimeout(()=>c.remove(),3400)}}
function confetti(x,y,n){if(RM)return;const cols=['#ff5a7a','#ffd34d','#4cc9f0','#7bd88f','#b388ff','#ff9f43','#ffffff'];
 for(let i=0;i<n;i++){const c=document.createElement('div');const a=Math.random()*Math.PI*2,v=90+Math.random()*260;const spark=i%4===0;
  c.className='cf'+(spark?' sp':'');const sz=spark?12+Math.random()*12:6+Math.random()*7;c.style.width=sz+'px';c.style.height=(spark?sz:sz*(.5+Math.random()*.9))+'px';
  if(!spark&&i%3===0)c.style.borderRadius='50%';c.style.background=cols[i%cols.length];c.style.left=x+'px';c.style.top=y+'px';
  c.style.setProperty('--dx',Math.cos(a)*v+'px');c.style.setProperty('--dy',(Math.sin(a)*v*.8+160+Math.random()*220)+'px');c.style.setProperty('--r',(Math.random()*900-450)+'deg');c.style.setProperty('--d',(1.3+Math.random()*1.3)+'s');
  document.body.appendChild(c);setTimeout(()=>c.remove(),2800)}}
let popT;function pop(title,sub,coins){document.querySelectorAll('.pop').forEach(x=>x.remove());const d=document.createElement('div');d.className='pop';d.setAttribute('role','status');d.innerHTML=title+(sub?'<small>'+sub+'</small>':'');document.body.appendChild(d);clearTimeout(popT);popT=setTimeout(()=>d.remove(),2600);shower(coins)}
function total(){let g=0;SC.forEach(s=>{const t=S[s.id];if(t)s.bonus.forEach(b=>{if(t.bonus[b.id])g+=b.gp||0})});return g}
const $=id=>document.getElementById(id);
const REG=['top left','top','top right','left','middle','right','bottom left','bottom','bottom right'];
function cellOf(it){return Math.min(2,Math.floor(it.y/33.34))*3+Math.min(2,Math.floor(it.x/33.34))}
function tabs(){$('tabs').innerHTML=SC.map((s,i)=>'<button class="tab" role="tab" aria-selected="'+(i===cur)+'" data-i="'+i+'">'+s.tab+'<small>'+s.house+'</small></button>').join('');
 document.querySelectorAll('.tab').forEach(b=>b.onclick=()=>{cur=+b.dataset.i;$('toast').textContent='';render()})}
function card(it,done,opt,t){const hl=(t.hint[it.id]||0);
 return '<div class="card'+(done?' done':'')+(opt?' opt':'')+'">'+(done?'<img alt="" src="'+TH[it.id]+'">':'<div class="ico">'+IC[it.id]+'</div>')+'<div><b>'+it.name+'</b><span>'+(done?it.foundp+(it.gp?' Worth '+it.gp+' gp.':''):it.what)+'</span>'
  +(!done&&!opt&&hl>=1?'<span><b style="display:inline;font-size:.84rem">Hint:</b> '+(hl>=1?'look '+REG[cellOf(it)]+'.':'')+(hl>=2?' '+it.nudge:'')+'</span>':'')
  +(!done&&!opt&&HU&&hl<2?'<button class="btn hb" data-id="'+it.id+'">'+(hl?'Another hint':'Hint')+'</button>':'')+'</div></div>'}
function render(){tabs();const s=SC[cur],t=st(s.id);$('house').textContent=s.house;$('why').textContent=s.why;
 let h='<img alt="'+s.tab+'" src="'+IM[s.id]+'" draggable="false">';
 s.items.forEach(it=>{if(t.found[it.id])h+='<div class="mk found" style="left:'+it.x+'%;top:'+it.y+'%;width:'+(it.r*2)+'%;aspect-ratio:1"></div>';
  else if((t.hint[it.id]||0)>=1){const c=cellOf(it);h+='<div class="cell" style="left:'+(c%3)*33.333+'%;top:'+Math.floor(c/3)*33.333+'%;width:33.333%;height:33.333%"></div>'}});
 s.bonus.forEach(b=>{if(t.bonus[b.id])h+='<div class="mk bonus" style="left:'+b.x+'%;top:'+b.y+'%;width:'+(b.r*2)+'%;aspect-ratio:1"></div>'});
 $('stage').innerHTML=h;let n=0;$('gold').textContent=total()?'Gold found: '+total()+' gp':'';
 $('list').innerHTML=s.items.map(it=>{const d=!!t.found[it.id];if(d)n++;return card(it,d,false,t)}).join('');
 $('bar').style.width=(n/s.items.length*100)+'%';
 $('win').hidden=n<s.items.length;$('win').textContent=s.done;
 $('optwrap').hidden=!s.bonus.length;$('opt').innerHTML=s.bonus.map(b=>card(b,!!t.bonus[b.id],true,t)).join('');
 document.querySelectorAll('.hb').forEach(b=>b.onclick=()=>{t.hint[b.dataset.id]=Math.min(2,(t.hint[b.dataset.id]||0)+1);save();render()});
 $('stage').onpointerdown=click}
function click(e){const s=SC[cur],t=st(s.id),r=$('stage').getBoundingClientRect();
 const px=(e.clientX-r.left)/r.width*100,py=(e.clientY-r.top)/r.height*100,ar=r.height/r.width;
 const it=s.items.find(i=>!t.found[i.id]&&Math.hypot(px-i.x,(py-i.y)*ar)<=i.r);
 if(it){t.found[it.id]=1;save();$('toast').textContent='';pop(it.name+' found!','Tada!',0);confetti(e.clientX,e.clientY,60);setTimeout(()=>confetti(innerWidth/2,innerHeight*.3,40),180);render();return}
 const b=s.bonus.find(i=>!t.bonus[i.id]&&Math.hypot(px-i.x,(py-i.y)*ar)<=i.r);
 if(b){t.bonus[b.id]=1;save();$('toast').textContent='';pop(b.name+' found!',b.gp?'+'+b.gp+' gp':'A story clue, not for sale',b.gp?70:0);if(!b.gp)confetti(e.clientX,e.clientY,40);render();return}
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
    return page('Hidden Objects Players', PH_CSS, PH_BODY, PH_JS.replace('__SC__', json.dumps(sc)).replace('__IM__', json.dumps(im)).replace('__TH__', json.dumps(th)).replace('__IC__', json.dumps(ICONS)))


def build_locks_players():
    L = [dict(id=w['id'], tab=w['tab'], house=w['house'], answer=w['answer'], riddle=w['riddle'], hints=w['hints']) for w in WL]
    im = {w['id']: data_uri(w['img'], 1000, 72) for w in WL}
    return page('Word Locks Players', PW_CSS, PW_BODY, PW_JS.replace('__L__', json.dumps(L)).replace('__IM__', json.dumps(im)))


if __name__ == '__main__':
    for n, f in (('hidden-objects-players', build_hidden_players), ('word-locks-players', build_locks_players)):
        open(OUT + n + '.html', 'w').write(f())
        print(n, os.path.getsize(OUT + n + '.html') // 1024, 'KB')
