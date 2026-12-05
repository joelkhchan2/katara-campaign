"""Builds the player handout props/session-3/gate-and-ledger.html (one color page). Run from repo root: python3 -I props/generators/make_gate_ledger.py
Then: node props/generators/render_html_pdf.js props/session-3/gate-and-ledger.html props/session-3/Gate-and-Ledger.pdf --bg"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from artifacts_common import data_uri, ROOT

D = lambda n, w=700, q=74: data_uri(n, w, q)
ADS = [('A1-The-Lantern-House', 'The Lantern House', 'Lighthouse on the cliffs. Generous lamp. Some birds.'),
       ('A4-Thimble-Cottage', 'Thimble Cottage', 'Small outside, large inside. Door sticks.'),
       ('A3-Old-Gnarl-Treehouse', 'Old Gnarl Treehouse', 'Natural light. Natural everything. Honey.'),
       ('A2-The-Cloud-Moored-Teahouse', 'The Cloud-Moored Teahouse', 'Views! Floats!'),
       ('A5-The-Stranded-Galleon', 'The Stranded Galleon', 'Own a ship. Skip the sea.')]
WON = [('The Horn', 'Grants wishes.'), ('The Star', 'Holds all the wonder in the world.'), ('The Vial', 'Holds one moment, and makes time wait for it.'),
       ('The Seed', 'Becomes whatever it is told to become.'), ('The Hammer', 'What it strikes becomes real.'), ('The Song', 'Nobody who hears it can say no.')]

CSS = '''
@page{size:Letter;margin:0.32in}
*{box-sizing:border-box}
html,body{margin:0;background:#f3ead3;color:#1c1710}
body{font:10.8pt/1.34 Georgia,"Times New Roman",serif}
.news{border:3px double #1c1710;padding:8px 12px 8px;background:#f3ead3}
.mast{display:flex;align-items:center;gap:12px;border-bottom:3px double #1c1710;padding-bottom:5px}
.mast img{width:84px;height:84px;border-radius:50%;object-fit:cover;border:2px solid #1c1710}
.mast .t{flex:1;text-align:center}
.mast h1{margin:0;font:700 34pt/1 Georgia,serif;font-variant:small-caps;letter-spacing:.04em}
.mast .s{font:italic 8.6pt Georgia,serif;margin-top:2px}
.dateline{display:flex;justify-content:space-between;font:italic 9pt Georgia,serif;border-bottom:1px solid #1c1710;padding:2px 2px 3px;margin-bottom:6px}
h2{font:700 18pt/1.1 Georgia,serif;text-transform:uppercase;margin:0 0 3px;letter-spacing:.01em}
h3{font:700 10.6pt/1.1 Georgia,serif;text-transform:uppercase;letter-spacing:.06em;margin:0 0 3px;border-bottom:1px solid #1c1710;padding-bottom:2px}
.lead{display:grid;grid-template-columns:1.42fr 1fr;gap:12px;border-bottom:1px solid #1c1710;padding-bottom:7px}
.lead img{width:100%;display:block;border:1px solid #1c1710}
.cap{font:italic 8.6pt Georgia,serif;margin-top:2px}
.lead p{margin:0 0 5px;text-align:justify}
.row2{display:grid;grid-template-columns:1.5fr 1fr;gap:12px;margin:9px 0;padding-bottom:9px;border-bottom:1px solid #1c1710}
.won{display:grid;grid-template-columns:1fr 1fr;gap:3px 12px}
.won div{font-size:10.4pt}
.quote{margin-top:5px;font-style:italic;font-size:10.2pt}
.box{border:1px solid #1c1710;padding:5px 8px;margin-bottom:6px;background:rgba(255,255,255,.35)}
.box.mt{margin:0}
.sight{display:flex;gap:10px;align-items:center;border-bottom:1px solid #1c1710;padding-bottom:7px;margin-bottom:6px}
.sight img{width:74px;height:74px;border-radius:50%;object-fit:cover;border:1px solid #1c1710;flex:none}
.cl h3{text-align:center;font-size:10.5pt}
.ads{display:grid;grid-template-columns:repeat(5,1fr);gap:7px}
.ad{border:1px dashed #1c1710;padding:3px;text-align:center;background:rgba(255,255,255,.3)}
.ad img{width:100%;height:92px;object-fit:cover;display:block;border:1px solid #1c1710}
.ad b{display:block;font-size:9.4pt;line-height:1.1;margin:3px 0 1px;text-transform:uppercase}
.ad span{font-size:9pt;line-height:1.15;display:block}
.foot{text-align:center;font-size:9.6pt;margin-top:6px}
'''

def build():
    won = ''.join('<div><b>%s.</b> %s</div>' % w for w in WON)
    ads = ''.join('<div class="ad"><img src="%s" alt=""><b>%s</b><span>%s</span></div>' % (D(n, 420, 70), t, x) for n, t, x in ADS)
    return '''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>The Gate and Ledger</title><style>%s</style></head><body><div class="news">
<div class="mast"><img src="%s" alt=""><div class="t"><h1>The Gate &amp; Ledger</h1><div class="s">Baldur's Gate's Paper of Record, Delivered by Pigeon</div></div><img src="%s" alt=""></div>
<div class="dateline"><span>One Copper</span><span>Page 1</span><span>Weather: damp, with moths</span></div>
<div class="lead"><div><img src="%s" alt=""><div class="cap">The line on Wobble Lane, engraved from description by seven witnesses who agree only on the number of ribbons.</div></div>
<div><h2>Santa safe! Heroes mobbed!</h2><p>Mr. Claus has been found in an emergency bunker, says the Pole's press office, which is one elf with a megaphone. Nobody agrees whether the stables held eight reindeer or eighty.</p>
<p>Since then a line has grown outside <b>Wrapped and Read</b>, the family bookshop of a Christmas elf who helped. The crowd is three hundred, or possibly a hundred and ten.</p><p>Mr. Claus has kept the Star and will not say where.</p></div></div>
<div class="row2"><div><h3>Ask a scholar: the Six Wonders</h3><div class="won">%s</div>
<div class="quote">"Some of my colleagues think the six were once one thing. The Lyceum has not agreed. The Lyceum rarely agrees."</div></div>
<div><div class="box"><h3>A correction</h3>We said a seven-headed horse hydra. The horse says it was one horse, in a coat. We regret the hydra.</div>
<div class="box mt"><h3>Strange but true</h3>The unicorns calmed down the moment the winged stranger flew off. Nobody can say why.</div></div></div>
<div class="sight"><img src="%s" alt=""><div><h3>Sightings</h3>A winged stranger trailing moths has been seen near five places this month: a lighthouse on the cliffs, a cottage the size of a shed, a very large oak, a teapot over the harbor, and a ship that has no business being on a cliff. Tips to Nosey Nora Notebook, who has a tiny pencil.</div></div>
<div class="cl"><h3>Classifieds: homes for the adventurous</h3><div class="ads">%s</div><div class="foot">All enquiries: <b>Bryan Listington</b>, Listington Properties.</div></div>
</div></body></html>''' % (CSS, D('E1-Squawk-the-Pigeon', 300, 74), D('G4-Baldurs-Gate', 300, 72), D('F1-The-Gate-and-Ledger-Engraving', 900, 70), won, D('E4-Nosey-Nora-Notebook', 260, 74), ads)

out = os.path.join(ROOT, '..', '..', 'gate-and-ledger.html')
open(out, 'w').write(build())
print('wrote', os.path.abspath(out))
