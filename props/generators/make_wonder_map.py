"""Wonder Map: one map of the western continent, cut into ten irregular pieces (numbered 1 to 10).
The cut geometry lives in wonder_pieces.py. Any two pieces can be handed out in any session.
Run from the repo root: python3 -I props/generators/make_wonder_map.py
Outputs: props/session-3/wonder-map-print.html (print, 3 pages) and props/session-3/wonder-map-viewer.html (DM viewer artifact page).
The geography is an original sketch. Dot meanings are placeholders and stay open at the table."""
import math, html, base64, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wonder_pieces as P

W, H = P.W, P.H
BASE = 'props/session-3/assets/faerun-base-2x.jpg'
SITES = [  # `listing` is the house whose lead points toward this Wonder; the map pieces are no longer tied to houses
    dict(n=1, listing='Thimble Cottage', wonder='The Vial', key='vial', glyph='diamond', region='The Moonshae Isles, a place near the Feywild'),
    dict(n=2, listing='Cloud-Moored Teahouse', wonder='The Song', key='song', glyph='wave', region='The southern coast, where the Shining Sea meets the mountains'),
    dict(n=3, listing='Lantern House', wonder='The Horn', key='horn', glyph='spiral', region='The dark ring in the Anauroch desert (where the Hawk goes)'),
    dict(n=4, listing='Old Gnarl Treehouse', wonder='The Seed', key='seed', glyph='triangle', region='The far southwest, an oasis at the desert coast'),
    dict(n=5, listing='The Stranded Galleon', wonder='The Hammer', key='hammer', glyph='cross', region='Mountains in the eastern lands'),
]
for _s in SITES:
    _s['dot'] = P.DOTS[_s['key']]
STAR = dict(wonder='The Star', dot=P.DOTS['star'], glyph='circle')
HQ = (312, 232)  # the Hawk's home: the center of the six dots
BG = P.BG
PAIRS = [('star', 4), (1, 5), (3, 2)]
GLYPHS = {
    'circle': '<circle r="5"/><circle r="1.4" fill="#2a1d14"/>',
    'triangle': '<path d="M-6 5 L0 -6 L6 5 Z"/>',
    'spiral': '<path d="M0 0 C3 0 3 -4 0 -4 C-6 -4 -6 5 2 5 C9 5 9 -7 -2 -8"/>',
    'wave': '<path d="M-7 0 C-4 -5 -2 -5 0 0 C2 5 4 5 7 0"/>',
    'cross': '<path d="M0 -7 V7 M-7 0 H7"/>',
    'diamond': '<path d="M0 -7 L6 0 L0 7 L-6 0 Z"/>',
}


def poly(pts):
    return 'M ' + ' L '.join('%.1f %.1f' % p for p in pts)


def cut_layer():
    g = '<g fill="none" stroke="#a3231b" stroke-width="1.4" stroke-dasharray="5 3.5" stroke-linecap="round" stroke-linejoin="round">'
    for p in P.CUTS:
        g += '<path d="%s"/>' % poly(p)
    return g + '</g>'


def dots_layer():
    g = ''
    for s in SITES:
        x, y = s['dot']
        g += ('<g transform="translate(%d %d)" data-site="%d">'
              '<g class="d-plain"><circle r="6" fill="#a3231b" stroke="#f6ecd0" stroke-width="1.6"/></g>'
              '<g class="d-glyph"><circle r="9.5" fill="#f6ecd0" stroke="#a3231b" stroke-width="2"/>'
              '<g transform="scale(.68)" fill="none" stroke="#2a1d14" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">%s</g></g>'
              '<g class="d-name"><circle r="6" fill="#a3231b" stroke="#f6ecd0" stroke-width="1.6"/>'
              '<text x="11" y="-9" font-family="Georgia, serif" font-size="11" font-weight="700" fill="#fff" stroke="#1a120c" stroke-width="3" paint-order="stroke">%s</text></g></g>'
              % (x, y, s['n'], GLYPHS[s['glyph']], html.escape(s['wonder'])))
    return g


