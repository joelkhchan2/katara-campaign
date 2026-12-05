"""Session 3 Companion: one self-contained HTML (images embedded) for the DM.
Run from the repo root: python3 -I props/generators/make_companion.py
Writes sessions/session-3-companion.html. Content lives in props/generators/companion/p1..p4.py."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'companion'))
import p1, p2, p3, p4, p5, crawls5

CSS = '''
:root{--bg:#fbf7ef;--ink:#2b2418;--muted:#6b5f4a;--rule:#d9cdb2;--card:#fffdf8;--accent:#8a4b1f;--accent2:#2f6b5a;--warn:#a33b2a;--soft:#f3ead7}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#1b1812;--ink:#efe6d2;--muted:#b8aa8c;--rule:#3a3427;--card:#241f17;--accent:#e0a064;--accent2:#7cc3ad;--warn:#e48a78;--soft:#2a2418}}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Georgia,"Times New Roman",serif}
.layout{display:flex;max-width:1280px;margin:0 auto}
aside.nav{width:250px;flex:none;position:sticky;top:0;align-self:flex-start;height:100vh;overflow:auto;padding:14px 12px;border-right:1px solid var(--rule);font:14px/1.35 system-ui,sans-serif;background:var(--bg)}
aside.nav h2{margin:12px 0 4px;font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--muted);border:0;padding:0}
aside.nav a{display:block;padding:3px 6px;color:var(--accent);text-decoration:none;border-radius:4px}aside.nav a:hover{background:var(--soft)}
main{flex:1;min-width:0;padding:0 18px 80px;max-width:980px}
header.top{padding:24px 0 8px;border-bottom:3px double var(--rule)}
h1{font-size:2rem;margin:0 0 4px;color:var(--accent)}
h3{font-size:1.15rem;margin:20px 0 6px;color:var(--ink)}
h4{font-size:.95rem;margin:14px 0 4px;color:var(--accent2);text-transform:uppercase;letter-spacing:.04em}
h5{font:700 11px system-ui,sans-serif;letter-spacing:.12em;text-transform:uppercase;color:var(--accent);margin:8px 0 2px}
p{margin:.5em 0}ul,ol{margin:.4em 0 .6em 1.2em;padding:0}li{margin:.2em 0}
.sub{color:var(--muted);margin:0}
.tools{display:flex;gap:8px;flex-wrap:wrap;margin:10px 0;font:14px system-ui,sans-serif}
.tools input{flex:1;min-width:180px;padding:7px 10px;border:1px solid var(--rule);border-radius:6px;background:var(--card);color:var(--ink)}
.tools button{padding:7px 12px;border:1px solid var(--rule);background:var(--card);color:var(--ink);border-radius:6px;cursor:pointer}
details.sec{border:1px solid var(--rule);border-radius:10px;margin:12px 0;background:var(--card)}
details.sec>summary{cursor:pointer;list-style:none;padding:12px 16px;font:700 1.08rem Georgia,serif;color:var(--accent);display:flex;gap:10px;justify-content:space-between;align-items:center}
details.sec>summary::-webkit-details-marker{display:none}
details.sec>summary::before{content:"+";font:700 18px system-ui;width:18px;color:var(--muted)}
details.sec[open]>summary::before{content:"-"}
details.sec>summary span{flex:1}
details.sec>.inner{padding:2px 16px 16px;border-top:1px solid var(--rule)}
.read{border-left:5px solid var(--accent);background:var(--soft);padding:10px 14px;margin:12px 0;font-style:italic}
.read::before{content:"READ ALOUD";display:block;font:700 11px system-ui,sans-serif;letter-spacing:.12em;color:var(--accent);font-style:normal;margin-bottom:4px}
.rules{border-left:5px solid var(--accent2);background:var(--card);padding:8px 14px;margin:12px 0;border-radius:0 8px 8px 0}
.dm{border-left:5px solid var(--warn);background:var(--card);padding:8px 14px;margin:12px 0;border-radius:0 8px 8px 0}
.dm::before{content:attr(data-l);display:block;font:700 11px system-ui,sans-serif;letter-spacing:.12em;color:var(--warn);margin-bottom:4px}
.dial{border:1px dashed var(--rule);padding:8px 12px;margin:10px 0;border-radius:8px;font-size:.95rem}
.hints{border:1px solid var(--rule);border-left:5px solid var(--accent2);padding:6px 14px;margin:10px 0;border-radius:0 8px 8px 0;background:var(--card);font-size:.95rem}
.branch{border:1px solid var(--rule);border-radius:8px;padding:8px 12px;margin:14px 0;background:var(--soft)}
.small{font-size:.9rem;color:var(--muted)}
table{border-collapse:collapse;width:100%;margin:10px 0;font:14.5px/1.45 system-ui,sans-serif}
th,td{border:1px solid var(--rule);padding:6px 9px;text-align:left;vertical-align:top}th{background:var(--soft)}
table.facts th{width:120px;background:var(--soft);color:var(--accent2);font-size:12px;text-transform:uppercase;letter-spacing:.06em}
.scroll{overflow-x:auto}
.tag{display:inline-block;font:700 11px system-ui,sans-serif;letter-spacing:.06em;padding:2px 7px;border-radius:99px;background:var(--soft);border:1px solid var(--rule);color:var(--muted);vertical-align:middle}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:12px}.box{background:var(--bg);border:1px solid var(--rule);border-radius:8px;padding:6px 14px}
figure.pic{margin:12px 0}figure.pic img{max-width:100%;height:auto;border-radius:8px;border:1px solid var(--rule);display:block}
figure.pic.half img{max-width:60%}figcaption{font:12px system-ui,sans-serif;color:var(--muted);margin-top:3px}
.npc{display:flex;gap:14px;border:1px solid var(--rule);border-radius:10px;padding:10px 14px;margin:12px 0;background:var(--bg)}
.npc figure.npcpic{flex:none;width:150px;margin:0}.npc figure.npcpic img{max-width:150px;border-radius:10px}.npc h4{margin-top:0;color:var(--ink);text-transform:none;font-size:1.05rem}
.npc p{margin:.25em 0;font-size:.95rem}
.stat{background:var(--card);border:1px solid var(--rule);border-top:4px solid var(--accent);border-radius:6px;padding:10px 14px;margin:12px 0;font:14px/1.45 system-ui,sans-serif;break-inside:avoid}
.stat h4{margin:0 0 2px;font-size:1.05rem;color:var(--ink);text-transform:none;letter-spacing:0}.stat .meta{color:var(--muted);font-style:italic;margin-bottom:6px}
.stat table.abil{width:auto;margin:6px 0}.stat table.abil td,.stat table.abil th{text-align:center;padding:3px 10px}
.stat .x{margin:6px 0}.stat .ab{margin:5px 0}.stat .ab p{margin:3px 0}.stat .tablenote{margin-top:8px;padding:6px 10px;background:var(--soft);border-radius:6px}
code{font:13px ui-monospace,monospace;background:var(--soft);padding:1px 5px;border-radius:4px}
@media(max-width:860px){aside.nav{display:none}.grid2{grid-template-columns:1fr}.npc{flex-direction:column}figure.pic.half img{max-width:100%}}
@media print{aside.nav,.tools{display:none}details.sec>.inner{display:block}details.sec{break-inside:auto;border:0}body{background:#fff;color:#000}}
'''

JS = '''
const secs=[...document.querySelectorAll('details.sec')];
document.getElementById('expand').onclick=()=>secs.forEach(s=>s.open=true);
document.getElementById('collapse').onclick=()=>secs.forEach(s=>s.open=false);
document.getElementById('q').oninput=e=>{const q=e.target.value.trim().toLowerCase();
  secs.forEach(s=>{if(!q){s.style.display='';return}const m=s.textContent.toLowerCase().includes(q);s.style.display=m?'':'none';if(m)s.open=true});};
function openHash(){const id=location.hash.slice(1);if(!id)return;const el=document.getElementById(id);if(el){const d=el.closest('details')||(el.tagName==='DETAILS'?el:null);if(d)d.open=true;el.scrollIntoView()}}
window.addEventListener('hashchange',openHash);openHash();
'''

NAV = [
    ('Before the session', [('run', 'Run sheet'), ('teach', 'Teaching map and creative moves')]),
    ('The session', [('opening', 'Opening monologue'), ('scene1', 'Scene 1: Setup and the shop'), ('scene2', 'Scene 2: Levi, Squawk and Pocket'), ('scene3', 'Scene 3: Starsilver and the crowd'),
                     ('scene4', 'Scene 4: the huddle'), ('scene5', 'Scene 5: Bryan and the slips')]),
    ('The crawls', [('crawls', 'Crawl overview'), ('c1', '1. Lantern House'), ('c2', '2. Thimble Cottage'), ('c3', '3. Old Gnarl Treehouse'), ('c4', '4. Cloud-Moored Teahouse (Gobbet)'), ('c5', '5. Stranded Galleon')]),
    ('After the crawl', [('bryan', 'Bryan and the wagon'), ('wrap', 'Wrap-up and Wonder leads')]),
    ('Appendices', [('appA', 'A. Stat blocks'), ('appB', 'B. NPC quick cards'), ('appC', 'C. Puzzles'), ('appE', 'E. Wonder Map'), ('shop', 'F. Optional shop'), ('people', 'H. Party and story so far'), ('links', 'I. Links, print files and assets'), ('print', 'G. Print checklist, Levi\'s sheets')]),
]


import re as _re
_ART = 'https://claude.ai/artifact/'
_GH = 'https://github.com/joelkhchan2/katara-campaign/blob/main/props/session-3/'
PHRASES = {
    'Wonder Map Reveal': _ART + 'KGVRDfo6NX1SmmcaQ5tVt7', 'Wonder Map viewer': _ART + 'WRiFnatufNcXitTdbrc6W2',
    'Hidden Objects': _ART + 'TAiAUgJajDsgyizfnjZnBu', 'Word Locks': _ART + '7fBHUHP7mxPRHot6iCEqNM', 'Word Lock': _ART + '7fBHUHP7mxPRHot6iCEqNM',
    'Puzzle Deck': _GH + 'Puzzle-Deck.pdf', 'Found Papers': _GH + 'Found-Papers.pdf', 'Crawl Guide': _GH + 'Crawl-Guide.pdf', 'Table Props': _GH + 'Table-Props.pdf',
    'Listing Cards': _GH + 'Listing-Cards.pdf', 'Gate &amp; Ledger': _GH + 'Gate-and-Ledger.pdf', 'Gate and Ledger': _GH + 'Gate-and-Ledger.pdf',
}
_SKIP = ('a', 'script', 'style', 'h1', 'h2', 'h3', 'h4', 'h5', 'summary', 'option', 'button', 'title', 'aside')
_RX = _re.compile('(' + '|'.join(_re.escape(k) for k in sorted(PHRASES, key=len, reverse=True)) + ')')


def linkify(html, cap=3):
    out, depth, seen = [], {}, {}
    for tok in _re.split(r'(<[^>]+>)', html):
        if tok.startswith('<'):
            m = _re.match(r'<(/?)([a-zA-Z0-9]+)', tok)
            if m:
                name = m.group(2).lower()
                if name in _SKIP and not tok.endswith('/>'):
                    depth[name] = depth.get(name, 0) + (-1 if m.group(1) else 1)
                if name == 'details' and 'class="sec"' in tok and not m.group(1):
                    seen = {}
            out.append(tok)
        elif any(v > 0 for v in depth.values()):
            out.append(tok)
        else:
            def r(mm):
                k = mm.group(1)
                if seen.get(k, 0) >= cap:
                    return k
                seen[k] = seen.get(k, 0) + 1
                return '<a href="%s" target="_blank" rel="noopener">%s</a>' % (PHRASES[k], k)
            out.append(_RX.sub(r, tok))
    return ''.join(out)


def build():
    nav = ''.join('<h2>%s</h2>%s' % (t, ''.join('<a href="#%s">%s</a>' % (i, n) for i, n in items)) for t, items in NAV)
    body = (p1.PARTS + crawls5.PARTS + p3.PARTS + p4.PARTS + p5.PARTS)
    return ('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>Session 3 Companion</title><style>' + CSS + '</style></head><body><div class="layout"><aside class="nav">' + nav + '</aside><main>'
            '<header class="top"><h1>Session 3: Gawkers and Gables</h1><p class="sub">DM companion for Joel. Level 3, 2014 rules, about 3 hours. Everything needed to run the session is on this page: scenes, read-aloud, NPCs, puzzles, stat blocks, branches and the print list.</p></header>'
            '<div class="tools"><input id="q" placeholder="Search the whole companion (e.g. Gobbet, Pocket, DC 13)"><button id="expand">Expand all</button><button id="collapse">Collapse all</button></div>'
            + body + '</main></div><script>' + JS + '</script></body></html>')


LINKS = [
    ('Storybook (players, on the big screen)', 'https://claude.ai/artifact/Vam7TQgXX79EFXgWwjkwjz', 'The whole session in pictures, in order. Word locks, hidden objects and traps are built in. DM mode shows your hint and save buttons.'),
    ('Hidden Objects (DM)', 'https://claude.ai/artifact/HwUEy1ByJpzjMPUzJJsi9o', 'Answer key and hint buttons: region, nudge, reveal.'),
    ('Hidden Objects (players)', 'https://claude.ai/artifact/TAiAUgJajDsgyizfnjZnBu', 'The older six-item scenes (Thimble hall, Teahouse lounge, the wagon). The five-room scenes are in the Storybook.'),
    ('Word Locks (DM)', 'https://claude.ai/artifact/GWVyx1fSig1Vt8uXR4YGnT', 'FLAME, GLADE and RUNES only. QUILT and STEAM are in the Storybook.'),
    ('Word Locks (players)', 'https://claude.ai/artifact/7fBHUHP7mxPRHot6iCEqNM', 'Green, yellow and grey tiles, on-screen keyboard. Hints unlock with a tick box.'),
    ('Feed Gobbet (players)', 'https://claude.ai/artifact/SMhV1RkwfjUe134YC7Zqd6', 'Pick a dish, drop it in the big pot, feed Gobbet and see the transformation. DM stats are closed under each reveal.'),
    ("Gobbet's Pantry", 'https://claude.ai/artifact/TSMgVAMM9fQhFUjeSkHVVT', 'Round, swipe, rig and key tracker for Gobbet (room 4 in every house), if you run the full rules.'),
    ('Listington Properties (the five listings)', 'https://claude.ai/artifact/RneykbzPqTyBB5gzPfFU6q', 'Player-facing flip-through of the five houses: outside and inside pictures, rooms, Bryan\'s pitch. Use it on a tablet beside the printed cards.'),
    ('Wonder Map Reveal', 'https://claude.ai/artifact/KGVRDfo6NX1SmmcaQ5tVt7', 'Ten fogged map pieces. Tap one to turn it over, or press the Session 3 button when the party finds its two (the two Session 3 pieces).'),
    ('Wonder Map viewer', 'https://claude.ai/artifact/WRiFnatufNcXitTdbrc6W2', 'The map pieces, for the end of the session.'),
]


def build_artifact():
    nav = ''.join('<h2>%s</h2>%s' % (t, ''.join('<a href="#%s">%s</a>' % (i, n) for i, n in items)) for t, items in NAV)
    opts = '<option value="">Jump to a section...</option>' + ''.join('<option value="%s">%s</option>' % (i, n) for t, items in NAV for i, n in items)
    links = ''.join('<li><a href="%s" target="_blank" rel="noopener"><b>%s</b></a>: %s</li>' % (u, n, d) for n, u, d in LINKS)
    css = CSS.replace('body{margin:0;background:var(--bg);', 'body{margin:0;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px));background:var(--bg);')
    dark = '--bg:#1b1812;--ink:#efe6d2;--muted:#b8aa8c;--rule:#3a3427;--card:#241f17;--accent:#e0a064;--accent2:#7cc3ad;--warn:#e48a78;--soft:#2a2418'
    css += ':root[data-theme="dark"]{' + dark + '}#jump{display:none;width:100%;padding:9px;margin:10px 0;border:1px solid var(--rule);border-radius:6px;background:var(--card);color:var(--ink);font:15px system-ui}@media(max-width:860px){#jump{display:block}}.links{border:1px solid var(--rule);background:var(--soft);border-radius:10px;padding:6px 16px;margin:12px 0;font:14.5px/1.45 system-ui,sans-serif}.links a{color:var(--accent)}.layout{max-width:1280px}aside.nav{height:100vh}'
    return ('<title>Session 3 Companion</title><meta name="claude:viewport-fit-sides" content="cover"><style>' + css + '</style>'
            '<div class="layout"><aside class="nav">' + nav + '</aside><main>'
            '<header class="top"><h1>Session 3: Gawkers and Gables</h1><p class="sub">DM companion for Joel. Level 3, 2014 rules, about 3 hours. Scenes, read-aloud, NPCs, puzzles, stat blocks, branches and the print list.</p></header>'
            '<div class="links"><p><b>Interactive tools</b> (separate pages, open at the table)</p><ul>' + links + '</ul></div>'
            '<select id="jump" aria-label="Jump to section">' + opts + '</select>'
            '<div class="tools"><input id="q" placeholder="Search the whole companion (e.g. Gobbet, Pocket, DC 13)"><button id="expand">Expand all</button><button id="collapse">Collapse all</button></div>'
            + (p1.PARTS + crawls5.PARTS + p3.PARTS + p4.PARTS + p5.PARTS) + '</main></div><script>' + JS + "document.getElementById('jump').onchange=e=>{if(e.target.value){location.hash=e.target.value;openHash();e.target.value=''}};" + '</script>')


if __name__ == '__main__':
    out2 = 'props/session-3/artifacts/companion.html'
    open(out2, 'w').write(linkify(build_artifact()))
    print('wrote', out2, os.path.getsize(out2) // 1024, 'KB')
    out = 'sessions/session-3-companion.html'
    open(out, 'w').write(linkify(build()))
    print('wrote', out, os.path.getsize(out) // 1024, 'KB')
