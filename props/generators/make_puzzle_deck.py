"""Session 3 printable puzzle deck, Bryan's slips, and found papers.
Run from the repo root: python3 -I props/generators/make_puzzle_deck.py
Writes props/session-3/puzzle-deck.html, bryan-slips.html, found-papers.html.
Render each with: node props/generators/render_html_pdf.js in.html out.pdf --bg
Player-facing only: no answers, no GM notes."""
import html, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
E = html.escape
A = 'assets/print/'

CSS = '''@page{size:Letter;margin:.45in}*{box-sizing:border-box}html,body{margin:0;background:#fff;color:#1c1710;-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{font:11pt/1.4 "Caladea","Liberation Serif",Georgia,serif}
.pg{page-break-after:always;break-after:page;position:relative;min-height:10.05in}.pg:last-child{page-break-after:auto}
h1{font:800 21pt "Liberation Serif",Georgia,serif;margin:0;letter-spacing:.02em;border-bottom:3px double #5b4a2a;padding-bottom:3px}
.kick{font:700 8.5pt "Inter","Liberation Sans",sans-serif;letter-spacing:.16em;text-transform:uppercase;color:#7a6330;margin:0 0 2px}
.pic{display:block;width:100%;border:2px solid #5b4a2a;border-radius:6px;object-fit:cover}
.hand{font-family:"Caladea","Liberation Serif",Georgia,serif;font-style:italic}
.riddle{margin:10px 0;border:2px solid #5b4a2a;border-radius:6px;background:#f7efd9;padding:10px 16px;font:italic 15pt/1.35 "Caladea",Georgia,serif;text-align:center}
.grid{display:inline-grid;grid-template-columns:repeat(5,.72in);gap:5px;margin:0 8px 0 0}
.grid div{width:.72in;height:.72in;border:2px solid #5b4a2a;border-radius:5px;background:#fffdf6}
.rowno{font:700 9pt "Inter",sans-serif;color:#7a6330}
.lockwrap{display:flex;gap:22px;margin-top:10px}
.rows{display:grid;grid-template-columns:18px auto;gap:5px 6px;align-items:center}
.legend{flex:1;font:10pt/1.4 "Inter","Liberation Sans",sans-serif}
.legend div{margin:6px 0;display:flex;align-items:center;gap:8px}
.dot{display:inline-block;width:.3in;height:.3in;border-radius:5px;border:2px solid #5b4a2a;flex:none}
.alpha{display:flex;flex-wrap:wrap;gap:3px;margin-top:6px}.alpha span{width:.27in;height:.27in;border:1.5px solid #5b4a2a;border-radius:4px;text-align:center;font:700 9.5pt/.24in "Inter",sans-serif;background:#fffdf6}
.note{font:9pt "Inter",sans-serif;color:#5a4d34;margin-top:6px}
.list{margin:10px 0 0;font:13pt/1.55 "Caladea",Georgia,serif}.list li{list-style:none;margin:3px 0}.list li:before{content:"";display:inline-block;width:.22in;height:.22in;border:2px solid #5b4a2a;border-radius:4px;margin-right:10px;vertical-align:-3px;background:#fffdf6}
.why{margin:8px 0;font:italic 12.5pt/1.4 "Caladea",Georgia,serif}
.cards{display:grid;grid-template-columns:repeat(3,2.45in);gap:0;justify-content:center}
.card{width:2.45in;height:1.85in;border:1px dashed #888;padding:.14in;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;background:#fffdf6}
.card b{font:800 15pt/1.15 "Liberation Serif",Georgia,serif}.card span{font:700 7.5pt "Inter",sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#7a6330;margin-top:7px}
.fib{border:2px solid #5b4a2a;border-radius:8px;padding:12px 18px;margin:10px 0;background:#fbf4e1}
.fib h2{margin:0 0 4px;font:800 14pt "Liberation Serif",Georgia,serif}.fib .sp{margin:8px 0 2px;font:700 9pt "Inter",sans-serif;letter-spacing:.1em;text-transform:uppercase;color:#7a6330}
.fib p{margin:3px 0;font:italic 12.5pt/1.35 "Caladea",Georgia,serif}.fib p:before{content:"";display:inline-block;width:.2in;height:.2in;border:2px solid #5b4a2a;border-radius:50%;margin-right:9px;vertical-align:-3px;background:#fffdf6}
.snack{width:3.6in;height:2.1in;border:2px solid #5b4a2a;border-radius:12px;padding:.12in;background:#fffdf6;display:flex;flex-direction:column;justify-content:center;text-align:center;box-sizing:border-box}
.snack b{font:800 21pt/1.1 "Liberation Serif",Georgia,serif}.snack i{font:italic 12pt/1.3 "Caladea",Georgia,serif;margin-top:8px;color:#4a3d28}.snack span{font:700 7.5pt "Inter",sans-serif;letter-spacing:.16em;text-transform:uppercase;color:#7a6330;margin-bottom:8px}
.snacks{display:grid;grid-template-columns:3.6in 3.6in;gap:.1in;justify-content:center}
.cut{font:8pt "Inter",sans-serif;color:#888;text-align:center;margin:4px 0}
'''


