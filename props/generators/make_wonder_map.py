"""Wonder Map: one map of the western continent, cut into 10 pieces (2 per listing).
Each pair of pieces is joined along a jagged seam that runs through one dot.
Run from the repo root: python3 -I props/generators/make_wonder_map.py
Outputs: props/session-3/wonder-map-print.html (print, 2 pages) and props/session-3/wonder-map-viewer.html (artifact page).
The geography is an original sketch. Dot meanings are placeholders and stay open at the table."""
import math, random, html

W, H = 1000, 700
COLS = [0, 200, 400, 600, 800, 1000]
# listing, wonder, code, dot (x, y), glyph key, placeholder region note
SITES = [
    dict(n=1, listing='Thimble Cottage', wonder='The Vial', dot=(95, 430), glyph='diamond', region='Western sea island (Evermeet area), a place near the Feywild'),
    dict(n=2, listing='Cloud-Moored Teahouse', wonder='The Song', dot=(255, 290), glyph='wave', region='Open water west of the Sword Coast'),
    dict(n=3, listing='Skyglass Tower', wonder='The Seed', dot=(500, 250), glyph='triangle', region='A forest (High Forest area)'),
    dict(n=4, listing='Lantern House', wonder='The Horn', dot=(720, 205), glyph='spiral', region='The desert to the east (where the Hawk goes)'),
    dict(n=5, listing='Upside-Down House', wonder='The Hammer', dot=(885, 335), glyph='cross', region='Unmarked eastern mountains'),
]
GLYPHS = {
    'circle': '<circle r="5"/><circle r="1.4" fill="#2a1d14"/>',
    'triangle': '<path d="M-6 5 L0 -6 L6 5 Z"/>',
    'spiral': '<path d="M0 0 C3 0 3 -4 0 -4 C-6 -4 -6 5 2 5 C9 5 9 -7 -2 -8"/>',
    'wave': '<path d="M-7 0 C-4 -5 -2 -5 0 0 C2 5 4 5 7 0"/>',
    'cross': '<path d="M0 -7 V7 M-7 0 H7"/>',
    'diamond': '<path d="M0 -7 L6 0 L0 7 L-6 0 Z"/>',
}

def smooth_closed(pts):
    n = len(pts)
    mids = [((pts[i][0] + pts[(i + 1) % n][0]) / 2, (pts[i][1] + pts[(i + 1) % n][1]) / 2) for i in range(n)]
    d = 'M %.1f %.1f ' % mids[-1]
    for i in range(n):
        d += 'Q %.1f %.1f %.1f %.1f ' % (pts[i][0], pts[i][1], mids[i][0], mids[i][1])
    return d + 'Z'

def jag(x0, y0, x1, y1, seed, amp=6.0, step=24.0, pin=None):
    rnd = random.Random(seed)
    L = math.hypot(x1 - x0, y1 - y0)
    n = max(2, int(L / step))
    nx, ny = -(y1 - y0) / L, (x1 - x0) / L
    pts = []
    for i in range(n + 1):
        t = i / n
        off = 0 if i in (0, n) else rnd.uniform(-amp, amp)
        if pin is not None:
            off *= min(1.0, abs(t - pin) / 0.07)
        pts.append((x0 + (x1 - x0) * t + nx * off, y0 + (y1 - y0) * t + ny * off))
    return pts

def poly(pts):
    return 'M ' + ' L '.join('%.1f %.1f' % p for p in pts)

# ---------- geography (original sketch)
COAST = [(300, -10), (1010, -10), (1010, 585), (900, 578), (800, 592), (700, 572), (620, 556), (540, 548), (482, 520), (432, 482),
         (394, 442), (358, 402), (334, 360), (340, 320), (320, 282), (306, 244), (312, 206), (296, 172), (322, 138), (298, 100), (312, 60), (296, 24)]
ISLES = [
    [(105, 215), (135, 200), (165, 215), (172, 245), (145, 268), (112, 255)],
    [(60, 285), (88, 275), (104, 295), (86, 316), (62, 310)],
    [(62, 410), (96, 398), (128, 412), (126, 440), (98, 456), (66, 442)],
]

def trees(cx, cy, rx, ry, n, seed):
    rnd = random.Random(seed); out = ''
    for _ in range(n):
        a = rnd.uniform(0, 6.283); r = math.sqrt(rnd.random())
        x, y = cx + rx * r * math.cos(a), cy + ry * r * math.sin(a)
        out += '<path d="M%.1f %.1f l-4 8 h8 z M%.1f %.1f v3"/>' % (x, y - 7, x, y + 1)
    return out

