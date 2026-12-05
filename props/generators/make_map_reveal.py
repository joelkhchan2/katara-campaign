"""Builds the DM-run Wonder Map reveal artifact: ten fogged pieces that flip over as you click them.
Run from the repo root: python3 -I props/generators/make_map_reveal.py
Output: props/session-3/artifacts/map-reveal.html. Geometry comes from make_wonder_map.py (same cuts as the printed map).
Session 3 default: Baldur\'s Gate and the Horn ring (pieces 5 and 2), whichever house the party clears first."""
import os, sys, html, math
sys.path.insert(0, os.path.dirname(__file__))
import make_wonder_map as M
from artifacts_common import HEAD

W, H = M.W, M.H
P = M.P
S3 = P.S3  # Session 3: Baldur's Gate and the dark ring in the north, whichever house the party clears first


def d_of(pts):
    return P.d_of(pts)


def dot(x, y, glyph):
    return ('<g transform="translate(%d %d)"><circle r="9.5" fill="#f6ecd0" stroke="#a3231b" stroke-width="2"/>'
            '<g transform="scale(.68)" fill="none" stroke="#2a1d14" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">%s</g></g>' % (x, y, M.GLYPHS[glyph]))


def build():
    defs = '<image id="base" href="%s" x="0" y="0" width="%d" height="%d" preserveAspectRatio="none"/>' % (M.base_uri(), W, H)
    body = ''
    for code, pl in zip(P.CODES, P.PIECES):
        d = d_of(pl)
        defs += '<clipPath id="c%s"><path d="%s"/></clipPath>' % (code, d)
        extra = ''
        for s in M.SITES:
            if P.inside(s['dot'], pl):
                extra += dot(s['dot'][0], s['dot'][1], s['glyph'])
        if P.inside(M.BG, pl):
            bx, by = M.BG
            extra += ('<g transform="translate(%d %d)"><rect x="-4.5" y="-4.5" width="9" height="9" fill="#f6ecd0" stroke="#2a1d14" stroke-width="1.8" transform="rotate(45)"/>'
                      '<text x="9" y="4" font-family="Georgia,serif" font-size="9.5" font-weight="700" font-style="italic" fill="#fff" stroke="#1a120c" stroke-width="3" paint-order="stroke">Baldur\'s Gate</text></g>' % (bx, by))
        cx, cy = P.anchor(pl)
        body += ('<g class="pc" id="p%s" data-code="%s" role="button" tabindex="0" aria-pressed="false" aria-label="Piece %s, hidden">'
                 '<g class="rev" clip-path="url(#c%s)"><use href="#base"/>%s<path d="%s" fill="none" stroke="#a3231b" stroke-width="1.6" stroke-dasharray="5 3.5"/></g>'
                 '<path class="fog" d="%s"/><text class="cd" x="%.0f" y="%.0f">%s</text></g>' % (code, code, code, code, extra, d, d, cx, cy, code))
    # the Star is inked on every copy, so it stays visible over the fog
    sx, sy = M.STAR['dot']
    star = ('<g class="star" transform="translate(%d %d)"><circle r="9.5" fill="#f6ecd0" stroke="#a3231b" stroke-width="2"/><g transform="scale(.68)" fill="none" stroke="#2a1d14" stroke-width="2.2">%s</g>'
            '<text x="-13" y="4" text-anchor="end" font-family="Georgia,serif" font-size="10.5" font-weight="700" fill="#fff" stroke="#1a120c" stroke-width="3" paint-order="stroke">The Star</text></g>' % (sx, sy, M.GLYPHS['circle']))
    svg = ('<svg viewBox="0 0 %d %d" role="group" aria-label="The Wonder Map, ten pieces" id="map"><defs>%s</defs><rect class="bg" width="%d" height="%d"/>%s%s'
           '<rect x="1" y="1" width="%d" height="%d" fill="none" stroke="#2a1d14" stroke-width="2"/></svg>' % (W, H, defs, W, H, body, star, W - 2, H - 2))
    rows = ''.join('<tr><td><b>%s</b></td><td>%s</td></tr>' % r for r in M.contents())
    css = '''
/* Layout: the map is the figure. A small control strip sits above it, and the DM key folds away below. */
:root{--bg:#f3efe8;--fg:#251d16;--muted:#6a5f54;--line:#d9d0c2;--panel:#fbf9f4;--accent:#a3231b;--accent-ink:#ffffff;--fog1:#4a3b2c;--fog2:#3b2e22;--fogtxt:#e6d6b8}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#17130f;--fg:#efe7da;--muted:#a79a89;--line:#3a322a;--panel:#211c16;--accent:#e0705f;--accent-ink:#17130f;--fog1:#2d241b;--fog2:#231c15;--fogtxt:#bfae8c;color-scheme:dark}}
:root[data-theme="dark"]{--bg:#17130f;--fg:#efe7da;--muted:#a79a89;--line:#3a322a;--panel:#211c16;--accent:#e0705f;--accent-ink:#17130f;--fog1:#2d241b;--fog2:#231c15;--fogtxt:#bfae8c;color-scheme:dark}
*{box-sizing:border-box}
body{background:var(--bg);color:var(--fg);font:15px/1.5 "Inter",system-ui,sans-serif;padding-block:16px 40px;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}
.wrap{max-width:1040px;margin:0 auto;display:flex;flex-direction:column;gap:14px}
h1{font:700 28px/1.15 "Fraunces",Georgia,serif;margin:0;text-wrap:balance}.sub{color:var(--muted);margin:4px 0 0;max-width:68ch}
.bar{display:flex;flex-wrap:wrap;gap:8px 10px;align-items:center;background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:10px 12px}
.bar .sp{flex:1}.cnt{color:var(--muted);font-size:.9rem}
.btn{border:1px solid var(--line);background:var(--bg);color:var(--fg);padding:8px 14px;border-radius:8px;cursor:pointer;font:600 .9rem "Inter",system-ui,sans-serif}
.btn:hover{border-color:var(--accent)}.btn.pri{background:var(--accent);color:var(--accent-ink);border-color:var(--accent)}
:focus-visible{outline:3px solid var(--accent);outline-offset:2px}
.fig{border:1px solid var(--line);border-radius:10px;background:var(--panel);padding:6px}
svg{display:block;width:100%;height:auto;border-radius:6px;touch-action:manipulation}
svg .bg{fill:var(--fog2)}
.pc{cursor:pointer;-webkit-tap-highlight-color:transparent}
.pc .rev{opacity:0;transition:opacity .7s ease}.pc.on .rev{opacity:1}
.pc .fog{fill:var(--fog1);stroke:#17110b;stroke-width:1.4;transition:opacity .7s ease}.pc.on .fog{opacity:0;pointer-events:none}
.pc:hover .fog{fill:var(--fog2)}.pc.on:hover .fog{opacity:0}
.pc .cd{font:700 12px Georgia,serif;fill:var(--fogtxt);transition:opacity .4s}.pc.on .cd{opacity:0}
.nocodes .pc:not(.on) .cd{opacity:0}
.star{pointer-events:none}
details{background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:10px 14px}
summary{cursor:pointer;font-weight:600}
table{border-collapse:collapse;width:100%;font-size:14px;margin-top:8px;min-width:560px}th{font:600 11px/1 "Inter",sans-serif;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);text-align:left;padding:8px 10px;border-bottom:1px solid var(--line)}
td{padding:8px 10px;border-bottom:1px solid var(--line);vertical-align:top}.tw{overflow-x:auto}
.note{color:var(--muted);font-size:14px;max-width:72ch}
@media (prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}}
'''
    js = '''
var KEY='wm-reveal-v1',S3=%s,ALL=[].slice.call(document.querySelectorAll('.pc')),RM=matchMedia('(prefers-reduced-motion:reduce)').matches,on={};
try{on=JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){}
function save(){try{localStorage.setItem(KEY,JSON.stringify(on))}catch(e){}}
function paint(){var n=0;ALL.forEach(function(g){var c=g.dataset.code,v=!!on[c];g.classList.toggle('on',v);g.setAttribute('aria-pressed',v);g.setAttribute('aria-label','Piece '+c+(v?', revealed':', hidden'));if(v)n++});
 document.getElementById('cnt').textContent=n+' of 10 pieces revealed';document.getElementById('live').textContent=''}
function set(c,v){if(v)on[c]=1;else delete on[c];save();paint()}
ALL.forEach(function(g){g.addEventListener('click',function(){set(g.dataset.code,!on[g.dataset.code])});
 g.addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();set(g.dataset.code,!on[g.dataset.code])}})});
document.getElementById('s3').onclick=function(){set(S3[0],true);setTimeout(function(){set(S3[1],true)},RM?0:900)};
document.getElementById('none').onclick=function(){on={};save();paint()};
document.getElementById('all').onclick=function(){ALL.forEach(function(g){on[g.dataset.code]=1});save();paint()};
document.getElementById('cdt').onchange=function(e){document.getElementById('fig').classList.toggle('nocodes',!e.target.checked)};
paint();
''' % (str(S3).replace("'", '"'))
    return ('<title>Wonder Map Reveal</title><meta name="claude:viewport-fit-sides" content="cover">' + HEAD.split('>', 1)[1] + '<style>' + css + '</style>'
            '<div class="wrap"><header><h1>Wonder Map Reveal</h1><p class="sub">Ten map pieces, all hidden. Tap a piece to turn it over, or use the Session 3 button when the party finds its two.</p></header>'
            '<div class="bar" role="group" aria-label="Reveal controls"><button class="btn pri" id="s3" type="button">Session 3: reveal the two pieces</button><button class="btn" id="none" type="button">Hide all</button>'
            '<button class="btn" id="all" type="button">Show all (DM peek)</button><span class="sp"></span><label class="cnt"><input type="checkbox" id="cdt" checked> Piece codes</label><span class="cnt" id="cnt" aria-live="polite"></span></div>'
            '<div class="fig" id="fig">' + svg + '</div><span id="live" class="note" hidden></span>'
            '<details><summary>DM key (do not show the table)</summary><p class="note"><b>Session 3.</b> Whichever house the party clears first holds the same two pieces: ' + ' and '.join(S3) + '. One shows Baldur\'s Gate and the other shows the dark ring in the northern desert (the Horn). You pick which is found in room 1 and which in the finale. Later houses give any two pieces you like. The Star is inked on every copy.</p><p class="note"><b>Symbols.</b> Spiral = Horn (Lantern House). Diamond = Vial (Thimble Cottage). Triangle = Seed (Old Gnarl). Wave = Song (Teahouse). Cross = Hammer (Galleon). Circle with a dot = Star (North Pole). Partners: Star and Seed, Vial and Hammer, Horn and Song.</p>'
            '<div class="tw"><table><tr><th>Piece</th><th>What is on it</th></tr>' + rows + '</table></div></details></div>'
            '<script>' + js + '</script>')


if __name__ == '__main__':
    out = os.path.join(os.path.dirname(__file__), '..', 'session-3', 'artifacts', 'map-reveal.html')
    open(out, 'w').write(build())
    print('wrote', os.path.abspath(out), os.path.getsize(out) // 1024, 'KB')
