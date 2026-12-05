"""Builds the player-facing Listington Properties flip-through artifact.
Run from the repo root: python3 -I props/generators/make_listings_artifact.py
Output: props/session-3/artifacts/listings.html. Content comes from make_listing_cards.LISTINGS (Bryan's flyer text only, no GM material)."""
import os, sys, html
sys.path.insert(0, os.path.dirname(__file__))
from artifacts_common import data_uri, HEAD
from make_listing_cards import LISTINGS

E = html.escape
EXT = ['A1-The-Lantern-House', 'A2-The-Cloud-Moored-Teahouse', 'A3-Old-Gnarl-Treehouse', 'A4-Thimble-Cottage', 'A5-The-Stranded-Galleon']
INT = ['B1-Lantern-House-Keepers-Hall', 'B2-Teahouse-Kettle-Kitchen', 'B3-Treehouse-Great-Room', 'B4-Thimble-Cottage-Great-Room', 'B5-Galleon-Great-Cabin']
INTCAP = ['Keeper\'s Hall', 'The Kettle Kitchen', 'The Great Room', 'The Great Room', 'The Great Cabin']
PITCH = ['"A lighthouse! Light! Heat! Very romantic. The birds come at no extra charge."',   # LISTINGS order: Lantern, Teahouse, Treehouse, Cottage, Galleon
         '"Views! Floats! No neighbors! The kettle whistles all by itself."',
         '"Natural light! Natural everything! The plants are included. The wasps are a feature."',
         '"Cozy. Tiny. Roomy. Pick two."',
         '"Own a ship. Skip the sea. I get seasick even on land."']
SLUG = ['lantern-house', 'teahouse', 'treehouse', 'cottage', 'galleon']  # LISTINGS order
ORDER = [0, 3, 2, 1, 4]  # same order as the Ledger classifieds: Lantern, Cottage, Treehouse, Teahouse, Galleon