def peaks(pts, size=11):
    out = ''
    for x, y in pts:
        out += '<path d="M%.1f %.1f L%.1f %.1f L%.1f %.1f Z"/><path d="M%.1f %.1f L%.1f %.1f" fill="none"/>' % (x - size, y + size * 0.8, x, y - size, x + size, y + size * 0.8, x, y - size, x + size * 0.45, y + size * 0.8)
    return out

def land_layers():
    g = '<rect width="%d" height="%d" fill="#9cb7c0"/>' % (W, H)
    # sea texture
    rnd = random.Random(3)
    for _ in range(70):
        x, y = rnd.uniform(0, 300), rnd.uniform(0, H)
        g += '<path d="M%.0f %.0f q6 -4 12 0 q6 4 12 0" fill="none" stroke="#7f9faa" stroke-width="1"/>' % (x, y)
    for _ in range(50):
        x, y = rnd.uniform(0, W), rnd.uniform(600, H)
        g += '<path d="M%.0f %.0f q6 -4 12 0 q6 4 12 0" fill="none" stroke="#7f9faa" stroke-width="1"/>' % (x, y)
    g += '<path d="%s" fill="#e6d7a8" stroke="#4a3a28" stroke-width="2.6" stroke-linejoin="round"/>' % smooth_closed(COAST)
    for isle in ISLES:
        g += '<path d="%s" fill="#e6d7a8" stroke="#4a3a28" stroke-width="2.2"/>' % smooth_closed(isle)
    # desert
    g += '<path d="%s" fill="#ecd9a0" stroke="#b79a52" stroke-width="1.4" stroke-dasharray="2 5"/>' % smooth_closed([(610, 130), (700, 112), (800, 128), (856, 190), (840, 270), (740, 296), (650, 270), (604, 200)])
    rnd = random.Random(8)
    for _ in range(120):
        x, y = rnd.uniform(620, 840), rnd.uniform(130, 285)
        g += '<circle cx="%.0f" cy="%.0f" r="1" fill="#b79a52"/>' % (x, y)
    # river (Baldur's Gate to the east)
    g += '<path d="M 336 356 C 400 336 450 352 520 334 S 600 356 640 340" fill="none" stroke="#6f95a3" stroke-width="3" stroke-linecap="round"/>'
    # forests
    g += '<g fill="none" stroke="#3b5a32" stroke-width="1.3" stroke-linecap="round">' + trees(490, 252, 74, 46, 34, 1) + trees(690, 392, 58, 30, 20, 2) + trees(590, 480, 40, 24, 10, 4) + '</g>'
    # mountains
    g += '<g fill="#d8caa0" stroke="#4a3a28" stroke-width="1.3" stroke-linejoin="round">' + peaks([(340 + i * 38, 32 + (i % 3) * 8) for i in range(17)], 11) + peaks([(392, 242), (404, 262), (390, 280), (408, 296), (386, 300)], 11) + peaks([(842, 318), (866, 330), (890, 316), (914, 336), (938, 322), (860, 358), (888, 372), (916, 362)], 12) + '</g>'
    return g

def labels():
    s = '<g font-family="Georgia, serif" fill="#2a1d14">'
    def t(x, y, txt, size=13, style='italic', anchor='middle', rot=0, op=0.85, ls=0):
        return '<text x="%s" y="%s" font-size="%s" font-style="%s" text-anchor="%s" opacity="%s" letter-spacing="%s" transform="rotate(%s %s %s)">%s</text>' % (x, y, size, style, anchor, op, ls, rot, x, y, html.escape(txt))
    s += t(205, 345, 'Sea of Swords', 15, ls=3, rot=-8) + t(120, 585, 'The Trackless Sea', 15, ls=3) + t(760, 640, 'The Shining Sea', 15, ls=3)
    s += t(660, 14, 'Spine of the World', 12, ls=4, style='normal')
    s += t(740, 212, 'Anauroch', 14, ls=5, style='normal', op=0.6) if False else ''
    s += t(740, 260, 'Anauroch', 14, ls=5, style='normal', op=0.6)
    s += t(486, 318, 'High Forest', 12) + t(690, 420, 'Cormanthor', 12) + t(445, 118, 'Icewind Dale', 12)
    s += t(135, 192, 'Moonshae Isles', 12) + t(96, 478, 'Evermeet', 12)
    s += t(900, 394, 'unmarked mountains', 11, op=0.6)
    s += t(470, 450, 'Amn', 12, style='normal') + t(540, 526, 'Calimshan', 12, style='normal') + t(780, 470, 'Cormyr', 12, style='normal')
    s += '</g>'
    cities = [('Luskan', 322, 172, 'end'), ('Neverwinter', 318, 215, 'end'), ('Waterdeep', 324, 262, 'end'), ("Baldur's Gate", 336, 354, 'end'), ('Silverymoon', 505, 95, 'start')]
    s += '<g font-family="Georgia, serif" fill="#2a1d14" font-size="12">'
    for n, x, y, a in cities:
        dx = -8 if a == 'end' else 8
        s += '<rect x="%s" y="%s" width="7" height="7" fill="#4a3a28"/><text x="%s" y="%s" text-anchor="%s">%s</text>' % (x - 3.5, y - 3.5, x + dx, y + 4, a, html.escape(n))
    s += '</g>'
    # compass rose
    s += ('<g transform="translate(70 80)" stroke="#2a1d14" fill="none" stroke-width="1.6"><circle r="30" opacity=".5"/>'
          '<path d="M0 -40 L6 -6 L0 0 L-6 -6 Z" fill="#2a1d14"/><path d="M0 40 L6 6 L0 0 L-6 6 Z"/><path d="M-40 0 L-6 -6 L0 0 L-6 6 Z"/><path d="M40 0 L6 -6 L0 0 L6 6 Z"/>'
          '<text x="-4" y="-46" font-size="13" font-family="Georgia" fill="#2a1d14" stroke="none">N</text></g>')
    return s

