"""Builds the player-facing Storybook artifact: props/session-3/artifacts/storybook.html
Run from the repo root: python3 -I props/generators/make_storybook.py
Pictures are picked up automatically from props/session-3/assets/web/ (prefix match, e.g. H1-, I1-, J1-, K1-, L1-). Re-run after adding images."""
import base64, io, json, os, re, sys
G = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, G); sys.path.insert(0, os.path.join(G, 'companion'))
from PIL import Image
from artifacts_common import page
from make_artifacts import HO_SCENES
import crawls5, p3, traps as TR

WEB = os.path.abspath(os.path.join(G, '..', 'session-3', 'assets', 'web'))
OUTF = os.path.abspath(os.path.join(G, '..', 'session-3', 'artifacts', 'storybook.html'))
POT = 'https://claude.ai/artifact/SMhV1RkwfjUe134YC7Zqd6'
REVEAL = 'https://claude.ai/artifact/KGVRDfo6NX1SmmcaQ5tVt7'

IMG = {}


def find(*prefixes):
    for pre in prefixes:
        for f in sorted(os.listdir(WEB)):
            if f.lower().endswith('.jpg') and (f.startswith(pre + '-') or f[:-4] == pre):
                return f[:-4]
    return None


def use(*prefixes):
    k = find(*prefixes)
    if not k: return None
    if k not in IMG:
        im = Image.open(os.path.join(WEB, k + '.jpg')).convert('RGB')
        if im.width > 1100: im = im.resize((1100, round(im.height * 1100 / im.width)), Image.LANCZOS)
        b = io.BytesIO(); im.save(b, 'JPEG', quality=72, optimize=True)
        IMG[k] = 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
    return k


def soon(label, *prefixes):
    return use(*prefixes) or 'soon:' + label


def clean(h):
    h = re.sub(r'<figure.*?</figure>', '', h, flags=re.S)
    h = re.sub(r'^<details[^>]*>.*?<div class="inner">', '', h, flags=re.S)
    h = re.sub(r'</div></details>\s*$', '', h)
    return h


def first_read(h):
    m = re.search(r'<div class="read">(.*?)</div>', h, re.S)
    return (m.group(1).strip(), h.replace(m.group(0), '', 1)) if m else ('', h)


def rooms(L):
    parts = re.split(r'(?=<h3>(?:Room|Trap) \d)', clean(L))
    head, rest = parts[0], [x for x in parts[1:] if x.startswith('<h3>Room')]
    return head, [re.sub(r'^<h3>.*?</h3>', '', r, count=1, flags=re.S) for r in rest]


# ------------------------------------------------------------------ data
HO = {s['id']: s for s in HO_SCENES}
sys.path.insert(0, G)
from make_player_artifacts import FOUND


def items(rows):
    return [dict(id=r[0], name=r[1], nudge=r[2], found=r[3], helper=(len(r) > 4 and r[4])) for r in rows]


def coords(scene):
    out = []
    for it in scene['items']:
        out.append(dict(id=it['id'], name=it['name'], x=it['x'], y=it['y'], r=it['r'], nudge=it['nudge'], found=FOUND.get(it['id'], it['found'])))
    return out


def bonus(scene):
    return [dict(id=b['id'], name=b['name'], x=b['x'], y=b['y'], r=b['r'], gp=b.get('gp', 0), found=FOUND.get(b['id'], b['found'])) for b in scene['bonus']]