def page(body):
    return '<div class="pg">' + body + '</div>'


def doc(title, pages):
    return '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>%s</title><style>%s</style></head><body>%s</body></html>' % (title, CSS, ''.join(pages))


def img(name, h=None, cls='pic'):
    return '<img class="%s" src="%s%s.jpg"%s>' % (cls, A, name, (' style="height:%s"' % h) if h else '')


def wordlock(kick, title, image, riddle, note=''):
    rows = ''.join('<span class="rowno">%d</span><div class="grid">%s</div>' % (i, '<div></div>' * 5) for i in range(1, 7))
    alpha = ''.join('<span>%s</span>' % c for c in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ')
    return page('<p class="kick">%s</p><h1>%s</h1><div style="margin-top:10px">%s</div>%s'
                '<div class="lockwrap"><div class="rows">%s</div><div class="legend"><b>How to read your guess</b>'
                '<div><span class="dot" style="background:#e3b53b"></span> Gold: right letter, right place.</div>'
                '<div><span class="dot" style="background:#c7ccd4"></span> Silver: right letter, wrong place.</div>'
                '<div><span class="dot" style="background:#4a4a52"></span> Dark: not in the word.</div>'
                '<p style="margin-top:10px">Six guesses. Say a five-letter word out loud and the lock will tell you. Cross off letters you have ruled out.</p><div class="alpha">%s</div>%s</div></div>'
                % (kick, title, img(image, '3.55in'), riddle, rows, alpha, ('<p class="note">%s</p>' % note) if note else ''))


def hidden(kick, title, image, why, items):
    lis = ''.join('<li>%s</li>' % E(i) for i in items)
    return page('<p class="kick">%s</p><h1>%s</h1><p class="why">%s</p>%s<ul class="list" style="columns:2">%s</ul>'
                '<p class="note">Circle what you find on the picture. Cross it off the list.</p>' % (kick, title, E(why), img(image, '5.2in'), lis))


def item_cards():
    cards = []
    sets = [('Thimble Cottage', ['Fox tile', 'Owl tile', 'Hare tile', 'Heron tile']),
            ('Teahouse', ['Valve wheel', 'Pressure gauge', 'Cork stopper', 'Washer ring', 'Whistle cap', 'Steam knob']),
            ("Bryan's wagon", ['Hat with a moth pin', 'Moth coin', 'Leather notebook'])]
    for scene, its in sets:
        for it in its:
            cards.append('<div class="card"><b>%s</b><span>%s</span></div>' % (E(it), scene))
    while len(cards) % 3:
        cards.append('<div class="card"></div>')
    return page('<p class="kick">Hidden Objects</p><h1>Item cards</h1><p class="cut">Cut apart. Hand a card to the player who finds the item, or lay them out and turn them over as they are found.</p><div class="cards">%s</div>' % ''.join(cards))


def fibbing():
    c1 = ('<div class="fib"><h2>Tea with the Teaspoon Brigade</h2><p class="note" style="margin:0 0 4px">Each spoon says two things. Exactly one of the six is false. Circle it.</p>'
          '<div class="sp">The Teaspoon</div><p>"Madam left on a Tuesday."</p><p>"She took her good scissors with her."</p>'
          '<div class="sp">The Dessert Spoon</div><p>"The letters on the hall table are all for her."</p><p>"The smithy got too loud, so she left."</p>'
          '<div class="sp">The Ladle</div><p>"Nobody has come to tea in a month."</p><p>"She always locks the pantry."</p></div>')
    c2 = ('<div class="fib"><h2>Bryan, at the gate</h2><p class="note" style="margin:0 0 4px">Bryan says three things. Exactly one is false. Circle it.</p>'
          '<div class="sp">Bryan Listington</div><p>"I never set foot inside any of those houses."</p><p>"The harbor office gave me the keys."</p><p>"I have never met the owners."</p></div>')
    return page('<p class="kick">Who\'s Fibbing</p><h1>Who is telling a fib?</h1>' + c2)


SNACKS = [('Barley Soup', 'Thin, warm and sleepy. It smells like a nap.'), ('Pizza', 'Cheese, sauce, and a great many opinions.'),
          ('Roast Chicken', 'Golden and glossy. It looks like it might run.'), ('Cheese', 'A small wedge, full of holes. Somebody has nibbled the corner.'),
          ('Honey', 'A jar of gold, dripping. It will not stay off your fingers.'), ('Hot Pepper', 'One tiny red pepper. A very bad idea.'),
          ('Cake', 'Three layers and one candle. It wants a party.'), ('Key Lime Pie', 'A pale green pie with a curl of lime rind on top.')]


def snacks():
    cards = ''.join('<div class="snack"><span>Gobbet\'s Pantry</span><b>%s</b><i>%s</i></div>' % (E(n), E(t)) for n, t in SNACKS)
    return page('<p class="kick">Gobbet\'s snack cart</p><h1>Eight covered dishes</h1><p class="cut">Cut apart. Lay the cards on the cart. Do not tell anyone what they do.</p><div class="snacks">%s</div>' % cards)


def build_deck():
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'companion'))
    import traps as TR
    R = lambda t: '<div class="riddle">%s</div>' % t
    L = lambda h: [TR.LOOT[h]['scroll'].replace('Spell scroll', 'A rolled scroll with a red seal').split(' (')[0], 'A small red bottle']
    pages = [
        wordlock('Lantern House', 'The Gate Lock', 'D1-The-Gate-Lock', R('I am fed at dusk and starve at dawn.<br>I climb the wall but have no feet.<br>Give me water and I am gone.')),
        wordlock('Thimble Cottage', 'The Thimble Door', 'J1-Thimble-Door-Lock', R('What a seamstress makes from scraps of every colour.')),
        wordlock('Old Gnarl Treehouse', 'The Trunk Door', 'D2-The-Trunk-Door', R('Where the trees step back and the sun comes in,<br>deer step out to feed.<br>What is this place?')),
        wordlock('Cloud-Moored Teahouse', 'The Porcelain Door', 'J2-Teahouse-Door-Lock', R('It escapes from a kettle and fogs the window.')),
        wordlock('Stranded Galleon', 'The Cabin Lock', 'D3-The-Cabin-Lock', R('What the shipwright cut to keep the sea honest.'), 'The five stones are carved in dwarven script.'),
        hidden('Lantern House', 'The Chart Room', 'I1-Lantern-Chart-Room', 'Eight things are hidden in this room. One of them will help you later.',
               ['A signal mirror', 'A brass compass', 'A spyglass', 'A ship in a bottle', 'A conch shell', 'A map tied with a red ribbon'] + L('lantern')),
        hidden('Thimble Cottage', 'The Hall of Coats', 'I2-Thimble-Hall-of-Coats', 'Eight things are hidden in this room. One of them will help you later.',
               ['A lodestone on a string', 'A brass thimble', 'A tin of buttons', 'A yellow tape measure', 'A tomato pincushion', 'A spool of red thread'] + L('thimble')),
        hidden('Old Gnarl Treehouse', 'The Great Room', 'I3-Gnarl-Great-Room', 'Eight things are hidden in this room. Two of them will help you later.',
               ['A bee smoker', 'A wool blanket', "A beekeeper's hat with a veil", 'A honey dipper', 'A jar of honey', 'An acorn-cap teacup'] + L('gnarl')),
        hidden('Cloud-Moored Teahouse', 'The Lounge', 'I5-Teahouse-Lounge', 'The steam valve has lost six brass fittings, scattered around the lounge. Put them back and the spout will breathe again. Two more things are hidden here too.',
               ['A valve wheel', 'A pressure gauge', 'A cork stopper', 'A washer ring', 'A whistle cap', 'A steam knob'] + L('teahouse')),
        hidden('Stranded Galleon', 'The Great Cabin', 'I4-Galleon-Great-Cabin', 'Eight things are hidden in this room. One of them will help you later.',
               ['A rope with a grappling hook', 'A brass sextant', 'A sand hourglass', 'A pewter tankard', 'A parrot feather', "A brass ship's bell"] + L('galleon')),
        hidden('Bryan\'s Wagon', 'Proof', 'C3-Bryans-Wagon', 'Bryan says he is only a salesman. If you can find proof, he cannot talk his way out. Six things in his wagon will tell you more.',
               ['A big hat with a moth pin on its band', 'A coin stamped with a tiny moth', 'A small leather receipt book', 'A luggage tag with a moth stamp', 'A little glass bottle', 'A smoky lantern']),
        fibbing(), snacks()]
    return doc('Session 3 Puzzle Deck', pages)


