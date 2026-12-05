"""HTML helpers for the Session 3 companion."""
import base64, os, html
E_ = html.escape
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'session-3', 'assets', 'web'))
_cache = {}


def uri(name):
    if name not in _cache:
        from PIL import Image
        import io
        im = Image.open(os.path.join(ROOT, name + '.jpg')).convert('RGB')
        cap = 1100 if name[:2] in ('I1', 'I2', 'I3', 'I4', 'I5', 'C3', 'H1', 'H2', 'H3', 'H4', 'H5') else 620
        if im.width > cap: im = im.resize((cap, round(im.height * cap / im.width)), Image.LANCZOS)
        b = io.BytesIO(); im.save(b, 'JPEG', quality=68, optimize=True, progressive=True)
        _cache[name] = 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
    return _cache[name]


def img(name, caption='', cls=''):
    if not os.path.exists(os.path.join(ROOT, name + '.jpg')):
        return '<figure class="pic %s"><div class="dm" data-l="IMAGE TO COME"><b>%s</b>: this image has not been added yet. %s</div></figure>' % (cls, E_(name), E_(caption))
    cap = '<figcaption>%s</figcaption>' % caption if caption else ''
    return '<figure class="pic %s"><img loading="lazy" alt="%s" src="%s">%s</figure>' % (cls, E_(caption or name), uri(name), cap)


def read(t):
    return '<div class="read">%s</div>' % t


def dm(t, label='DM ONLY'):
    return '<div class="dm" data-l="%s">%s</div>' % (label, t)


def rules(t):
    return '<div class="rules">%s</div>' % t


def dials(shorter, sillier, hotter):
    return '<div class="dial"><b>Shorter:</b> %s<br><b>Sillier:</b> %s<br><b>Hotter:</b> %s</div>' % (shorter, sillier, hotter)


def table(head, rows, cls=''):
    h = ''.join('<th>%s</th>' % x for x in head)
    r = ''.join('<tr>' + ''.join('<td>%s</td>' % c for c in row) + '</tr>' for row in rows)
    return '<div class="scroll"><table class="%s"><tr>%s</tr>%s</table></div>' % (cls, h, r)


def branch(rows):
    return '<div class="branch"><b>If the table goes a different way</b>' + table(['If they...', 'Then...'], rows) + '</div>'


def hints(*h):
    return '<div class="hints"><b>Hint ladder</b><ol>' + ''.join('<li>%s</li>' % x for x in h) + '</ol></div>'


def npc(name, image, role, want, voice, tic, secret, extra=''):
    pic = img(image, '', 'npcpic') if image else ''
    return ('<div class="npc">%s<div><h4>%s <span class="tag">%s</span></h4><p><b>Wants:</b> %s</p><p><b>Voice:</b> %s</p><p><b>Physical tic:</b> %s</p><p><b>Secret or knowledge:</b> %s</p>%s</div></div>'
            % (pic, name, role, want, voice, tic, secret, extra))


def sec(id_, title, body, open_=False, tag=''):
    return '<details class="sec" id="%s"%s><summary><span>%s</span>%s</summary><div class="inner">%s</div></details>' % (
        id_, ' open' if open_ else '', title, ('<span class="tag">%s</span>' % tag) if tag else '', body)
