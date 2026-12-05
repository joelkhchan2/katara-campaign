"""Builds props/session-3/artifacts/gobbet-pot.html: the player-facing Feed Gobbet pot (short mode). Run from the repo root with python3 -I."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from artifacts_common import page
from make_artifacts import FORMS, SNACKS

OUT = 'props/session-3/artifacts/gobbet-pot.html'

ICON = {
 'soup': '<path d="M5 22h38a19 19 0 0 1-38 0z" fill="#c98a4b"/><path d="M12 20c2-4-2-6 0-10M22 20c2-4-2-6 0-10M32 20c2-4-2-6 0-10" stroke="#8a97a0" stroke-width="2.5" fill="none" stroke-linecap="round"/>',
 'pizza': '<path d="M24 43 5 11a44 44 0 0 1 38 0z" fill="#e9b24a"/><circle cx="17" cy="17" r="3.4" fill="#c0392b"/><circle cx="29" cy="16" r="3.4" fill="#c0392b"/><circle cx="23" cy="28" r="3.4" fill="#c0392b"/>',
 'chicken': '<ellipse cx="20" cy="20" rx="15" ry="11" transform="rotate(-35 20 20)" fill="#c8742b"/><path d="M29 30l11 11" stroke="#f2e8d5" stroke-width="5" stroke-linecap="round"/><circle cx="41" cy="42" r="3.5" fill="#f2e8d5"/>',
 'cheese': '<path d="M4 33 44 19v15H4z" fill="#f0c43c"/><path d="M4 33 44 19 44 24 4 38z" fill="#f7d96a"/><circle cx="16" cy="31" r="2.6" fill="#d9a620"/><circle cx="30" cy="29" r="3" fill="#d9a620"/><circle cx="38" cy="26" r="1.8" fill="#d9a620"/>',
 'honey': '<rect x="9" y="14" width="30" height="28" rx="8" fill="#e0a21b"/><rect x="12" y="8" width="24" height="8" rx="3" fill="#8a5a22"/><path d="M14 20h20" stroke="#fbe29a" stroke-width="3" stroke-linecap="round"/>',
 'pepper': '<path d="M24 14c11 0 15 11 11 21-3 6-9 8-11 8s-8-2-11-8C9 25 13 14 24 14z" fill="#d23b2a"/><rect x="22" y="6" width="4" height="9" rx="2" fill="#3c8a4a"/>',
 'cake': '<rect x="7" y="26" width="34" height="15" rx="3" fill="#f3a6c0"/><rect x="11" y="16" width="26" height="11" rx="3" fill="#fbd0df"/><rect x="22" y="8" width="4" height="9" fill="#ffd34d"/><path d="M24 3c3 3 0 5 0 5s-3-2 0-5z" fill="#ff8a2a"/>',
 'pie': '<path d="M4 34a20 20 0 0 1 40 0z" fill="#c8e08a"/><path d="M4 34h40v4a4 4 0 0 1-4 4H8a4 4 0 0 1-4-4z" fill="#d9a65a"/><circle cx="24" cy="24" r="6" fill="#4f9a3a"/><path d="M24 18v12M18 24h12" stroke="#d6efb0" stroke-width="1.5"/>',
 'key': '<circle cx="14" cy="24" r="9" fill="none" stroke="#d9a620" stroke-width="5"/><path d="M23 24h20M36 24v8M42 24v6" stroke="#d9a620" stroke-width="5" stroke-linecap="round"/><path d="M12 33c-3 5-1 10 3 10" stroke="#4f9a3a" stroke-width="4" fill="none" stroke-linecap="round"/>',
}

# What the players see: a line for the change, plain notes on what Gobbet-as-that does, and Gobbet's colour.
SHOW = {
 'soup': dict(line='Gobbet shrinks, wobbles and plops into a bib. It is a very small, very sleepy baby.', does=['Bonks you softly.', 'Lets out a huge wail that makes everyone flinch.'], colour='#c9a47a'),
 'pizza': dict(line='Gobbet puffs up, grows a moustache and throws a meatball over its shoulder. "Eh! Wrong-a food! A door-a wants a key. Feed-a me the lime!"', does=['Throws meatballs from far away.', 'Scolds so loudly it rattles your next move.'], colour='#e07a3a'),
 'chicken': dict(line='Gobbet sprouts feathers and a comb and runs in circles. It only clucks.', does=['Pecks twice, fast.', 'Dashes at the nearest person, who has to chase it.'], colour='#d9b36a'),
 'cheese': dict(line='Gobbet shrinks to the size of your hand, grows whiskers and squeaks.', does=['Nibbles.', 'Squeezes through any gap, even a keyhole-sized one.'], colour='#c9c3b8'),
 'honey': dict(line='Gobbet swells into a huge, golden bear that drips on everything it touches.', does=['Swipes with sticky claws.', 'Gives a bear hug you have to wriggle out of.'], colour='#d9941a'),
 'pepper': dict(line='Gobbet goes tomato red, puffs its cheeks and goes "ah... ah..."', does=['Sneezes a cone of harmless-looking sparks (they do hurt).', 'Winds up first, so you can duck.'], colour='#d84b3a'),
 'cake': dict(line='Gobbet bounces into a three-layer bouncer in a party hat, trailing confetti.', does=['Slams like a big pillow.', 'Pops confetti that can blind for a moment.', 'Leaps 20 feet without a run-up.'], colour='#f08fb0'),
 'pie': dict(line='Gobbet goes still. There is a bright pop, and where it sat there is a tiny brass key with a lime-green ribbon.', does=['Nothing. It is a key.'], colour='#d9a620'),
}

CSS = '''
.top{display:flex;flex-wrap:wrap;gap:8px 18px;align-items:baseline;margin-bottom:6px}
.stage{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,6fr);gap:14px;align-items:start;margin-top:12px}
@media(max-width:820px){.stage{grid-template-columns:minmax(0,1fr)}}
.cart{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
.dish{display:flex;flex-direction:column;align-items:center;gap:4px;text-align:center;padding:10px 8px;border:2px solid var(--line);background:var(--panel);color:var(--ink);border-radius:14px;cursor:pointer;min-height:112px}
.dish:hover{border-color:var(--accent)}.dish[aria-pressed="true"]{border-color:var(--accent);background:var(--soft)}
.dish svg{width:44px;height:44px}.dish b{font:700 .95rem var(--font-head)}.dish i{font-size:.75rem;color:var(--muted);font-style:normal;line-height:1.25}
.dish:disabled{opacity:.4;cursor:default}
.potbox{position:relative;border:1px solid var(--line);background:var(--panel);border-radius:14px;padding:10px;overflow:hidden}
.pot{width:100%;max-width:340px;display:block;margin:0 auto}
.drop{position:absolute;left:50%;top:6%;width:56px;height:56px;margin-left:-28px;opacity:0;pointer-events:none}
.drop.go{animation:fall .9s cubic-bezier(.4,0,.8,.5) forwards}
@keyframes fall{0%{opacity:1;transform:translateY(0) rotate(-12deg)}70%{opacity:1;transform:translateY(130px) rotate(10deg) scale(.9)}100%{opacity:0;transform:translateY(160px) scale(.4)}}
.steam{animation:rise 2.4s ease-in-out infinite}.steam:nth-child(2){animation-delay:.6s}.steam:nth-child(3){animation-delay:1.2s}
@keyframes rise{0%{opacity:0;transform:translateY(8px)}50%{opacity:.7}100%{opacity:0;transform:translateY(-14px)}}
.stir{transform-origin:200px 40px;animation:stir 1.4s ease-in-out}
@keyframes stir{0%,100%{transform:rotate(0)}25%{transform:rotate(-14deg)}75%{transform:rotate(14deg)}}
.contents{text-align:center;min-height:2.6em;margin:4px 0 8px;font:600 1rem var(--font-head)}
.reveal{margin-top:12px}
.card{border:2px solid var(--accent);background:var(--panel);border-radius:14px;padding:14px 16px}
.card.key{border-color:var(--gold);background:var(--soft)}
.blob{width:86px;height:86px;flex:none}
.hd{display:flex;gap:14px;align-items:center}
.name{font:700 1.7rem/1.1 var(--font-head)}
.did{margin:8px 0 0 18px;padding:0}.did li{margin:3px 0}
.pop{animation:pop .5s cubic-bezier(.2,1.4,.4,1)}
@keyframes pop{0%{transform:scale(.6);opacity:0}100%{transform:scale(1);opacity:1}}
.win{background:var(--accent);color:var(--accent-ink);border-radius:10px;padding:10px 14px;margin-top:10px;font-weight:600}
.seen{display:flex;gap:6px;flex-wrap:wrap;margin-top:12px}
.chip{display:inline-flex;align-items:center;gap:5px;font-size:.78rem;border:1px solid var(--line);border-radius:99px;padding:2px 9px;background:var(--panel);color:var(--muted)}
.chip svg{width:16px;height:16px}
.dmstats{margin-top:10px;font-size:.84rem}.dmstats summary{cursor:pointer;color:var(--muted)}
.dmstats ul{margin:6px 0 0 18px;padding:0}
.big{padding:10px 18px;font-size:1.05rem}
'''

BODY = '''
<div class="wrap">
<p class="eyebrow">The Cloud-Moored Teahouse, Gran's Pantry</p>
<div class="top"><h1>Feed Gobbet</h1></div>
<p class="lede">Gobbet turns into whatever it eats. Gran's cart has eight covered dishes. Pick one, drop it in the big pot, then feed Gobbet and see what happens.</p>
<div class="stage">
 <div><h2>Gran's cart</h2><div class="cart" id="cart"></div></div>
 <div>
  <h2>The big pot</h2>
  <div class="potbox" aria-live="polite">
   <svg class="pot" id="pot" viewBox="0 0 400 260" role="img" aria-label="A big black cooking pot with a wooden spoon">
    <g fill="none" stroke="#8a97a0" stroke-width="5" stroke-linecap="round"><path class="steam" d="M150 70c-10-14 10-20 0-36"/><path class="steam" d="M200 66c-10-14 10-20 0-36"/><path class="steam" d="M250 70c-10-14 10-20 0-36"/></g>
    <g id="spoon"><rect x="196" y="20" width="9" height="130" rx="4" fill="#b98b52" transform="rotate(8 200 80)"/><ellipse cx="226" cy="150" rx="12" ry="8" fill="#b98b52"/></g>
    <path d="M60 100h280v70a70 70 0 0 1-70 70H130a70 70 0 0 1-70-70z" fill="#2c3438"/>
    <ellipse cx="200" cy="100" rx="140" ry="22" fill="#1a2024"/><ellipse cx="200" cy="104" rx="124" ry="15" id="soup" fill="#3b4a40"/>
    <rect x="46" y="112" width="26" height="14" rx="7" fill="#2c3438"/><rect x="328" y="112" width="26" height="14" rx="7" fill="#2c3438"/>
    <path d="M110 214c30 12 150 12 180 0" stroke="#4b565b" stroke-width="6" fill="none" stroke-linecap="round" opacity=".7"/>
   </svg>
   <svg class="drop" id="drop" viewBox="0 0 48 48"></svg>
   <div class="contents" id="contents">The pot is empty.</div>
   <div class="row" style="justify-content:center"><button class="btn primary big" id="feed" disabled>Feed Gobbet</button><button class="btn" id="empty" disabled>Empty the pot</button></div>
  </div>
 </div>
</div>
<div class="reveal" id="reveal" aria-live="polite"></div>
<div class="seen" id="seen"></div>

</div>
'''

JS = '''
const F=%s;const SN=%s;const SH=%s;const IC=%s;const $=id=>document.getElementById(id);
const svg=k=>'<svg viewBox="0 0 48 48" aria-hidden="true">'+IC[k]+'</svg>';
let pot=null,seen=[],won=false;
function blob(c,k){return '<svg class="blob" viewBox="0 0 90 90" aria-hidden="true"><ellipse cx="45" cy="52" rx="34" ry="30" fill="'+c+'"/><ellipse cx="45" cy="60" rx="24" ry="16" fill="#fff" opacity=".18"/><circle cx="34" cy="46" r="5" fill="#fff"/><circle cx="56" cy="46" r="5" fill="#fff"/><circle cx="35" cy="47" r="2.4" fill="#1a2524"/><circle cx="57" cy="47" r="2.4" fill="#1a2524"/><path d="M36 60q9 7 18 0" stroke="#1a2524" stroke-width="2.4" fill="none" stroke-linecap="round"/><g transform="translate(55 4) scale(.7)">'+(k&&k!=='base'?IC[k]:'')+'</g></svg>'}
function drawCart(){$('cart').innerHTML=SN.map(s=>'<button class="dish" data-k="'+s[0]+'" aria-pressed="'+(pot===s[0])+'" '+(won?'disabled':'')+'>'+svg(s[0])+'<b>'+s[1]+'</b><i>'+s[2]+'</i></button>').join('');
 document.querySelectorAll('.dish').forEach(b=>b.onclick=()=>put(b.dataset.k))}
function put(k){if(won)return;pot=k;const d=$('drop');d.innerHTML=IC[k];d.classList.remove('go');void d.getBoundingClientRect();d.classList.add('go');
 $('contents').textContent='In the pot: '+SN.find(s=>s[0]===k)[1];$('feed').disabled=false;$('empty').disabled=false;drawCart()}
function emptyPot(){pot=null;$('contents').textContent='The pot is empty.';$('feed').disabled=true;$('empty').disabled=true;drawCart()}
function feed(){if(!pot||won)return;const k=pot;const sp=$('spoon');sp.classList.remove('stir');void sp.getBoundingClientRect();sp.classList.add('stir');
 const sh=SH[k],f=F[k],s=SN.find(x=>x[0]===k);if(!seen.includes(k))seen.push(k);
 const isKey=k==='pie';if(isKey)won=true;
 let h='<div class="card pop'+(isKey?' key':'')+'"><div class="hd">'+blob(sh.colour,k)+'<div><p class="eyebrow" style="margin:0">Gobbet ate '+s[1]+'</p><div class="name">'+(isKey?'It is a key':f.name)+'</div></div></div><p style="margin:10px 0 0">'+sh.line+'</p><ul class="did">'+sh.does.map(x=>'<li>'+x+'</li>').join('')+'</ul>';
 if(isKey)h+='<div class="win">The little round door has a keyhole. Pick up the key and try it. The door swings open. Gobbet pops back, burps and falls asleep, very pleased with itself.</div>';
 h+='<details class="dmstats"><summary>DM details</summary><ul><li>AC '+f.ac+', HP '+f.hp+', speed '+f.spd+' ft.</li>'+f.acts.map(a=>'<li>'+a+'</li>').join('')+'</ul></details>';
 h+='<div class="row" style="margin-top:12px">'+(isKey?'':'<button class="btn" id="nap">Gobbet takes a nap (back to normal)</button>')+'<button class="btn" id="again">Start over</button></div></div>';
 $('reveal').innerHTML=h;pot=null;$('contents').textContent=won?'The pot is empty.':'The pot is empty. Gobbet is hungry again.';$('feed').disabled=true;$('empty').disabled=true;drawCart();drawSeen();
 const n=$('nap');if(n)n.onclick=()=>{$('reveal').innerHTML='';};$('again').onclick=reset;
 $('reveal').scrollIntoView({behavior:'smooth',block:'nearest'})}
function drawSeen(){$('seen').innerHTML=seen.length?'<span class="small muted">Gobbet has eaten:</span>'+seen.map(k=>'<span class="chip">'+svg(k)+SN.find(s=>s[0]===k)[1]+'</span>').join(''):''}
function reset(){pot=null;seen=[];won=false;$('reveal').innerHTML='';$('contents').textContent='The pot is empty.';$('feed').disabled=true;$('empty').disabled=true;drawCart();drawSeen()}
$('feed').onclick=feed;$('empty').onclick=emptyPot;drawCart();
'''

html = page('Feed Gobbet', CSS, BODY, JS % (json.dumps(FORMS), json.dumps(SNACKS), json.dumps(SHOW), json.dumps(ICON)))
os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, 'w').write(html)
print('wrote', OUT, len(html) // 1024, 'KB')