HUNTS = {
 'lantern': dict(title='The Chart Room', img=use('I1'), reward='Helper item: the signal mirror (bounces the lamp beam in room 5). Plus 30 gp in the biscuit tin.', items=items([
   ('mirror', 'Signal mirror', 'Something small, round and shiny is propped in a jar.', 'A small round signal mirror.', True),
   ('compass', 'Brass compass', 'On the big map table.', 'A brass compass.'),
   ('spyglass', 'Spyglass', 'Half under a chart.', 'A brass spyglass.'),
   ('bottle', 'Ship in a bottle', 'On a shelf.', 'A tiny ship in a bottle.'),
   ('conch', 'Conch shell', 'On the windowsill.', 'A spiral conch shell.'),
   ('map', 'Ribbon-tied map', 'Rolled up in the barrel.', 'A rolled map with a red ribbon.')])),
 'thimble': dict(title='The Hall of Coats and Sewing Room', img=use('I2'), reward='Helper item: the lodestone (pulls metal; Biscuit hates it). Plus 30 gp from a button tin and a gold button (5 gp). The scissors, letters and calendar are in the picture as evidence. Do not point at them.', items=items([
   ('lode', 'Lodestone on a string', 'A red string hangs from a coat pocket.', 'A horseshoe-shaped lodestone on a red string.', True),
   ('thimble', 'Brass thimble', 'On the hall table.', 'A brass thimble.'),
   ('buttons', 'Tin of buttons', 'Somewhere a tin is rattling with buttons.', 'A tin of buttons.'),
   ('tape', 'Yellow tape measure', 'Look for a bright yellow ribbon with numbers.', 'A yellow tape measure.'),
   ('pin', 'Tomato pincushion', 'A little red tomato with pins in it.', 'A tomato pincushion.'),
   ('thread', 'Red thread', 'Poking out from under the rug.', 'A spool of red thread.')])),
 'gnarl': dict(title='The Great Room', img=use('I3'), reward='Helper items: the bee smoker and the wool blanket. Plus 30 gp in the honey jar and the honey jar itself (a jar that does not run out).', items=items([
   ('smoker', 'Bee smoker', 'A tin can with bellows, on the hearth.', 'A tin bee smoker with a bellows.', True),
   ('blanket', 'Wool blanket', 'Folded up on a chair.', 'A thick wool blanket.', True),
   ('hat', "Beekeeper's hat with veil", 'Hanging on a hook.', "A beekeeper's veiled hat."),
   ('dipper', 'Honey dipper', 'Standing in a jar.', 'A wooden honey dipper.'),
   ('honey', 'Jar of honey', 'On the shelf.', 'A jar of golden honey.'),
   ('cup', 'Acorn-cap teacup', 'On the table.', 'An acorn-cap teacup.')])),
 'teahouse': dict(title='The Lounge', img=use('C2'), reward='Helper item: a spare valve (vents the lid room\'s cloud). The house rises an inch and the chimes ring. Optional finds: silver teaspoon (5 gp), brass candle lantern (10 gp).', award='A spare valve',
   items=coords(HO['c2']), bonus=bonus(HO['c2'])),
 'galleon': dict(title='The Great Cabin', img=use('I4'), reward='Helper item: the rope with a grappling hook. Plus 30 gp in the tankard. The captain\'s coat and unfinished letter are in the picture as evidence.', items=items([
   ('rope', 'Rope with a grappling hook', 'Iron prongs poke out of a coil of rope.', 'A coil of rope with a small iron grappling hook.', True),
   ('sextant', 'Brass sextant', 'On the chart table.', 'A brass sextant.'),
   ('glass', 'Sand hourglass', 'A small glass with sand in it.', 'A small sand hourglass.'),
   ('tankard', 'Pewter tankard', 'Something shiny and mug-shaped.', 'A pewter tankard.'),
   ('feather', 'Parrot feather', 'Sticking out of an inkwell.', 'A bright parrot feather.'),
   ('bell', 'Brass ship\'s bell', 'On a shelf.', 'A little brass ship\'s bell.')])),
 'wagon': dict(title="Bryan's Wagon", img=use('C3'), reward=HO['c3']['reward'], items=coords(HO['c3']), bonus=bonus(HO['c3'])),
}

for _h, _hu in HUNTS.items():
    if _h not in TR.LOOT: continue
    _L = TR.LOOT[_h]
    _hu['items'] = _hu['items'] + [dict(id='scroll', name='Rolled scroll with a red seal', nudge=_L['scroll_nudge'], found='A spell scroll with a red wax seal.', pack=_L['scroll']),
                                   dict(id='potion', name='Small red bottle', nudge=_L['potion_nudge'], found='A small red bottle. It is a potion.', pack=TR.POTION)]
    _hu['reward'] += ' Also hidden: ' + _L['scroll'] + ' (' + _L['scroll_where'] + ') and a Potion of Healing (' + _L['potion_where'] + ').'
if find('I5'):
    HUNTS['teahouse']['img'] = use('I5')
    for _i in HUNTS['teahouse']['items']:
        for _k in ('x', 'y', 'r'): _i.pop(_k, None)
    HUNTS['teahouse']['bonus'] = []

LOCKS = {
 'lantern': dict(answer='FLAME', riddle='I am fed at dusk and starve at dawn.\nI climb the wall but have no feet.\nGive me water and I am gone.', hints=['What does a lighthouse keeper tend all night?', 'It starts with F.'], reward='The gate swings open.'),
 'thimble': dict(answer='QUILT', riddle='What a seamstress makes from scraps of every colour.', hints=['It is a bed covering sewn from patches.', 'It starts with Q.'], reward='The five thimbles stop spinning and the door opens.'),
 'gnarl': dict(answer='GLADE', riddle='Where the trees step back and the sun comes in,\ndeer step out to feed.\nWhat is this place?', hints=['A clearing in the forest.', 'It starts with G.'], reward='The five wooden rings click and the door opens.'),
 'teahouse': dict(answer='STEAM', riddle='It escapes from a kettle and fogs the window.', hints=['What puffs out of a kettle?', 'It starts with S.'], reward='The five brass dials whistle and the door opens.'),
 'galleon': dict(answer='RUNES', riddle='What the shipwright cut to keep the sea honest.', hints=['What are the marks the dwarves carve called?', 'It starts with R.'], reward='The five stone slots settle and the hatch opens. Dormir can read the dwarven runes.'),
}

