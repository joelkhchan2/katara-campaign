"""Standing table kit for kids at the table: dice card, turn cards, initiative tents, HP and slot trackers.
Run from the repo root: python3 -I props/generators/make_table_kit.py
Then: node props/generators/render_html_pdf.js props/standing/table-kit.html props/standing/Table-Kit.pdf --bg
Numbers come from the Session 3 table where known; anything unknown is a blank to fill in pencil."""
import html
E = html.escape

CSS = '''@page{size:Letter;margin:.35in}*{box-sizing:border-box}html,body{margin:0;background:#fff;color:#111}
body{font:11pt/1.3 Georgia,"Times New Roman",serif}
.pg{break-after:page;height:10.3in;display:grid;gap:.18in}.pg:last-child{break-after:auto}
h1{font:800 20pt system-ui,Arial,sans-serif;margin:0 0 4px}h2{font:800 14pt system-ui,Arial,sans-serif;margin:0 0 4px}
.card{border:2.5px dashed #555;border-radius:14px;padding:.16in .2in;overflow:hidden}
.dice{display:grid;grid-template-columns:repeat(3,1fr);gap:8px 14px}
.die{display:flex;gap:10px;align-items:center}.die svg{flex:none}.die b{font:800 15pt system-ui,sans-serif;display:block}
.die span{font-size:9.6pt;line-height:1.25}
.tip{font:600 10pt system-ui,sans-serif;background:#f1f1f1;border-radius:8px;padding:5px 9px;margin-top:6px}
.turn ol{margin:4px 0 0 0;padding:0;list-style:none}.turn li{display:flex;gap:9px;align-items:flex-start;margin:5px 0;font-size:11pt}
.turn li i{flex:none;font:800 14pt system-ui,sans-serif;width:30px;height:30px;border-radius:50%;border:2.5px solid #111;display:grid;place-items:center;font-style:normal}
.turn small{display:block;font-size:9pt;color:#444}
.tents{grid-template-columns:1fr 1fr;grid-template-rows:repeat(4,1fr)}
.tent{border:2px dashed #777;display:grid;grid-template-rows:1fr 1fr;text-align:center}
.tent>div{display:grid;place-items:center;padding:4px;font:800 22pt system-ui,sans-serif}
.tent>div:first-child{transform:rotate(180deg);border-bottom:1.5px dotted #999}
.tent small{display:block;font:600 9pt system-ui,sans-serif;color:#444}
.hp{display:grid;grid-template-columns:1.1fr 1fr;gap:12px}
.big{border:3px solid #111;border-radius:12px;height:1.05in;position:relative}
.big b{position:absolute;top:4px;left:8px;font:800 9pt system-ui,sans-serif;letter-spacing:.06em}
.row{display:flex;gap:10px;align-items:center;margin:4px 0;font-size:10.5pt}.row b{min-width:1.35in;font:700 10pt system-ui,sans-serif}
.ck{display:inline-block;width:17px;height:17px;border:2px solid #111;border-radius:4px;margin-right:4px;vertical-align:middle}
.cc{border-radius:50%}
.line{display:inline-block;min-width:1.1in;border-bottom:1.5px solid #111;height:14px}'''

D4 = '<polygon points="32,6 60,56 4,56" />'
D6 = '<rect x="8" y="8" width="48" height="48" rx="5" /><circle cx="22" cy="22" r="3.5" fill="#111"/><circle cx="42" cy="42" r="3.5" fill="#111"/><circle cx="32" cy="32" r="3.5" fill="#111"/>'
D8 = '<polygon points="32,4 60,32 32,60 4,32" /><path d="M4 32 H60" />'
D10 = '<polygon points="32,4 58,26 32,60 6,26" /><path d="M6 26 L32 36 L58 26 M32 36 V60" />'
D12 = '<polygon points="32,4 56,18 60,42 42,60 22,60 4,42 8,18" /><polygon points="32,18 44,27 40,42 24,42 20,27" />'
D20 = '<polygon points="32,3 58,17 58,47 32,61 6,47 6,17" /><polygon points="32,15 47,41 17,41" /><path d="M32 3 V15 M6 17 L17 41 M58 17 L47 41 M17 41 L6 47 M47 41 L58 47 M17 41 L32 61 L47 41" />'


def svg(inner, s=58):
    return '<svg viewBox="0 0 64 64" width="%d" height="%d" fill="none" stroke="#111" stroke-width="3" stroke-linejoin="round">%s</svg>' % (s, s, inner)