# ---------------- Bryan's slips ----------------
def build_slips():
    from make_listing_cards import LISTINGS
    extra = [
        ('F7-A1-The-Lantern-House', 'Owner: the harbor authority. Clear the squatters and it is yours.', 'Small complication: some birds.', 'HARBOR AUTHROITY: APPROVED'),
        ('F7-A2-The-Cloud-Moored-Teahouse', 'Owner: a tea merchant, tired of the wind.', 'Small complication: a hungry pantry. And a dragon, a little one.', ''),
        ('F7-A3-Old-Gnarl-Treehouse', 'Owner: a wizard who moved away years ago.', 'Small complication: wasps. A dryad has views.', ''),
        ('F7-A4-Thimble-Cottage', 'Owner: a retired seamstress, moved to the country.', 'Small complication: the pantry is full of tea things.', ''),
        ('F7-A5-The-Stranded-Galleon', 'Owner: a retired sea captain. Free if you clear the crew.', 'Small complication: the parrots talk.', ''),
    ]
    slips = []
    for L, (im, owner, comp, stamp) in zip(LISTINGS, extra):
        st = '<div style="position:absolute;right:.25in;bottom:.45in;border:2.5px solid #a3231b;color:#a3231b;font:800 8.5pt Inter,sans-serif;letter-spacing:.08em;padding:3px 8px;transform:rotate(-5deg)">%s</div>' % E(stamp) if stamp else ''
        slips.append('<div style="position:relative;width:7.5in;height:3.1in;border:1.5px dashed #888;margin:0 auto .12in;padding:.18in;display:flex;gap:.22in;background:#fffdf6">'
                     '<img src="%s%s.jpg" style="width:2.7in;height:2.7in;border:2px solid #14365c;border-radius:4px;flex:none;object-fit:cover">'
                     '<div style="flex:1"><div style="font:800 8pt Inter,sans-serif;letter-spacing:.16em;color:#14365c">LISTINGTON PROPERTIES &nbsp; %s</div>'
                     '<div style="font:800 19pt/1.1 \'Liberation Serif\',Georgia,serif;margin:6px 0 2px">%s</div>'
                     '<div style="font:600 10pt Inter,sans-serif;color:#14365c">%s</div>'
                     '<div class="hand" style="font-size:13pt;margin-top:10px;line-height:1.3">%s</div>'
                     '<div class="hand" style="font-size:11.5pt;margin-top:5px;color:#3a3a3a">%s</div>'
                     '<div style="position:absolute;left:3.1in;bottom:.18in;font:700 8.5pt Inter,sans-serif;color:#14365c">Owner motivated. Terms friendly. A real gem. &mdash; B.L.</div></div>%s</div>'
                     % (A, im, L['no'], E(L['name']), E(L['addr']), E(owner), E(comp), st))
    pages = [page('<p class="kick">Bryan\'s five slips</p><h1>Cut apart</h1>' + ''.join(slips[:3])), page(''.join(slips[3:]))]
    return doc("Bryan's Slips", pages).replace('&mdash;', '-')