# ---------- cut geometry
def seams():
    out = {}
    out['v'] = [jag(x, 0, x, H, seed=40 + i, amp=7, step=26) for i, x in enumerate(COLS[1:-1])]
    out['h'] = []
    for i, s in enumerate(SITES):
        x0, x1 = COLS[i], COLS[i + 1]
        t = (s['dot'][0] - x0) / (x1 - x0)
        out['h'].append(jag(x0, s['dot'][1], x1, s['dot'][1], seed=60 + i, amp=7, step=22, pin=t))
    return out

def cut_layer(sm):
    g = '<g fill="none" stroke="#a3231b" stroke-width="2" stroke-dasharray="7 5" stroke-linecap="round" stroke-linejoin="round">'
    for p in sm['v']: g += '<path d="%s"/>' % poly(p)
    for p in sm['h']: g += '<path d="%s"/>' % poly(p)
    g += '</g>'
    return g

def dots_layer():
    g = ''
    for s in SITES:
        x, y = s['dot']
        g += ('<g transform="translate(%d %d)" data-site="%d">'
              '<g class="d-plain"><circle r="9" fill="#a3231b" stroke="#2a1d14" stroke-width="2"/></g>'
              '<g class="d-glyph"><circle r="14" fill="#f6ecd0" stroke="#a3231b" stroke-width="2.4"/>'
              '<g fill="none" stroke="#2a1d14" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">%s</g></g>'
              '<g class="d-name"><circle r="9" fill="#a3231b" stroke="#2a1d14" stroke-width="2"/>'
              '<text x="14" y="-12" font-family="Georgia, serif" font-size="14" font-weight="700" fill="#2a1d14" stroke="#f6ecd0" stroke-width="3" paint-order="stroke">%s</text></g></g>'
              % (x, y, s['n'], GLYPHS[s['glyph']], html.escape(s['wonder'])))
    return g

def codes_layer():
    g = '<g font-family="Georgia, serif" font-size="15" font-weight="700" fill="#a3231b" stroke="#f6ecd0" stroke-width="3" paint-order="stroke">'
    for i, s in enumerate(SITES):
        x0, x1 = COLS[i], COLS[i + 1]; ys = s['dot'][1]
        cx = x0 + 22
        g += '<text x="%d" y="%d">%dA</text><text x="%d" y="%d">%dB</text>' % (cx, 28 if i != 3 else 28, s['n'], cx, H - 14, s['n'])
    return g + '</g>'

def names_layer():
    g = '<g font-family="Georgia, serif" font-size="11" fill="#a3231b" stroke="#f6ecd0" stroke-width="3" paint-order="stroke" font-style="italic">'
    for i, s in enumerate(SITES):
        g += '<text x="%d" y="%d">%s</text>' % (COLS[i] + 22, 44, html.escape(s['listing']))
    return g + '</g>'