def star_layer():
    x, y = STAR['dot']
    return ('<g transform="translate(%d %d)" class="star">'
            '<g class="d-plain"><circle r="6" fill="#a3231b" stroke="#f6ecd0" stroke-width="1.6"/></g>'
            '<g class="d-glyph"><circle r="9.5" fill="#f6ecd0" stroke="#a3231b" stroke-width="2"/>'
            '<g transform="scale(.68)" fill="none" stroke="#2a1d14" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">%s</g></g>'
            '<g class="d-name"><circle r="6" fill="#a3231b" stroke="#f6ecd0" stroke-width="1.6"/>'
            '<text x="11" y="17" font-family="Georgia, serif" font-size="11" font-weight="700" fill="#fff" stroke="#1a120c" stroke-width="3" paint-order="stroke">The Star</text></g></g>'
            % (x, y, GLYPHS[STAR['glyph']]))


def bg_layer():
    x, y = BG
    return ('<g transform="translate(%d %d)" class="bg">'
            '<rect x="-4.5" y="-4.5" width="9" height="9" fill="#f6ecd0" stroke="#2a1d14" stroke-width="1.8" transform="rotate(45)"/>'
            '<text x="9" y="4" font-family="Georgia, serif" font-size="9.5" font-weight="700" font-style="italic" fill="#fff" stroke="#1a120c" stroke-width="3" paint-order="stroke">Baldur\'s Gate</text></g>' % (x, y))


def hq_layer():
    pts = {s['n']: s['dot'] for s in SITES}
    pts['star'] = STAR['dot']
    g = '<g class="hq" fill="none" stroke="#1d3f8a" stroke-linecap="round">'
    ring = sorted(list(pts.values()), key=lambda p: math.atan2(p[1] - HQ[1], p[0] - HQ[0]))
    g += '<path d="M %s Z" stroke-width="1" stroke-dasharray="2 4" opacity=".7"/>' % ' L '.join('%d %d' % p for p in ring)
    for a, b in PAIRS:
        (x0, y0), (x1, y1) = pts[a], pts[b]
        g += '<path d="M %d %d L %d %d" stroke-width="2.2"/>' % (x0, y0, x1, y1)
    g += ('<g transform="translate(%d %d)"><circle r="9" fill="#f6ecd0" stroke="#1d3f8a" stroke-width="2.4"/><path d="M-5 0 H5 M0 -5 V5" stroke-width="2"/>'
          '<text x="13" y="4" font-family="Georgia, serif" font-size="11" font-weight="700" fill="#fff" stroke="#1d3f8a" stroke-width="3" paint-order="stroke">The Hawk\'s home</text></g></g>' % HQ)
    return g


def codes_layer():
    g = '<g font-family="Georgia, serif" font-size="13" font-weight="700" fill="#fff" stroke="#1a120c" stroke-width="3" paint-order="stroke">'
    for code, pl in zip(P.CODES, P.PIECES):
        x, y = P.anchor(pl)
        g += '<text x="%.0f" y="%.0f">%s</text>' % (x, y, code)
    return g + '</g>'


def base_uri():
    return 'data:image/jpeg;base64,' + base64.b64encode(open(BASE, 'rb').read()).decode()


def map_svg(classes='', cut=True, hq='none'):
    inner = ('<image href="%s" x="0" y="0" width="%d" height="%d" preserveAspectRatio="none"/>' % (base_uri(), W, H)
             + (cut_layer() if cut else '') + bg_layer() + ('' if hq == 'none' else hq_layer() if hq == 'show' else '<g class="hqwrap">' + hq_layer() + '</g>')
             + '<g class="dots">' + dots_layer() + star_layer() + '</g><g class="codes">' + codes_layer() + '</g>')
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" class="%s" role="img" aria-label="Map of the western lands with six dots and cut lines">'
            '<g>%s</g><rect x="1" y="1" width="%d" height="%d" fill="none" stroke="#2a1d14" stroke-width="2"/></svg>' % (W, H, classes, inner, W - 2, H - 2))