H = [  # id, name, exterior, slip, companion section, lock image, encounter image, boss images, plan prefix, room names, kitchen note
 ('lantern', 'The Lantern House', 'A1', 'F7-A1', crawls5.L1, ['D1'], ['E5'], ['K1', 'E12'], 'H1', ['The Cliff Gate', 'The Dock Hall', 'The Chart Room', "The Keeper's Hall", "The Keeper's Quarters"]),
 ('thimble', 'Thimble Cottage', 'A4', 'F7-A4', crawls5.L2, ['J1'], ['E10'], ['K2', 'E13'], 'H2', ['The Front Door', 'The Dining Room', 'The Hall of Coats', 'The Long Kitchen', 'The Main Bedroom']),
 ('gnarl', 'Old Gnarl Treehouse', 'A3', 'F7-A3', crawls5.L3, ['D2'], ['E6'], ['K3'], 'H3', ['The Trunk Door', 'The Root Hall', 'The Great Room', 'The Hearth Kitchen', 'The Crown Bedroom']),
 ('teahouse', 'The Cloud-Moored Teahouse', 'A2', 'F7-A2', crawls5.L4, ['J2'], ['E11'], ['K4', 'E7'], 'H4', ['The Front Door', 'The Landing', 'The Lounge', 'The Kitchen', 'The Lid Bedroom']),
 ('galleon', 'The Stranded Galleon', 'A5', 'F7-A5', crawls5.L5, ['D3'], ['E9'], ['K5', 'E8'], 'H5', ['The Gangplank and the Hatch', 'The Main Deck', 'The Great Cabin', 'The Galley', "The Captain's Cabin"]),
]
SHORTS = {'lantern': 'FLAME', 'thimble': 'QUILT', 'gnarl': 'GLADE', 'teahouse': 'STEAM', 'galleon': 'RUNES'}


def hp(k, ch, title, cap, dm='', **kw):
    d = dict(type='story', ch=ch, title=title, cap=cap, dm=dm); d.update(kw); return d


def trap_page(hid, name, i):
    t = TR.TRAPS[hid][i]
    return dict(type='trap', key='trap-%s-%d' % (hid, i), ch=name, title='Something is not right', cap=t['see'], img=soon('A trap: ' + t['name'], t['img'].split('-')[0]),
                trap=dict(ability=t['ability'], dc=t['dc'], teach=TR.TEACH, fail=t['fail'], ok=t['ok']),
                dm='<p><b>%s</b> (%s save, DC %d).</p><ul><li><b>Notice:</b> %s</li><li><b>Avoid:</b> %s</li></ul>' % (t['name'], t['ability'], t['dc'], t['spot'], t['avoid']))


