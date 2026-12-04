"""Listington Properties listing cards: five real-estate flyers, one per page (Letter portrait).
Run from the repo root: python3 -I props/generators/make_listing_cards.py
Outputs props/session-3/listing-cards.html; render with props/generators/render_html_pdf.js.
Player-facing: only what Bryan would write. No GM-only material. Photo areas are placeholders for images added later."""
import html

E = html.escape

LISTINGS = [
    dict(no='LP-001', name='The Lantern House', tag='Wake up above the whole harbor.',
         addr='1 Gull Stair, Harbor Cliffs', kind='Lighthouse with cellar and sea cave', beds=4, baths=2, size='Seven floors and a cave',
         price='Owner motivated. Terms friendly.',
         blurb='A real gem on the cliffs. The great lamp keeps the whole tower warm all night, the sea cave comes with its own dock, and the sunrise comes with the view. Birds are part of the neighborhood.',
         rooms=[('Keeper\'s Hall', 'Round kitchen with a stove and a copper kettle that is always almost boiling. The long table seats ten.'),
                ('Four bedrooms', 'Wedge-shaped, each with a sliding-door nook and a window of keeper\'s glass.'),
                ('Bath one', 'Copper tub, heated by pipes from the lamp.'),
                ('Bath two', 'A washroom on the cellar level, with a good strong drain.'),
                ('Reading Room', 'Curved shelves, a window seat and a ladder that slides all the way around.'),
                ('Chart Room', 'A round table of coastline charts that redraw themselves with the tide.'),
                ('Oil Cellar', 'Stone vault with a tall flue. Ready for a forge.'),
                ('Sea Cave and dock', 'A tidal cave with a stone dock and a patched boat.'),
                ('Lamp Room', 'The great lens, a gallery and a view of the whole harbor.')],
         feats=['Heated by the lamp, so no drafts', 'Private dock', 'Four bedrooms, two baths', 'Storage in every barrel'],
         fine='Some wildlife on the premises. Please do not feed the crabs.',
         photo='Exterior: a tall white lighthouse on a cliff at sunrise, a gold lamp in the top, gulls overhead, a stone stair climbing the rock.'),
    dict(no='LP-002', name='The Cloud-Moored Teahouse', tag='Float above it all. Literally.',
         addr='Moored above Berth 12, Baldur\'s Gate harbor', kind='Floating teapot house', beds=4, baths=1, size='Depends on the wind',
         price='Owner motivated. Terms friendly.',
         blurb='A giant porcelain teapot with a view. The spout puffs a steady cloud around the whole house, and that cloud is what keeps you in the air, so please never plug it. Silver ropes tie you to the harbor. Rope ladder to board.',
         rooms=[('Landing', 'A rope ladder, a bell-pull that sounds like rain, and the mooring ropes.'),
                ('Lounge', 'Low tables, cushions and open sides with a view of the whole harbor.'),
                ('The Kettle Kitchen', 'In the belly of the pot. A kettle that whistles when anyone is lonely, and a pantry of teas.'),
                ('Tea Table', 'Seats eight. Always set.'),
                ('Four bedrooms', 'Hammocks that rock with the wind, and round windows that open on the sky.'),
                ('Bath', 'A copper basin and a cloud steam room.'),
                ('Cloud Garden', 'A balcony of cloud where herbs grow in the mist.'),
                ('Spout Deck', 'Where the cloud pours out. Good for watching ships.'),
                ('Lid Loft', 'A small round reading room under the lid, with a telescope.')],
         feats=['Floats', 'Heated by steam', 'No neighbors', 'Four bedrooms, one bath and a steam room'],
         fine='Wind, small playful wildlife and one long-term resident (small, shy). Hold the rope.',
         photo='Exterior: a huge white porcelain teapot with blue flowers floating above a harbor, soft cloud pouring from its spout and wrapping the walls, silver ropes down to a pier, a rope ladder.'),
    dict(no='LP-003', name='Old Gnarl Treehouse', tag='Live in the branches.',
         addr='Old Gnarl, at the end of Mossy Row', kind='Treehouse in a great oak', beds=4, baths=1, size='Five platforms and a crown',
         price='Owner motivated. Terms friendly.',
         blurb='A real gem in the branches. The trunk is hollow, the stairs spiral up inside it, and five platforms hold the rooms, joined by rope bridges. Sunlight through the leaves all day, and honey on the table.',
         rooms=[('Root Hall', 'The front door, a boot rack and a stair that spirals up the inside of the trunk.'),
                ('Hearth Kitchen', 'A real hearth set into the trunk, with herbs on every sill.'),
                ('Dining Deck', 'A long open platform. Seats eight and gets the afternoon sun.'),
                ('Great Room', 'A wide room on the main branch with a view over the city wall.'),
                ('Four bedrooms', 'Round pods on four platforms, with beds that grow out of the roots.'),
                ('Bath', 'A copper tub in a knothole, plus a rain-barrel shower on the deck.'),
                ('Greenhouse Crown', 'A glass-roofed room at the very top, full of green things.'),
                ('Honey Room', 'Amber walls and a tap that pours honey.'),
                ('Open Workshop', 'A platform with open sides, so the smoke goes out. Ready for a forge.')],
         feats=['Rope bridges between rooms', 'Fresh air all year', 'Honey on tap', 'Four bedrooms, one bath and an outdoor shower'],
         fine='A tenant (green, helpful) comes with the property. Some stinging insects. She has views.',
         photo='Exterior: a huge old oak with a spiral stair around its trunk, five wooden platforms with round windows linked by rope bridges, a glass crown at the top, warm lantern light.'),
    dict(no='LP-004', name='Thimble Cottage', tag='Cozy. Tiny. Roomy. Pick two.',
         addr='9 Thimble Lane, between the cobbler and the chandler', kind='Standalone cottage', beds=4, baths=2, size='Eight feet by six outside. Ask the cottage inside.',
         price='Owner motivated. Terms friendly.',
         blurb='Smaller than it looks from the street, and much bigger than it looks from the street once you are in. Duck at the door. Round window with a flower box. The door sticks, so give it a nudge.',
         rooms=[('Hall of Coats', 'Hooks that lengthen to meet your hand, and floor tiles that glow softly under every step.'),
                ('Long Kitchen', 'A kettle that is always the right temperature and a pantry restocked each morning.'),
                ('Dining Table', 'Seats ten. Always set for tea.'),
                ('Great Room', 'A round room with a hearth, three armchairs that fit the sitter and a rug woven as a map of Baldur\'s Gate.'),
                ('Four bedrooms', 'Blank nameplates. The room furnishes itself to whatever the sleeper describes.'),
                ('Bath one', 'A clawfoot tub by a round window.'),
                ('Bath two', 'A small, bright powder room.'),
                ('Smithy', 'A stone forge off the back garden. The chimney is too small, but it draws anyway.'),
                ('Conservatory and Attic', 'A glass room of living plants, and a round roof window with a telescope above.')],
         feats=['Doors adjust to your height', 'Pantry restocked daily', 'Back garden with a forge', 'Four bedrooms, two baths'],
         fine='Duck at the door. The kitchen staff is small, silver and chatty.',
         photo='Exterior: a tiny storybook cottage the size of a garden shed, wedged between two shops, round window with a flower box, a brass bell-pull shaped like a key.'),
    dict(no='LP-005', name='The Upside-Down House', tag='A unique perspective.',
         addr='14 Topsy Terrace', kind='House built upside down', beds=4, baths=2, size='Three floors, depending which way you count',
         price='Owner motivated. Terms friendly.',
         blurb='From the street it is an ordinary house with the chimney on the wrong end. Walk through the door in the roof and drop onto the ceiling, which is now the floor. Good for guests who like a story.',
         rooms=[('Roof Door', 'The way in. Drop onto the ceiling-floor, or walk the walls.'),
                ('Gravity Hall', 'A long hall where the house is always ready to turn a little.'),
                ('Library', 'Shelves on the ceiling, a reading chair on the floor. The books stay put.'),
                ('Kitchen', 'The stove is upside down. The soup stays in the pot, somehow.'),
                ('Dining Table', 'Bolted to what is now the ceiling. Seats eight.'),
                ('Four bedrooms', 'Beds bolted to what is now the ceiling. Sleep is possible.'),
                ('Bath one', 'A tub with a lid. Keep the lid on.'),
                ('Bath two', 'A sink and a mirror, hung the right way up.'),
                ('Chimney Forge', 'The chimney points down, so a forge there draws perfectly.')],
         feats=['A hanging garden under the eaves', 'No stairs to the roof', 'Chimney forge', 'Four bedrooms, two baths'],
         fine='Some adjustment of your sense of direction may be required. Ceiling-dwelling beetles remain in residence.',
         photo='Exterior: an ordinary two-story house built upside down, a front door high up in the roof, the chimney pointing at the ground, a hanging garden under the eaves, a sign that says THIS WAY UP.'),
]

