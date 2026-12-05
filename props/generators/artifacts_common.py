"""Shared head, tokens and helpers for the Session 3 Claude Artifacts (no doctype: the platform wraps the page)."""
import base64, io, os
from PIL import Image

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'session-3', 'assets', 'print'))
_c = {}


def data_uri(name, width=1000, q=72):
    key = (name, width, q)
    if key not in _c:
        im = Image.open(os.path.join(ROOT, name + '.jpg')).convert('RGB')
        if im.width > width:
            im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
        b = io.BytesIO()
        im.save(b, 'JPEG', quality=q, optimize=True)
        _c[key] = 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
    return _c[key]


TOKENS = '''
/* Layout: a working table tool. One column on a phone, side-by-side on a tablet. */
:root{--bg:#f1f4f3;--panel:#ffffff;--ink:#1a2524;--muted:#5a6967;--line:#d0d9d7;--accent:#1d6f6a;--accent-ink:#ffffff;--brass:#9a6a14;--good:#2b7a4b;--warn:#a3392b;--soft:#e4eeec;
--gold:#d9a620;--silver:#b8c2c8;--charcoal:#444d52;--font-body:"Inter",system-ui,-apple-system,"Segoe UI",sans-serif;--font-head:"Fraunces",Georgia,"Times New Roman",serif}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#0f1514;--panel:#172120;--ink:#e5eeec;--muted:#9eb0ad;--line:#2a3836;--accent:#5ec2b9;--accent-ink:#06201d;--brass:#e0b04c;--good:#6fcf97;--warn:#f08f7f;--soft:#1d2b29;--gold:#e0b030;--silver:#a9b6bd;--charcoal:#3a4448;color-scheme:dark}}
:root[data-theme="dark"]{--bg:#0f1514;--panel:#172120;--ink:#e5eeec;--muted:#9eb0ad;--line:#2a3836;--accent:#5ec2b9;--accent-ink:#06201d;--brass:#e0b04c;--good:#6fcf97;--warn:#f08f7f;--soft:#1d2b29;--gold:#e0b030;--silver:#a9b6bd;--charcoal:#3a4448;color-scheme:dark}
*{box-sizing:border-box}
body{background:var(--bg);color:var(--ink);font:15px/1.5 var(--font-body);padding-block:12px;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}
.wrap{max-width:1100px;margin:0 auto}
h1,h2,h3{font-family:var(--font-head);text-wrap:balance;margin:0}
h1{font-size:1.7rem;line-height:1.15}h2{font-size:1.25rem;margin-bottom:6px}h3{font-size:1.05rem}
.eyebrow{font-size:.72rem;letter-spacing:.14em;text-transform:uppercase;color:var(--brass);font-weight:700;margin:0 0 4px}
.lede{color:var(--muted);max-width:68ch;margin:6px 0 0}
.tabs{display:flex;gap:6px;flex-wrap:wrap;margin:14px 0}
.tab{border:1px solid var(--line);background:var(--panel);color:var(--ink);padding:8px 14px;border-radius:8px;cursor:pointer;font:600 .92rem var(--font-body)}
.tab[aria-selected="true"]{background:var(--accent);color:var(--accent-ink);border-color:var(--accent)}
.tab small{display:block;font-weight:500;opacity:.8;font-size:.72rem}
button{font:inherit}.btn{border:1px solid var(--line);background:var(--panel);color:var(--ink);padding:7px 12px;border-radius:8px;cursor:pointer;font-weight:600;font-size:.88rem}
.btn:hover{border-color:var(--accent)}.btn.primary{background:var(--accent);color:var(--accent-ink);border-color:var(--accent)}.btn.warn{color:var(--warn)}
.btn:disabled{opacity:.45;cursor:default}
:focus-visible{outline:3px solid var(--accent);outline-offset:2px}
.panel{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:14px 16px}
.row{display:flex;gap:8px;flex-wrap:wrap;align-items:center}
.muted{color:var(--muted)}.small{font-size:.82rem}
.read{border-left:4px solid var(--accent);background:var(--soft);padding:8px 14px;border-radius:0 8px 8px 0;font-style:italic;margin:10px 0}
.dm{border-left:4px solid var(--warn);background:var(--panel);padding:8px 14px;border-radius:0 8px 8px 0;margin:10px 0;border-top:1px solid var(--line);border-right:1px solid var(--line);border-bottom:1px solid var(--line)}
.dm b.l{display:block;font-size:.7rem;letter-spacing:.12em;text-transform:uppercase;color:var(--warn);margin-bottom:2px}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
'''

HEAD = ('<meta name="claude:viewport-fit-sides" content="cover">'
        '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
        '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,700&family=Inter:wght@400;500;600;700&display=swap">')


def page(title, css, body, js):
    return '<title>%s</title>%s<style>%s%s</style>%s<script>%s</script>' % (title, HEAD, TOKENS, css, body, js)
