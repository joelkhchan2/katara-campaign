"""Render 2014 Monster Manual stat blocks from the 5etools mirror subset as HTML."""
import json, re, html, os
HERE = os.path.dirname(__file__)
MM = {m['name']: m for m in json.load(open(os.path.join(HERE, 'mm_subset.json')))}
E_ = html.escape
SZ = {'T': 'Tiny', 'S': 'Small', 'M': 'Medium', 'L': 'Large', 'H': 'Huge', 'G': 'Gargantuan'}


def tags(t):
    t = t.replace('{@atk mw}', 'Melee Weapon Attack:').replace('{@atk rw}', 'Ranged Weapon Attack:')
    t = t.replace('{@atk mw,rw}', 'Melee or Ranged Weapon Attack:').replace('{@h}', 'Hit: ')
    t = re.sub(r'\{@hit (-?\d+)\}', lambda m: ('+' if int(m.group(1)) >= 0 else '') + m.group(1), t)
    t = re.sub(r'\{@dc (\d+)\}', r'DC \1', t)
    def gen(m):
        parts = m.group(2).split('|')
        if m.group(1) in ('damage', 'dice') :
            return parts[0]
        return parts[2] if len(parts) > 2 and parts[2] else parts[0]
    t = re.sub(r'\{@(\w+) ([^}]*)\}', gen, t)
    return t


def flat(entries):
    out = []
    for e in entries:
        if isinstance(e, str):
            out.append('<p>%s</p>' % E_(tags(e)))
        elif isinstance(e, dict) and e.get('type') == 'list':
            out.append('<ul>' + ''.join('<li>%s</li>' % E_(tags(i if isinstance(i, str) else i.get('entry', ''))) for i in e['items']) + '</ul>')
        elif isinstance(e, dict) and 'entries' in e:
            out.append(flat(e['entries']))
    return ''.join(out)


def mod(n):
    m = (n - 10) // 2
    return '%d (%s%d)' % (n, '+' if m >= 0 else '', m)


def ac_txt(a):
    x = a[0]
    if isinstance(x, int):
        return str(x)
    s = str(x['ac'])
    if x.get('from'):
        s += ' (%s)' % tags(', '.join(x['from']))
    return s


def lst(v):
    out = []
    for i in v:
        if isinstance(i, str):
            out.append(i)
        elif isinstance(i, dict):
            for k in ('resist', 'immune', 'conditionImmune'):
                if k in i:
                    out.append(', '.join(i[k]) + (' ' + i.get('note', '') if i.get('note') else ''))
    return '; '.join(out)


def block(name, label=None, note=None):
    m = MM[name]
    t = m['type']['type'] if isinstance(m['type'], dict) else m['type']
    if isinstance(m['type'], dict) and m['type'].get('tags'):
        t += ' (%s)' % ', '.join(m['type']['tags'])
    sp = ', '.join('%s %d ft.' % (k if k != 'walk' else '', (v if isinstance(v, int) else v['number'])) for k, v in m['speed'].items() if k != 'canHover').replace('  ', ' ').strip()
    sp = sp.replace(' ft.', ' ft.')
    cr = m['cr']['cr'] if isinstance(m['cr'], dict) else m['cr']
    xp = {'0': 10, '1/8': 25, '1/4': 50, '1/2': 100, '1': 200, '2': 450}.get(str(cr), '')
    lines = []
    lines.append('<div class="stat"><h4>%s</h4><div class="meta">%s %s, %s</div>' % (E_(label or name), SZ[m['size'][0]], t, ', '.join(m['alignment']) if isinstance(m['alignment'][0], str) and len(m['alignment'][0]) > 1 else 'unaligned'))
    hp = m['hp']
    lines.append('<p><b>Armor Class</b> %s | <b>Hit Points</b> %s (%s) | <b>Speed</b> %s</p>' % (ac_txt(m['ac']), hp['average'], hp.get('formula', ''), sp.replace('fly', 'fly').replace('swim', 'swim')))
    lines.append('<table class="abil"><tr><th>STR</th><th>DEX</th><th>CON</th><th>INT</th><th>WIS</th><th>CHA</th></tr><tr>' + ''.join('<td>%s</td>' % mod(m[k]) for k in ('str', 'dex', 'con', 'int', 'wis', 'cha')) + '</tr></table>')
    extra = []
    if m.get('save'): extra.append('<b>Saves</b> ' + ', '.join('%s %s' % (k.upper(), v) for k, v in m['save'].items()))
    if m.get('skill'): extra.append('<b>Skills</b> ' + ', '.join('%s %s' % (k.title(), v) for k, v in m['skill'].items()))
    if m.get('vulnerable'): extra.append('<b>Vulnerable</b> ' + lst(m['vulnerable']))
    if m.get('resist'): extra.append('<b>Resistances</b> ' + lst(m['resist']))
    if m.get('immune'): extra.append('<b>Immune</b> ' + lst(m['immune']))
    if m.get('conditionImmune'): extra.append('<b>Condition immunities</b> ' + lst(m['conditionImmune']))
    sn = ', '.join(m.get('senses', []) + ['passive Perception %d' % m['passive']])
    extra.append('<b>Senses</b> ' + sn)
    if m.get('languages'): extra.append('<b>Languages</b> ' + ', '.join(m['languages']))
    extra.append('<b>Challenge</b> %s (%s XP)' % (cr, xp))
    lines.append('<p class="x">' + '<br>'.join(E_(tags(e)) if '<b>' not in e else e for e in extra).replace('&lt;b&gt;', '<b>').replace('&lt;/b&gt;', '</b>') + '</p>')
    def sect(key, title):
        if m.get(key):
            lines.append('<h5>%s</h5>' % title)
            for a in m[key]:
                lines.append('<div class="ab"><b>%s.</b> %s</div>' % (E_(tags(a['name'])), flat(a['entries'])))
    if m.get('spellcasting'):
        for sc in m['spellcasting']:
            lines.append('<div class="ab"><b>%s.</b> %s' % (E_(sc['name']), flat(sc['headerEntries'])))
            for k, v in (sc.get('will') and [('At will', sc['will'])] or []) + list((kk, vv) for kk, vv in []):
                pass
            if sc.get('will'): lines.append('<p>At will: %s</p>' % E_(tags(', '.join(sc['will']))))
            for k, v in (sc.get('daily') or {}).items():
                lines.append('<p>%s/day each: %s</p>' % (k.replace('e', ''), E_(tags(', '.join(v)))))
            lines.append('</div>')
    sect('trait', 'Traits')
    sect('action', 'Actions')
    sect('reaction', 'Reactions')
    if note:
        lines.append('<div class="tablenote"><b>At this table:</b> %s</div>' % note)
    lines.append('</div>')
    return ''.join(lines)