def contents():
    rows = []
    for code, pl in zip(P.CODES, P.PIECES):
        what = []
        if P.inside(BG, pl): what.append("Baldur's Gate (you are here)")
        for s in SITES:
            if P.inside(s['dot'], pl): what.append('%s dot (%s)' % (s['wonder'], s['region']))
        if P.inside(STAR['dot'], pl): what.append('The Star (inked on every copy)')
        rows.append((code, '; '.join(what) if what else 'Land and sea only'))
    return rows


# ---------- print pages
def print_html():
    css = '''@page{size:Letter landscape;margin:0.3in}*{box-sizing:border-box}html,body{margin:0;background:#fff;color:#000}
body{font:10pt/1.35 Georgia,serif}.pg{width:10.4in;height:7.9in;page-break-after:always;break-after:page;position:relative}.pg:last-child{page-break-after:auto}
svg{width:9.9in;height:auto;display:block}.d-plain,.d-name{display:none}
h1{font:800 18pt Georgia,serif;margin:0 0 4px;border-bottom:3px solid #000}h2{font:800 11pt system-ui;letter-spacing:.08em;text-transform:uppercase;margin:10px 0 3px}
table{width:100%;border-collapse:collapse;font-size:9.4pt}th{text-align:left;font:700 8pt system-ui;border-bottom:2px solid #000;padding:2px 4px;background:#eee}td{border-bottom:1px solid #999;padding:3px 4px;vertical-align:top}
.note{font:italic 9pt system-ui;color:#333}.sm{font-size:9.4pt}'''
    p1 = '<div class="pg">' + map_svg('print') + '<div class="note">Player map. Print on letter, landscape, in color. Cut along the red dashed lines into ten pieces. The numbers in the corners are piece numbers. The Star is already marked. Do not tell the table what the dots mean.</div></div>'
    p2 = '<div class="pg">' + map_svg('print dmmap', hq='show') + '<div class="note">DM copy (do not hand out). Blue lines join each dot to its partner across the Hawk\'s home. The three lines cross at one spot. Partners: Star and Seed, Vial and Hammer, Horn and Song.</div></div>'
    rows = ''.join('<tr><td><b>%s</b></td><td>%s</td></tr>' % r for r in contents())
    houses = ''.join('<tr><td>%s</td><td>%s</td><td>%s</td></tr>' % (s['wonder'], s['listing'], html.escape(s['region'])) for s in SITES)
    s3 = ' and '.join(P.S3)
    p3 = ('<div class="pg"><h1>Wonder Map: DM key (do not hand out)</h1><table><tr><th style="width:10%%">Piece</th><th>What is on it</th></tr>' + rows + '</table>'
          '<h2>Who points to what</h2><table><tr><th>Wonder</th><th>House whose lead points at it</th><th>Placeholder place (open; change freely)</th></tr>' + houses + '</table>'
          '<h2>How the map works</h2><div class="sm"><ul><li><b>Session 3.</b> Whichever house the party clears first gives the same two pieces: %s (in room 1 and in the finale; you choose which is which). Piece %s shows Baldur\'s Gate, so the table sees where home is. Piece %s shows the dark ring in the northern desert. Later houses give any two pieces you like. The pieces are not tied to a house.</li>'
          '<li>Use the Wonder Map Reveal artifact to turn pieces over as they are found. Keep the other eight in an envelope.</li>'
          '<li><b>The ring.</b> The six dots (five Wonders plus the Star) sit around one point, the Hawk\'s home (GM only). Each dot has a partner exactly opposite it across that point. Join the partners and the three lines cross at one spot. A line needs both of its dots found. The Star is on every copy. The glyph in each dot matches the ring of six marks at the Lantern House: spiral = Horn, diamond = Vial, triangle = Seed, wave = Song, cross = Hammer, circle with a dot = Star. The matches are placeholders.</li>'
          '<li>The dots are where each Wonder is or was. The players decide what each dot means. You decide later. The base is a 640 by 480 image, so it prints soft. Bryan\'s receipt book lists all five addresses with "two pieces, guarded."</li>'
          '<li>Printing tip: print in color, cut once, sort by number.</li></ul></div></div>') % (s3, P.S3[0], P.S3[1])
    return '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Wonder Map</title><style>' + css + '</style></head><body>' + p1 + p2 + p3 + '</body></html>'