def dice_card():
    rows = [(D20, 'd20', 'The big one. Almost every roll: attacks, checks, saves, going first.'),
            (D4, 'd4', 'The pointy one. Magic Missile, healing potions, Guidance.'),
            (D6, 'd6', 'The cube. Sneak Attack, Burning Hands, Smog\'s breath.'),
            (D8, 'd8', 'The diamond. Longsword, battleaxe, rapier, Thunderwave.'),
            (D10, 'd10', 'The kite. Fire Bolt, Second Wind. Two of them make a d100.'),
            (D12, 'd12', 'Rare. If you need it, the DM will say.')]
    dice = ''.join('<div class="die">%s<div><b>%s</b><span>%s</span></div></div>' % (svg(i), n, E(t)) for i, n, t in rows)
    return ('<div class="card"><h1>Which die?</h1><div class="dice">' + dice + '</div>'
            '<div class="tip">Roll the d20, then add the number next to the skill on your sheet. Meet or beat the number the DM is thinking of.</div>'
            '<div class="tip">6 or 9? The little line or dot sits under the number. &nbsp; d100: one d10 is the tens, one is the ones. 00 and 0 makes 100.</div></div>')


def turn_card():
    steps = [('1', 'Move', 'Up to your speed. You can split it, before and after.'),
             ('2', 'Do one thing', 'Attack, cast a spell, Help a friend, Hide, Dash, or use an item.'),
             ('3', 'Bonus thing', 'Only if your sheet says "bonus action" (Cunning Action, Second Wind, a potion).'),
             ('4', 'Your pet', 'Your one fighting pet does one thing on your turn.')]
    li = ''.join('<li><i>%s</i><div><b>%s.</b> %s</div></li>' % (n, h, E(t)) for n, h, t in steps)
    return ('<div class="card turn"><h2>On your turn</h2><ol>' + li + '</ol>'
            '<div class="tip">Free: talk, open a door, draw your weapon. Not your turn? Plan what you will do. Once a round you can react if your sheet says so.</div></div>')


def tent(name, sub=''):
    side = '<div>%s<small>%s</small></div>' % (E(name), E(sub))
    return '<div class="tent">' + side + side + '</div>'


def tracker(name, maxhp, slots, uses):
    sl = ''.join('<div class="row"><b>%s</b>%s</div>' % (E(lbl), '<span class="ck cc"></span>' * n) for lbl, n in slots) or '<div class="row"><b>Spell slots</b>none</div>'
    us = ''.join('<div class="row"><b>%s</b>%s</div>' % (E(lbl), '<span class="ck"></span>' * n) for lbl, n in uses)
    mx = E(str(maxhp)) if maxhp else '<span class="line"></span>'
    return ('<div class="card"><h2>%s</h2><div class="hp"><div>'
            '<div class="big"><b>HIT POINTS NOW</b></div><div class="row" style="margin-top:6px"><b>Most HP</b>%s</div>'
            '<div class="row"><b>Extra (temp) HP</b><span class="line"></span></div></div><div>%s%s'
            '<div class="row"><b>Potions</b>%s</div></div></div></div>') % (E(name), mx, sl, us, '<span class="ck cc"></span>' * 4)


def build():
    p1 = '<div class="pg" style="grid-template-rows:1fr 1fr">' + dice_card() + dice_card() + '</div>'
    p2 = '<div class="pg" style="grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr">' + turn_card() * 4 + '</div>'
    names = [('Judy', 'Katara'), ('Dormir', 'Gabrielle'), ('Chibi + Smog', 'Levi'), ('Sylvana + Alfred', 'Paris'),
             ('Lyric', 'Priscilla'), ('Enemies', 'go here'), ('Enemies', 'go here'), ('Boss', 'watch out')]
    p3 = '<div class="pg tents">' + ''.join(tent(n, s) for n, s in names) + '</div>'
    T = [tracker('Judy', 31, [('1st-level slots', 2)], [('Second Wind', 1), ('Action Surge', 1), ('Helm: Suggestion', 1)]),
         tracker('Dormir', '', [('1st-level slots', 4), ('2nd-level slots', 2)], [('Channel Divinity', 1), ('Warding Flare', 2)]),
         tracker('Chibi', 24, [], [("Smog's breath ready", 1), ('Eyes of Charming', 3)]),
         tracker('Sylvana', '', [('1st-level slots', 3)], [('Defensive Field', 2), ('Sanctuary scroll', 1)]),
         tracker('Lyric', '', [('1st-level slots', 4), ('2nd-level slots', 2)], [('Bardic Inspiration', 3)]),
         tracker('Extra', '', [('Slots', 4)], [('Uses', 3)])]
    p4 = '<div class="pg" style="grid-template-rows:1fr 1fr 1fr">' + ''.join(T[:3]) + '</div>'
    p5 = '<div class="pg" style="grid-template-rows:1fr 1fr 1fr">' + ''.join(T[3:]) + '</div>'
    return ('<!doctype html><html><head><meta charset="utf-8"><title>Table Kit</title><style>' + CSS + '</style></head><body>'
            + p1 + p2 + p3 + p4 + p5 + '</body></html>')


if __name__ == '__main__':
    open('props/standing/table-kit.html', 'w').write(build())
    print('ok')