houses = {}
for hid, name, ext, slip, L, lockimg, encimg, bossimg, planp, rn in H:
    head, R = rooms(L)
    lay = re.search(r'<h4>Layout \(numbered rooms\)</h4>.*?</table></div>', head, re.S)
    planhtml = lay.group(0) if lay else ''
    head = head.replace(planhtml, '')
    c1, d1 = first_read(R[0]); c2, d2 = first_read(R[1]); c4, d4 = first_read(R[3]); c5, d5 = first_read(R[4])
    d3 = R[2]
    pg = []
    pg.append(hp(hid, name, name, 'One of Bryan\'s five listings. Bryan says it is "a real gem". Let us see how it looks from the inside.', head, img=use(ext)))
    pg.append(hp(hid, name, 'The floor plan', 'Rooms 1 to 5 are the way through. Rooms A to D are extra rooms to wander into. You can visit rooms 2, 3 and 4 in any order. Room 5 is locked.', planhtml, img=soon('Floor plan of ' + name, planp)))
    pg.append(dict(type='lock', game=hid, ch=name, title='Room 1: ' + rn[0], cap=c1, dm=d1, img=soon('The lock on the door', *lockimg)))
    pg.append(trap_page(hid, name, 0))
    pg.append(hp(hid, name, 'Room 2: ' + rn[1], c2, d2, img=soon('The room 2 encounter', *encimg)))
    pg.append(dict(type='hunt', game=hid, ch=name, title='Room 3: ' + rn[2], cap='Six things are hidden in this room. Look carefully.' if False else 'Something in this room will help you later. Look closely.', dm=d3))
    pg.append(trap_page(hid, name, 1))
    pg.append(hp(hid, name, 'Room 4: ' + rn[3], c4, d4 + '<p>Player page: use the Feed Gobbet button.</p>', img=soon('Gobbet, the pantry creature', 'L1'), pack=True))
    pg.append(dict(type='link', url=POT, label='Open Feed Gobbet (new tab)', ch=name, title='Feed Gobbet', cap='Pick a dish, drop it in the pot and feed Gobbet. Watch what it turns into.', dm='<p>Key Lime Pie turns Gobbet into the key to room 5. Same rules in every house. Short mode: Gobbet changes only when fed.</p>', img=soon('Gobbet, the pantry creature', 'L1')))
    pg.append(hp(hid, name, 'The short rest', 'Stop. Take a breath. This is a good moment for a snack. Your wounds close and your tired heroes stand a little straighter. When everyone is ready, the door with the limes is waiting.', '<p>This lines up with the real break. Short rest: spend Hit Dice. Everything else resets in the order you like.</p>', img=soon('The boss door, carved with limes', 'J3'), pack=True))
    pg.append(hp(hid, name, 'Room 5: ' + rn[4], c5, d5, img=soon('The boss room', *bossimg), pack=True))
    houses[hid] = dict(name=name, ext=use(ext), slip=use(slip) or use(ext), pages=pg)
    houses[hid]['ext'] = use(ext)

pre = []
RD = {  # the read-aloud pieces from the run sheet
 'prev': "Last time you flew to the North Pole, where the reindeer had gone wild and Santa had gone missing. You found him in a bunker, but the moth-winged stranger called the Hawk got away again. Dormir came home with a piece of the Star's silver. And now everyone in Baldur's Gate knows your names.",
 'g1': "Imagine a world so big that nobody has seen all of it. This is Faerun. It has forests so thick the sunlight reaches the ground in coins, and mountains that poke holes in the clouds. Roads start in one kingdom and end in another, and ships leave harbor and come home with stories nobody believes.",
 'g2': "Under one of those mountains a dragon is asleep. It is not a storybook dragon. It is as long as a river barge, and a hill of gold glitters under its chin. Travelers walk by on tiptoe. They have learned to carry a lantern and never to cough.",
 'g3': "Walk far enough into the right forest and the colors start to get too bright. Flowers glow and lights follow you. The path forgets where it started. That is the Feywild, the land of the fey. People who go in come out with strange gifts and stranger debts.",
 'g4': "At the edge of the sea, on a wide river, sits a city called Baldur's Gate. It has a great old wall and ships from a hundred lands. In the market, one stall will sell you a map, a loaf of bread and a rumor. Everyone here is in a hurry. Nobody can say where to.",
 'g5': "The shop is called Wrapped and Read. Every book on every shelf wears a ribbon, because the family that runs it cannot help themselves. It is usually a quiet shop. Today the line to get in runs out the door and halfway down Wobble Lane.",
}
S = 'Session 3'
pre = [
 hp('', S, 'Gawkers and Gables', "A story about a bookshop, a man with a very large hat, and five houses that need heroes.", '<p><b>Previously (read aloud):</b> ' + RD['prev'] + '</p><p>Run sheet and every room are in the companion. This page set follows the story in order. Turn on DM mode (top right) for hints and notes.</p>', img=use('G5')),
 hp('', S, 'Faerun', RD['g1'], img=use('G1')),
 hp('', S, 'A sleeping dragon', RD['g2'], img=use('G2')),
 hp('', S, 'The Feywild', RD['g3'], img=use('G3')),
 hp('', S, "Baldur's Gate", RD['g4'] + ' Lately the whole city is talking about one thing. Last winter, a few unlikely heroes saved a very famous man from a very cold place.', img=use('G4')),
 hp('', S, 'Wrapped and Read', RD['g5'] + ' Wrapped and Read smells of paper and too many people. Near the front of the line, someone you have never seen is edging toward the shelves, looking for something.', '<p>Katara describes the shop in a sentence. Then Levi walks in for a book. Read: The bell above the door clinks. Someone new reaches the front of the queue, looks at the ribbon and the noise and the two of you, and says, "Is this where I can find a book?"</p>', img=use('G5')),
 hp('', S, 'Squawk delivers the news', "Something fat and grey crash-lands on the windowsill, knocks over a jar of ribbon, and straightens his satchel. He has a rolled newspaper in his beak like a cigar. He drops it on the counter, fluffs up his chest, and says, \"You are welcome. Do I get a crumb, or do I have to editorialize?\"", img=use('E1')),
 hp('', S, 'Stop, thief', "Levi's hand is on the book. Then it is not. A small figure in a patched coat with too many pockets ducks out of the crowd and snatches it. He is already halfway to the door. A glitter tray goes flying. Ribbon streams behind him like a flag.", img=use('G6')),
 hp('', S, 'A man with a hat', 'A hand holding five slips of paper comes through the back window, followed by a hat, followed by a man who seems to be a little smaller than the hat. "Bryan Listington, Listington Properties. Word is you need a home, and I have five real gems."', "<p>Before this, read: The shop door shuts and the noise drops to a mutter. Judy's parents wave you into the back room. One of them sets a kettle on, the other counts heads, and the count comes out one higher than it should. The hat comes off later: antennae, grey dust, and a rustle under the coat.</p>", img=use('E3')),
 dict(type='choose', ch=S, title='Five listings', cap='Bryan fans out five slips of paper. Which one calls to you?', dm='<p>Players choose. Say yes to every reason. Do not steer. The first house cleared becomes their base. Count to three and everyone points at their top choice; Levi breaks a tie.</p>'),
]