# ---------- artifact viewer (DM reference)
def viewer_html():
    rows = ''.join('<tr data-site="%d"><td><span class="gl">%s</span></td><td><b>%s</b></td><td>%s</td><td>%s</td></tr>' % (
        s['n'], '<svg viewBox="-9 -9 18 18" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">%s</svg>' % GLYPHS[s['glyph']],
        html.escape(s['wonder']), html.escape(s['listing']), html.escape(s['region'])) for s in SITES)
    prow = ''.join('<tr><td><b>%s</b></td><td>%s</td></tr>' % r for r in contents())
    return '''<title>Wonder Map</title>
<meta name="claude:viewport-fit-sides" content="cover">
<style>
/* Layout: one parchment map as the figure, a small control strip above it, and the DM key tables below. */
:root{--bg:#f4f2ee;--fg:#241d17;--muted:#6a5f54;--line:#d8d0c3;--panel:#fbfaf7;--accent:#a3231b;--accent-ink:#ffffff}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]){--bg:#1b1713;--fg:#efe7da;--muted:#a79a89;--line:#3a322a;--panel:#241f19;--accent:#e0705f;--accent-ink:#1b1713;color-scheme:dark}}
:root[data-theme="dark"]{--bg:#1b1713;--fg:#efe7da;--muted:#a79a89;--line:#3a322a;--panel:#241f19;--accent:#e0705f;--accent-ink:#1b1713;color-scheme:dark}
body{background:var(--bg);color:var(--fg);font:15px/1.5 "Inter",system-ui,sans-serif;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px));padding-block:20px 40px}
.wrap{max-width:1040px;margin:0 auto;display:flex;flex-direction:column;gap:16px}
h1{font:700 28px/1.15 Georgia,"Times New Roman",serif;margin:0;text-wrap:balance}
.sub{color:var(--muted);max-width:68ch;margin:4px 0 0}
.bar{display:flex;flex-wrap:wrap;gap:10px 22px;align-items:center;background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:10px 14px}
.bar label{display:flex;gap:6px;align-items:center;cursor:pointer;min-width:0}
.bar .grp{display:flex;gap:12px;align-items:center;flex-wrap:wrap}
.bar .t{font:600 11px/1 system-ui;letter-spacing:.08em;text-transform:uppercase;color:var(--muted)}
input{accent-color:var(--accent)}
.fig{overflow-x:auto;border:1px solid var(--line);border-radius:10px;background:var(--panel)}
.fig svg{display:block;width:100%;min-width:640px;height:auto}
.fig svg .d-plain,.fig svg .d-name{display:none}
.fig svg .codes{display:none}
.fig.s-plain .d-plain{display:inline}.fig.s-glyph .d-glyph{display:inline}.fig.s-name .d-name{display:inline}
.fig.s-plain .d-glyph,.fig.s-plain .d-name,.fig.s-glyph .d-plain,.fig.s-glyph .d-name,.fig.s-name .d-plain,.fig.s-name .d-glyph{display:none}
.fig.c-codes svg .codes{display:inline}.fig.c-nocut svg g[stroke-dasharray]{display:none}
.fig svg .hqwrap{display:none}.fig.c-hq svg .hqwrap{display:inline}
.tbl{overflow-x:auto;border:1px solid var(--line);border-radius:10px;background:var(--panel)}
table{border-collapse:collapse;width:100%;min-width:560px;font-size:14px}
th{font:600 11px/1 system-ui;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);text-align:left;padding:10px 12px;border-bottom:1px solid var(--line)}
td{padding:9px 12px;border-bottom:1px solid var(--line);vertical-align:top}tr:last-child td{border-bottom:0}
.gl{color:var(--accent);display:inline-block}
.notes{color:var(--muted);font-size:14px;max-width:72ch;display:flex;flex-direction:column;gap:8px}.notes b{color:var(--fg)}
:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
</style>
<div class="wrap">
<header><h1>Wonder Map</h1><p class="sub">One map of the western lands, cut into ten irregular pieces. Any two pieces can be found in any session. The Star is already marked. To show pieces one at a time at the table, use the Wonder Map Reveal.</p></header>
<div class="bar" role="group" aria-label="Map options">
<div class="grp"><span class="t">Dots</span>
<label><input type="radio" name="ds" value="plain" id="ds-plain"> Plain</label>
<label><input type="radio" name="ds" value="glyph" id="ds-glyph" checked> Marks</label>
<label><input type="radio" name="ds" value="name" id="ds-name"> Wonder names</label></div>
<div class="grp"><label><input type="checkbox" id="cut" checked> Cut lines</label>
<label><input type="checkbox" id="codes" checked> Piece numbers</label>
<label><input type="checkbox" id="hq"> Hawk\'s home and lines (DM)</label></div>
</div>
<div class="fig s-glyph c-codes" id="fig">''' + map_svg('', hq='toggle') + '''</div>
<div class="tbl"><table><tr><th>Piece</th><th>What is on it</th></tr>''' + prow + '''</table></div>
<div class="tbl"><table><tr><th>Mark</th><th>Wonder</th><th>House whose lead points at it</th><th>Placeholder place (open)</th></tr>''' + rows + '''<tr><td><span class="gl"><svg viewBox="-9 -9 18 18" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">''' + GLYPHS['circle'] + '''</svg></span></td><td><b>The Star</b></td><td>(none)</td><td>The far north, at the North Pole edge. Already inked.</td></tr></table></div>
<div class="notes">
<p><b>Session 3.</b> The first house the party clears gives the same two pieces, ''' + ' and '.join(P.S3) + ''': Baldur\'s Gate and the dark ring in the northern desert. Later houses give any two pieces you like.</p>
<p><b>The ring.</b> The six dots (five Wonders plus the Star at the North Pole) sit around the Hawk\'s home, GM only. Turn on the blue lines to see each dot joined to its partner. They cross at one spot. A line needs both of its dots found.</p>
<p><b>The marks</b> match the ring of six at the Lantern House. Spiral is the Horn, diamond the Vial, triangle the Seed, wave the Song, cross the Hammer, and a circle with a dot the Star. These matches are placeholders.</p>
<p><b>To print:</b> use the PDF version of this map, which has the cut lines at full page size.</p>
</div></div>
<script>
(function(){
  var fig=document.getElementById('fig');
  function sync(){
    var ds=document.querySelector('input[name=ds]:checked').value;
    fig.classList.remove('s-plain','s-glyph','s-name');fig.classList.add('s-'+ds);
    fig.classList.toggle('c-codes',document.getElementById('codes').checked);
    fig.classList.toggle('c-hq',document.getElementById('hq').checked);
    fig.classList.toggle('c-nocut',!document.getElementById('cut').checked);
  }
  document.querySelectorAll('input').forEach(function(e){e.addEventListener('change',sync)});
  sync();
})();
</script>
'''

if __name__ == '__main__':
    open('props/session-3/wonder-map-print.html', 'w').write(print_html())
    open('props/session-3/wonder-map-viewer.html', 'w').write(viewer_html())
    print('ok', P.S3)