CSS = '''@page{size:Letter;margin:0}*{box-sizing:border-box}html,body{margin:0;background:#fff;color:#1b1a17}
body{font:10pt/1.4 Georgia,"Times New Roman",serif}
.pg{width:8.5in;height:11in;page-break-after:always;break-after:page;position:relative;padding:.4in .45in .35in;overflow:hidden}
.pg:last-child{page-break-after:auto}
.band{background:#14365c;color:#fff;display:flex;justify-content:space-between;align-items:center;padding:7px 14px;border-radius:4px}
.band b{font:800 13pt system-ui,Arial,sans-serif;letter-spacing:.06em}.band i{font:italic 10pt Georgia,serif;color:#cfe0f4}
.band .no{font:700 9pt system-ui,Arial,sans-serif;letter-spacing:.08em;color:#cfe0f4}
.photo{margin-top:10px;height:3.9in;border:2px dashed #8aa0b8;border-radius:4px;background:repeating-linear-gradient(45deg,#f3f6fa,#f3f6fa 12px,#eaf0f6 12px,#eaf0f6 24px);display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;padding:14px 40px;color:#5c6f85}
.photo b{font:700 10pt system-ui,Arial,sans-serif;letter-spacing:.1em}.photo span{font:italic 8.6pt Georgia,serif;margin-top:6px;max-width:5.4in}
h1{font:800 24pt Georgia,serif;margin:12px 0 0;line-height:1.05}
.tag{font:italic 12pt Georgia,serif;color:#444;margin:2px 0 0}
.addr{font:600 10.5pt system-ui,Arial,sans-serif;margin:4px 0 0;color:#14365c}
.stats{display:flex;gap:0;margin:10px 0 0;border:1.5px solid #14365c;border-radius:4px;overflow:hidden}
.stats div{flex:1;padding:6px 8px;border-right:1.5px solid #14365c;text-align:center}.stats div:last-child{border-right:0}
.stats b{display:block;font:800 15pt system-ui,Arial,sans-serif;color:#14365c;line-height:1.1}.stats span{font:600 7.4pt system-ui,Arial,sans-serif;letter-spacing:.1em;text-transform:uppercase;color:#555}
.stats div.w{flex:2.1}.stats div.w b{font:700 9.4pt system-ui,Arial,sans-serif;padding-top:3px}
.blurb{margin:10px 0 0;font-size:11.4pt;line-height:1.45}
h2{font:800 8.4pt system-ui,Arial,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#14365c;border-bottom:1.5px solid #14365c;margin:11px 0 4px;padding-bottom:2px}
.rooms{columns:2;column-gap:22px;font-size:9.8pt;line-height:1.35}
.rooms p{margin:0 0 5px;break-inside:avoid}.rooms b{font-family:system-ui,Arial,sans-serif;font-size:9.2pt}
.feats{display:flex;flex-wrap:wrap;gap:4px 14px;font:600 9.6pt system-ui,Arial,sans-serif;margin:0}.feats span:before{content:"\\2713 ";color:#14365c}
.foot{position:absolute;left:.45in;right:.45in;bottom:.35in;display:flex;justify-content:space-between;align-items:flex-end;gap:14px;border-top:2px solid #14365c;padding-top:7px}
.foot .agent{font:600 9pt system-ui,Arial,sans-serif}.foot .agent b{font:800 11pt Georgia,serif;display:block}
.foot .price{font:800 10pt system-ui,Arial,sans-serif;color:#14365c}
.fine{font:italic 7.8pt Georgia,serif;color:#555;max-width:3.3in;text-align:right}
.stamp{display:inline-block;border:2px solid #a3231b;color:#a3231b;font:800 8pt system-ui,Arial,sans-serif;letter-spacing:.1em;padding:2px 7px;transform:rotate(-4deg);margin-left:8px}'''