def map_svg(classes='', cut=True):
    sm = seams()
    inner = land_layers() + labels() + (cut_layer(sm) if cut else '') + '<g class="dots">' + dots_layer() + '</g><g class="codes">' + codes_layer() + '</g><g class="names">' + names_layer() + '</g>'
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" class="%s" role="img" aria-label="Map of the western continent with five dots on cut lines">'
            '<defs><clipPath id="mapclip"><rect width="%d" height="%d"/></clipPath></defs><g clip-path="url(#mapclip)">%s</g>'
            '<rect x="2" y="2" width="%d" height="%d" fill="none" stroke="#2a1d14" stroke-width="4"/></svg>' % (W, H, classes, W, H, inner, W - 4, H - 4))

# ---------- print pages
def print_html():
    css = '''@page{size:Letter landscape;margin:0.3in}*{box-sizing:border-box}html,body{margin:0;background:#fff;color:#000}
body{font:10pt/1.35 Georgia,serif}.pg{width:10.4in;height:7.9in;page-break-after:always;break-after:page;position:relative}.pg:last-child{page-break-after:auto}
svg{width:10.4in;height:auto;display:block}.d-plain,.d-name{display:none}.names{display:none}
h1{font:800 18pt Georgia,serif;margin:0 0 4px;border-bottom:3px solid #000}h2{font:800 11pt system-ui;letter-spacing:.08em;text-transform:uppercase;margin:10px 0 3px}
table{width:100%;border-collapse:collapse;font-size:9.4pt}th{text-align:left;font:700 8pt system-ui;border-bottom:2px solid #000;padding:2px 4px;background:#eee}td{border-bottom:1px solid #999;padding:3px 4px;vertical-align:top}
.note{font:italic 9pt system-ui;color:#333}.sm{font-size:9.4pt}'''
    p1 = '<div class="pg">' + map_svg('print') + '<div class="note">Print on letter, landscape. Cut along the red dashed lines into ten pieces. The codes 1A to 5B in the corners tell you which listing each piece belongs to. Do not tell the table what the dots mean.</div></div>'
    rows = ''.join('<tr><td><b>%d</b></td><td>%s</td><td>%dA (top), %dB (bottom)</td><td>%s</td><td>%s</td></tr>' % (s['n'], s['listing'], s['n'], s['n'], s['wonder'], s['region']) for s in SITES)
    p2 = ('<div class="pg"><h1>Wonder Map: DM key (do not hand out)</h1><table><tr><th>No.</th><th>Listing</th><th>Pieces</th><th>Dot</th><th>Placeholder place (open; change freely)</th></tr>' + rows + '</table>'
          '<h2>How to use it</h2><div class="sm"><ul><li>Piece A is the room 1 reward. Piece B is the finale reward. Each pair joins along a jagged seam, and the dot sits on the seam, so it is half on each piece and only closes when the two are held together.</li>'
          '<li>The glyph in each dot matches the ring of six marks drawn at the Lantern House: spiral = Horn, diamond = Vial, triangle = Seed, wave = Song, cross = Hammer. The Star (a circle with a dot) is not on this map. The glyph-to-Wonder match is a placeholder.</li>'
          '<li>A pair of pieces shows one vertical strip of the whole map. The players choose what the dot means. You decide later.</li>'
          '<li>Bryan\'s receipt book lists all five addresses with "two pieces, guarded." The four listings the party does not clear keep their pieces.</li>'
          '<li>Printing tip: print the map in color, cut once, sort pieces by code, and keep the other eight in an envelope.</li></ul></div></div>')
    return '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Wonder Map</title><style>' + css + '</style></head><body>' + p1 + p2 + '</body></html>'