head3, _ = rooms(p3.BRYAN) if False else (None, None)
bry = clean(p3.BRYAN)
wrap = clean(p3.WRAP)
post = [
 hp('', 'After the boss', 'Two torn pieces', 'Tucked behind the bed, wrapped in old cloth, are two torn pieces of paper. They are rough on the edges, like pieces of something bigger. Ask Katara what she notices.', '<p>Both map pieces are here, in whichever house they cleared first. Use the Wonder Map Reveal when they lay them in. Do not let anyone draw a partner line in Session 3.</p>', type='link', url=REVEAL, label='Open the Wonder Map Reveal (new tab)', img=None),
 hp('', 'After the boss', 'A knock at the door', '"Paperwork!" calls a cheerful voice from the front step. A very large grey horse sighs.', bry, img=use('E3')),
 dict(type='hunt', game='wagon', ch='Bryan', title="Bryan's wagon", cap='Bryan says he is only a salesman. If you can find proof, he cannot talk his way out. Six things in this wagon will tell you more.', dm='<p>Bryan makes three claims. The receipt book contradicts one (Appendix C). Routes: unmask, chase, fight.</p>'),
 hp('', 'Wrap-up', 'A crate from home', "That evening, a crate arrives from Judy's parents. They could not come themselves. It holds old books and maps with handwritten notes tucked inside, and a map frame with ten empty pockets and the Star already inked in. A scrap of paper on top says: \"You have been in the paper. Here is what the Lyceum would say if the Lyceum could agree.\"", wrap, img=use('G5')),
 hp('', 'Wrap-up', 'Six marks', 'Six small marks, each one a different shape. Which one do you want to follow next?', '<p>Hand out the six lead cards. The table picks Session 4.</p>', img=use('F2')),
]

data = dict(pre=pre, houses=houses, post=post, order=[h[0] for h in H], locks=LOCKS, hunts=HUNTS, img=IMG)
css = open(os.path.join(G, 'storybook', 'storybook.css')).read()
js = open(os.path.join(G, 'storybook', 'storybook.js')).read().replace('__DATA__', json.dumps(data))
body = '''<div class="sb"><div class="top"><span class="brand">Gawkers and Gables</span><span class="pg" id="pgn"></span>
<button class="btn dmbtn" id="dmb" aria-pressed="false" title="Show DM hints and notes">DM mode</button></div>
<div class="prog"><i id="prog"></i></div><main id="page"></main>
<div class="nav"><button class="btn" id="prev">Back</button><button class="btn primary" id="next">Next</button></div></div>
<div class="pop" id="toast" role="status" hidden style="position:fixed;left:50%;bottom:calc(20px + env(safe-area-inset-bottom,0px));transform:translateX(-50%);background:var(--ink);color:var(--bg);padding:10px 18px;border-radius:99px;font-weight:700;z-index:40;max-width:90vw"></div>'''
html = page('Gawkers and Gables Storybook', css, body, js)
open(OUTF, 'w').write(html)
print('wrote', OUTF, len(html) // 1024, 'KB;', len(IMG), 'images')
missing = [(hid, p['title']) for hid, h in houses.items() for p in h['pages'] if p.get('img') is None and p['type'] in ('story', 'lock') and p['title'] not in ('The short rest',) and 'Previously' not in p['title']]
print('pages without a picture:', missing)