CSS = '''
/* Layout: a real-estate listings site. A thumbnail rail on top, one listing per snap panel below. */
:root{--bg:#eef1f4;--panel:#ffffff;--ink:#17212b;--muted:#566474;--line:#d3dae1;--brass:#8a6420;--navy:#1f3a5f;--navy-ink:#ffffff;--soft:#e6ecf2;
--font-body:"Inter",system-ui,-apple-system,"Segoe UI",sans-serif;--font-head:"Fraunces",Georgia,"Times New Roman",serif}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#0e151c;--panel:#16212b;--ink:#e6edf3;--muted:#9aa9b7;--line:#263441;--brass:#d9ad55;--navy:#7fb0e6;--navy-ink:#0b1722;--soft:#1b2a37;color-scheme:dark}}
:root[data-theme="dark"]{--bg:#0e151c;--panel:#16212b;--ink:#e6edf3;--muted:#9aa9b7;--line:#263441;--brass:#d9ad55;--navy:#7fb0e6;--navy-ink:#0b1722;--soft:#1b2a37;color-scheme:dark}
*{box-sizing:border-box}
body{background:var(--bg);color:var(--ink);font:15px/1.5 var(--font-body);padding-block:12px;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}
.wrap{max-width:1040px;margin:0 auto}
h1,h2,h3{font-family:var(--font-head);text-wrap:balance;margin:0}
.brand{display:flex;justify-content:space-between;align-items:baseline;gap:12px;flex-wrap:wrap;border-bottom:2px solid var(--navy);padding-bottom:8px}
.brand h1{font-size:1.55rem;line-height:1.1}.brand span{font-size:.78rem;letter-spacing:.14em;text-transform:uppercase;color:var(--brass);font-weight:700}
.rail{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:8px;margin:12px 0}
.th{border:2px solid var(--line);background:var(--panel);border-radius:8px;padding:0;cursor:pointer;overflow:hidden;color:var(--ink);text-align:left}
.th img{display:block;width:100%;height:58px;object-fit:cover}
.th b{display:block;font-size:.74rem;line-height:1.2;padding:5px 7px 6px;font-weight:600}
.th[aria-current="true"]{border-color:var(--navy);box-shadow:0 0 0 1px var(--navy)}
:focus-visible{outline:3px solid var(--navy);outline-offset:2px}
.sc{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;gap:0;border-radius:12px;scrollbar-width:thin}
.sl{flex:0 0 100%;min-width:0;scroll-snap-align:start;background:var(--panel);border:1px solid var(--line);border-radius:12px;display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:0;overflow:hidden}
.pic{position:relative;min-width:0;background:var(--soft)}
.pic img{display:block;width:100%;height:100%;min-height:260px;object-fit:cover}
.pic .sw{position:absolute;left:10px;bottom:10px;display:flex;gap:6px}
.pic .sw button{border:0;background:rgba(15,25,35,.78);color:#fff;border-radius:999px;padding:6px 12px;font-weight:600;font-size:.8rem;cursor:pointer}
.pic .sw button[aria-pressed="true"]{background:#fff;color:#14202b}
.pic .cp{position:absolute;right:10px;bottom:10px;background:rgba(15,25,35,.78);color:#fff;border-radius:6px;padding:3px 9px;font-size:.76rem}
.tx{padding:16px 18px 18px;min-width:0;display:flex;flex-direction:column;gap:10px}
.no{font-size:.72rem;letter-spacing:.14em;text-transform:uppercase;color:var(--brass);font-weight:700}
.tx h2{font-size:1.6rem;line-height:1.1}.tag{font:italic 1.02rem var(--font-head);color:var(--muted);margin:0}
.addr{font-size:.86rem;color:var(--muted);margin:0}
.stats{display:flex;gap:8px;flex-wrap:wrap}
.stats div{background:var(--soft);border-radius:8px;padding:5px 10px;font-size:.8rem;color:var(--muted)}.stats b{display:block;font-size:1.05rem;color:var(--ink);font-family:var(--font-head)}
.bry{border-left:4px solid var(--navy);padding:4px 0 4px 12px;font-style:italic}.bry small{display:block;font-style:normal;color:var(--muted);font-size:.76rem;margin-top:2px}
h3{font-size:.76rem;letter-spacing:.12em;text-transform:uppercase;color:var(--brass);font-family:var(--font-body);font-weight:700;margin-bottom:4px}
.rooms{margin:0;padding:0;list-style:none;display:grid;gap:5px;font-size:.88rem}.rooms b{font-weight:600}.rooms span{color:var(--muted)}
.feat{display:flex;flex-wrap:wrap;gap:6px}.feat span{border:1px solid var(--line);border-radius:999px;padding:2px 10px;font-size:.8rem}
.fine{font-size:.8rem;color:var(--muted);border-top:1px solid var(--line);padding-top:8px}
.nav{display:flex;justify-content:space-between;align-items:center;gap:8px;margin-top:10px}
.btn{border:1px solid var(--line);background:var(--panel);color:var(--ink);padding:8px 14px;border-radius:8px;cursor:pointer;font-weight:600;font-size:.9rem}
.btn:hover{border-color:var(--navy)}.cnt{color:var(--muted);font-size:.85rem}
@media (max-width:760px){.sl{grid-template-columns:minmax(0,1fr)}.pic img{min-height:0;aspect-ratio:3/2}.rail{gap:5px}.th img{height:40px}.th b{font-size:.64rem;padding:4px 5px}}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important;scroll-behavior:auto!important}}
'''

def slide(k):
    i = ORDER[k]; L = LISTINGS[i]
    rooms = ''.join('<li><b>%s.</b> <span>%s</span></li>' % (E(a), E(b)) for a, b in L['rooms'])
    feats = ''.join('<span>%s</span>' % E(f) for f in L['feats'])
    return ('<article class="sl" id="%s" aria-label="%s">'
            '<div class="pic"><img class="ph" src="%s" alt="%s from the outside" data-in="%s" data-cap="%s"><span class="cp">Outside</span>'
            '<div class="sw"><button type="button" aria-pressed="true" data-v="out">Outside</button><button type="button" aria-pressed="false" data-v="in">Inside</button></div></div>'
            '<div class="tx"><div class="no">%s &middot; Listington Properties</div><h2>%s</h2><p class="tag">%s</p><p class="addr">%s &middot; %s</p>'
            '<div class="stats"><div><b>%d</b>Bedrooms</div><div><b>%d</b>Bathrooms</div></div><p class="addr"><b>Size:</b> %s</p>'
            '<div class="bry">%s<small>Bryan Listington, your agent</small></div>'
            '<p style="margin:0">%s</p><div><h3>Room by room</h3><ul class="rooms">%s</ul></div><div><h3>Highlights</h3><div class="feat">%s</div></div>'
            '<div class="fine"><b>%s</b> %s</div></div></article>') % (
        SLUG[i], E(L['name']), data_uri(EXT[i], 900, 70), E(L['name']), data_uri(INT[i], 900, 70), E(INTCAP[i]),
        E(L['no']), E(L['name']), E(L['tag']), E(L['addr']), E(L['kind']), L['beds'], L['baths'], E(L['size']), E(PITCH[i]), E(L['blurb']), rooms, feats, E(L['price']), E(L['fine']))