# ---------------- Found papers ----------------
PAPER = 'background:#f4e7c6;border:2px solid #6b5630;border-radius:4px;padding:.2in .3in;box-shadow:inset 0 0 40px rgba(120,90,30,.18)'


def paper(title, body, extra_style=''):
    return '<div style="%s;%s;margin:.12in 0;break-inside:avoid"><div style="font:800 10pt Inter,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#7a6330;margin-bottom:6px">%s</div><div class="hand" style="font-size:13.5pt;line-height:1.45">%s</div></div>' % (PAPER, extra_style, E(title), body)


MOTH = ('<svg viewBox="0 0 100 100" width="100%" height="100%"><path d="M50 40 C35 18 8 22 12 46 C15 62 38 62 48 54 L48 70 C40 78 30 84 24 90 C40 88 50 80 50 70 C50 80 60 88 76 90 C70 84 60 78 52 70 L52 54 C62 62 85 62 88 46 C92 22 65 18 50 40Z" fill="#3a2f14"/><path d="M47 36 C42 26 38 20 34 14 M53 36 C58 26 62 20 66 14" stroke="#3a2f14" stroke-width="2.5" fill="none" stroke-linecap="round"/></svg>')


def build_found():
    log = paper("The keeper's log", '<p><b>Day 212.</b> The lamp burned all night. Birds on the rail again. Mrs. T says they are looking for something.</p>'
                '<p><b>Day 219.</b> A visitor came at dusk with wings that smelled of lamp oil. Very polite. Asked to see the lamp room floor. We said no.</p>'
                '<p><b>Day 220.</b> They came back.</p><p style="color:#8a7a52">(The next pages are torn out.)</p>')
    p1 = page('<p class="kick">Lantern House</p><h1>Found papers</h1>' + img('F3-The-Keepers-Log', '3.2in') + log
              + '<div style="margin:.15in 0;border:4px double #7a5a22;background:linear-gradient(#e8c96a,#b98f2a);padding:.22in;text-align:center;font:800 17pt \'Liberation Serif\',Georgia,serif;color:#3b2a08;letter-spacing:.04em;border-radius:6px">KEPT BY THE THORNWHISTLE FAMILY.<br>NOT FOR SALE.</div>'
              '<p class="note">The brass plate is screwed to the mantel in the Keeper\'s Hall.</p>')
    p2 = page('<p class="kick">Lantern House</p><h1>The six marks</h1>' + img('F2-The-Six-Marks', '5in')
              + '<p class="note" style="margin-top:8px">Six small marks in a ring of dust under the lamp, around an empty middle. They are scratched, not painted. Copy them if you like.</p>'
              + '<div style="border:2px solid #5b4a2a;border-radius:8px;height:2.9in;margin-top:10px;display:flex;align-items:center;justify-content:center;font:italic 11pt Georgia,serif;color:#9a8b66">Draw the marks here, in the order they sit around the ring.</div>')
    p3 = page('<p class="kick">Teahouse and Galleon</p><h1>Found papers</h1>'
              + paper("Pinned in the kitchen, in a firm hand", '<p>Back at the full moon.<br>Mind the pot.<br><b>Do not sell!</b></p><p style="text-align:right">Gran</p>')
              + paper("A sign on the pantry wall", '<p style="font-size:15pt"><b>GOBBET\'S MEALS</b></p><p>He becomes what he eats.<br>The little door wants a <b>KEY</b>.<br>Be kind to him.</p><p style="text-align:right">Gran</p>')
              + paper("On the captain's desk, never finished", '<p>Dear Hollis,</p><p>The tide has turned and I will not be long. Back by midsummer. Keep the Gull ready, and see that the parrots get</p><p style="color:#8a7a52">(The letter stops here. The ink has a blot.)</p>'))
    seal = '<div style="width:1.1in;height:1.1in;border-radius:50%;background:radial-gradient(#e6c24c,#b88c1c);border:2px solid #7a5a22;padding:.15in;display:inline-block;margin:0 .15in .15in 0">' + MOTH + '</div>'
    p4 = page('<p class="kick">Found things</p><h1>More finds</h1>'
              '<div style="display:flex;gap:.25in"><div style="flex:1">' + img('F4-The-Seed-Packet', None, 'pic') + '<p class="note">A seed packet from Sorrel\'s apron, with a hand-drawn grove on it.</p></div>'
              '<div style="flex:1">' + img('F5-The-Listening-Shell', None, 'pic') + '<p class="note">A pearly shell on the windowsill. Hold it to your ear.</p></div></div>'
              '<div style="display:flex;gap:.25in;margin-top:.1in"><div style="flex:1">' + img('F6-The-Anvil-Mark', None, 'pic') + '<p class="note">The maker\'s mark on the anvil: a mountain with a hammer.</p></div>'
              '<div style="flex:1;padding-top:.1in"><b style="font:800 10pt Inter,sans-serif;letter-spacing:.1em;color:#7a6330">MOTH COINS (cut out)</b><div style="margin-top:8px">' + seal * 3 + '</div><p class="note">A gold coin stamped with a small moth.</p></div></div>')
    rec = paper("Bryan Listington's receipt book",
                '<p><b>1. Gull Stair.</b> Outer rooms: swept. Inner: two pieces, guarded. Need hands.</p>'
                '<p><b>2. Berth 12.</b> Outer rooms: swept. Inner: two pieces, hungry pantry. Need hands.</p>'
                '<p><b>3. End of Mossy Row.</b> Outer rooms: swept. Inner: two pieces, wasps. Need hands.</p>'
                '<p><b>4. 9 Thimble Lane.</b> Outer rooms: swept. Inner: two pieces, spoons. Need hands.</p>'
                '<p><b>5. Capstan Point.</b> Outer rooms: swept. Inner: two pieces, hold flooded. Need hands.</p>'
                '<p style="border-top:1px dashed #6b5630;padding-top:6px;margin-top:8px"><b>Report:</b> leave in the brick on Wobble Lane. Pay in moth coin. Do not look up.</p>')
    p5 = page('<p class="kick">Bryan\'s wagon</p><h1>The receipt book</h1>' + rec)
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'companion'))
    from papers import PAPERS
    fix = lambda h: h.replace('class="sig"', 'style="text-align:right"').replace('class="torn"', 'style="color:#8a7a52"').replace('class="hand"', '')
    p6 = page('<p class="kick">Letters</p><h1>Letters from the owners</h1>'
              + paper('Lantern House: a letter from the Thornwhistles', fix(PAPERS['thornwhistle']['html']))
              + paper('Stranded Galleon: a letter from Captain Quill', fix(PAPERS['quill-tern']['html'])))
    p7 = page('<p class="kick">Thimble Cottage</p><h1>The hall table</h1>' + paper('The hall table', fix(PAPERS['hall-table']['html'])))
    return doc('Session 3 Found Papers', [p1, p2, p3, p4, p5, p6, p7])


if __name__ == '__main__':
    base = 'props/session-3/'
    open(base + 'puzzle-deck.html', 'w').write(build_deck())
    open(base + 'bryan-slips.html', 'w').write(build_slips())
    open(base + 'found-papers.html', 'w').write(build_found())
    print('ok')