# ---------- artifact viewer
def viewer_html():
    rows = ''.join('<tr data-site="%d"><td><span class="gl">%s</span></td><td><b>%s</b></td><td>%dA and %dB</td><td>%s</td><td>%s</td></tr>' % (
        s['n'], '<svg viewBox="-9 -9 18 18" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">%s</svg>' % GLYPHS[s['glyph']],
        html.escape(s['listing']), s['n'], s['n'], html.escape(s['wonder']), html.escape(s['region'])) for s in SITES)
    return '''<title>Wonder Map</title>
<meta name="claude:viewport-fit-sides" content="cover">
<style>
/* Layout: one parchment map as the figure, a small control strip above it, and a DM key table below. */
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
select,input{accent-color:var(--accent)}
select{background:var(--bg);color:var(--fg);border:1px solid var(--line);border-radius:6px;padding:4px 8px;font:inherit}
.fig{overflow-x:auto;border:1px solid var(--line);border-radius:10px;background:var(--panel)}
.fig svg{display:block;width:100%;min-width:640px;height:auto}
.fig svg .d-plain,.fig svg .d-name{display:none}
.fig svg .codes,.fig svg .names{display:none}
.fig.s-plain .d-plain{display:inline}.fig.s-glyph .d-glyph{display:inline}.fig.s-name .d-name{display:inline}
.fig.s-plain .d-glyph,.fig.s-plain .d-name,.fig.s-glyph .d-plain,.fig.s-glyph .d-name,.fig.s-name .d-plain,.fig.s-name .d-glyph{display:none}
.fig.c-codes svg .codes{display:inline}.fig.c-names svg .names{display:inline}.fig.c-nocut svg g[stroke-dasharray]{display:none}
.fig.hl svg g[data-site]{opacity:.25}.fig.hl svg g[data-site].on{opacity:1}
.tbl{overflow-x:auto;border:1px solid var(--line);border-radius:10px;background:var(--panel)}
table{border-collapse:collapse;width:100%;min-width:640px;font-size:14px}
th{font:600 11px/1 system-ui;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);text-align:left;padding:10px 12px;border-bottom:1px solid var(--line)}
td{padding:9px 12px;border-bottom:1px solid var(--line);vertical-align:top}tr:last-child td{border-bottom:0}
tr.on td{background:color-mix(in srgb,var(--accent) 10%,transparent)}
.gl{color:var(--accent);display:inline-block}
.notes{color:var(--muted);font-size:14px;max-width:72ch;display:flex;flex-direction:column;gap:8px}.notes b{color:var(--fg)}
:focus-visible{outline:2px solid var(--accent);outline-offset:2px}
</style>
<div class="wrap">
<header><h1>Wonder Map</h1><p class="sub">One map of the western lands, cut into ten pieces. Each listing holds two of them, and each pair joins along a seam that runs through one dot. For the DM only.</p></div>
<div class="bar" role="group" aria-label="Map options">
<div class="grp"><span class="t">Dots</span>
<label><input type="radio" name="ds" value="plain" id="ds-plain"> Plain</label>
<label><input type="radio" name="ds" value="glyph" id="ds-glyph" checked> Marks</label>
<label><input type="radio" name="ds" value="name" id="ds-name"> Wonder names</label></div>
<div class="grp"><label><input type="checkbox" id="cut" checked> Cut lines</label>
<label><input type="checkbox" id="codes" checked> Piece codes</label>
<label><input type="checkbox" id="names"> Listing names</label></div>
<div class="grp"><label for="hl" class="t">Show pair</label>
<select id="hl"><option value="">All</option><option value="1">1. Thimble Cottage</option><option value="2">2. Cloud-Moored Teahouse</option><option value="3">3. Skyglass Tower</option><option value="4">4. Lantern House</option><option value="5">5. Upside-Down House</option></select></div>
</div>
<div class="fig s-glyph c-codes" id="fig">''' + map_svg('') + '''</div>
<div class="tbl"><table><tr><th>Mark</th><th>Listing</th><th>Pieces</th><th>Dot</th><th>Placeholder place (open)</th></tr>''' + rows + '''</table></div>
<div class="notes">
<p><b>How it works.</b> Piece A is the room 1 reward and piece B is the finale reward. The dot sits on the seam, so it is half on each piece and only closes when the two are held together.</p>
<p><b>The marks</b> match the ring of six at the Lantern House. Spiral is the Horn, diamond the Vial, triangle the Seed, wave the Song, and cross the Hammer. The Star is not on this map. These matches and the places are placeholders and stay open.</p>
<p><b>To print:</b> use the PDF version of this map, which has the cut lines at full page size.</p>
</div></div>
<script>
(function(){
  var fig=document.getElementById('fig');
  function sync(){
    var ds=document.querySelector('input[name=ds]:checked').value;
    fig.classList.remove('s-plain','s-glyph','s-name');fig.classList.add('s-'+ds);
    fig.classList.toggle('c-codes',document.getElementById('codes').checked);
    fig.classList.toggle('c-names',document.getElementById('names').checked);
    fig.classList.toggle('c-nocut',!document.getElementById('cut').checked);
    var hl=document.getElementById('hl').value;fig.classList.toggle('hl',!!hl);
    fig.querySelectorAll('g[data-site]').forEach(function(g){g.classList.toggle('on',g.getAttribute('data-site')===hl)});
    document.querySelectorAll('tr[data-site]').forEach(function(r){r.classList.toggle('on',r.getAttribute('data-site')===hl)});
  }
  document.querySelectorAll('input,select').forEach(function(e){e.addEventListener('change',sync)});
  sync();
})();
</script>
'''

if __name__ == '__main__':
    open('props/session-3/wonder-map-print.html', 'w').write(print_html())
    open('props/session-3/wonder-map-viewer.html', 'w').write(viewer_html())
    print('ok')