JS = '''
const sc=document.getElementById('sc'),sl=[...sc.children],th=[...document.querySelectorAll('.th')];
sl.forEach(s=>{const m=s.querySelector('img');m.dataset.out=m.src});
const RM=matchMedia('(prefers-reduced-motion:reduce)').matches;let cur=0;
function mark(i){cur=i;th.forEach((b,k)=>b.setAttribute('aria-current',k===i?'true':'false'));document.getElementById('cnt').textContent='Listing '+(i+1)+' of '+sl.length;
 document.getElementById('prev').disabled=i===0;document.getElementById('next').disabled=i===sl.length-1;try{history.replaceState(null,'','#'+sl[i].id)}catch(e){}}
function go(i){i=Math.max(0,Math.min(sl.length-1,i));sc.scrollTo({left:sl[i].offsetLeft-sc.offsetLeft,behavior:RM?'auto':'smooth'});mark(i)}
sc.addEventListener('scroll',()=>{const i=Math.round(sc.scrollLeft/sc.clientWidth);if(i!==cur&&i>=0&&i<sl.length)mark(i)},{passive:true});
th.forEach((b,k)=>b.onclick=()=>go(k));document.getElementById('prev').onclick=()=>go(cur-1);document.getElementById('next').onclick=()=>go(cur+1);
document.addEventListener('keydown',e=>{if(e.key==='ArrowRight')go(cur+1);if(e.key==='ArrowLeft')go(cur-1)});
sc.addEventListener('click',e=>{const b=e.target.closest('.sw button');if(!b)return;const a=b.closest('.pic'),im=a.querySelector('img'),inn=b.dataset.v==='in';
 im.src=inn?im.dataset.in:im.dataset.out;im.alt=inn?im.dataset.cap:'Outside';a.querySelector('.cp').textContent=inn?im.dataset.cap:'Outside';
 a.querySelectorAll('.sw button').forEach(x=>x.setAttribute('aria-pressed',x===b?'true':'false'))});
const h=location.hash.slice(1),i0=sl.findIndex(s=>s.id===h);setTimeout(()=>{if(i0>0)go(i0);else mark(0)},0);
'''

def build():
    rail = ''.join('<button type="button" class="th" aria-current="false"><img src="%s" alt=""><b>%s</b></button>' % (data_uri(EXT[ORDER[k]], 360, 62), E(LISTINGS[ORDER[k]]['name'])) for k in range(5))
    slides = ''.join(slide(k) for k in range(5))
    return ('<title>Listington Properties</title>' + '<meta name="claude:viewport-fit-sides" content="cover">' + HEAD.split('>', 1)[1] + '<style>' + CSS + '</style>'
            '<div class="wrap"><div class="brand"><h1>Listington Properties</h1><span>Five real gems</span></div>'
            '<div class="rail" role="tablist" aria-label="Listings">' + rail + '</div>'
            '<div class="sc" id="sc" tabindex="0" aria-label="Listings. Use the arrow keys to flip through.">' + slides + '</div>'
            '<div class="nav"><button class="btn" id="prev" type="button">Previous</button><span class="cnt" id="cnt"></span><button class="btn" id="next" type="button">Next</button></div></div>'
            '<script>' + JS + '</script>')

if __name__ == '__main__':
    out = os.path.join(os.path.dirname(__file__), '..', 'session-3', 'artifacts', 'listings.html')
    open(out, 'w').write(build())
    print('wrote', os.path.abspath(out), os.path.getsize(out) // 1024, 'KB')