def page(i, L):
    rooms = ''.join('<p><b>%s.</b> %s</p>' % (E(a), E(b)) for a, b in L['rooms'])
    feats = ''.join('<span>%s</span>' % E(f) for f in L['feats'])
    return ('<div class="pg"><div class="band"><b>LISTINGTON PROPERTIES</b><i>A real gem.</i><span class="no">%s</span></div>'
            '<div class="photo"><b>PHOTO GOES HERE</b><span>%s</span></div>'
            '<h1>%s</h1><p class="tag">%s</p><p class="addr">%s</p>'
            '<div class="stats"><div><b>%d</b><span>Bedrooms</span></div><div><b>%d</b><span>Bathrooms</span></div>'
            '<div class="w"><b>%s</b><span>Size</span></div><div class="w"><b>%s</b><span>Type</span></div></div>'
            '<p class="blurb">%s</p><h2>Room by room</h2><div class="rooms">%s</div><h2>Highlights</h2><p class="feats">%s</p>'
            '<div class="foot"><div class="agent"><b>Bryan Listington</b>Listington Properties<span class="stamp">PRIME LISTING</span></div>'
            '<div class="price">%s</div><div class="fine">%s</div></div></div>'
            % (L['no'], E(L['photo']), E(L['name']), E(L['tag']), E(L['addr']), L['beds'], L['baths'], E(L['size']), E(L['kind']),
               E(L['blurb']), rooms, feats, E(L['price']), E(L['fine'])))


def build():
    body = ''.join(page(i, L) for i, L in enumerate(LISTINGS))
    return '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Listington Properties: Listing Cards</title><style>' + CSS + '</style></head><body>' + body + '</body></html>'


if __name__ == '__main__':
    open('props/session-3/listing-cards.html', 'w').write(build())
    print('ok')
