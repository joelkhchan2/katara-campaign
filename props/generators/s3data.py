"""Session 3 puzzle data in one place: the five word locks and the six Hidden Objects scenes.
Used by the Storybook, the Word Locks and Hidden Objects pages (DM and players) and anything else that needs them.
Coordinates are percent of the picture (x, y) and percent of its width (r), placed by eye on the delivered art."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'companion'))
import traps as TR

LOCKS = [
 dict(id='lantern', tab='The Gate Lock', house='Lantern House', img='D1-The-Gate-Lock', answer='FLAME',
      riddle='I am fed at dusk and starve at dawn.\nI climb the wall but have no feet.\nGive me water and I am gone.',
      hints=['What does a lighthouse keeper tend all night?', 'It starts with F.'],
      reward='The gate swings open. A tin box in the gatehouse holds 20 gp and a note that the lamp room is sealed.'),
 dict(id='thimble', tab='The Thimble Door', house='Thimble Cottage', img='J1-Thimble-Door-Lock', answer='QUILT',
      riddle='What a seamstress makes from scraps of every colour.',
      hints=['It is a bed covering sewn from patches.', 'It starts with Q.'],
      reward='The five thimbles stop spinning and the door opens. 20 gp in a tea tin by the door.'),
 dict(id='gnarl', tab='The Trunk Door', house='Old Gnarl Treehouse', img='D2-The-Trunk-Door', answer='GLADE',
      riddle='Where the trees step back and the sun comes in,\ndeer step out to feed.\nWhat is this place?',
      hints=['A clearing in the forest.', 'It starts with G.'],
      reward='The five wooden rings click and the door opens. An acorn-cap pouch in a hollow knot beside the door holds 20 gp.'),
 dict(id='teahouse', tab='The Porcelain Door', house='Cloud-Moored Teahouse', img='J2-Teahouse-Door-Lock', answer='STEAM',
      riddle='It escapes from a kettle and fogs the window.',
      hints=['What puffs out of a kettle?', 'It starts with S.'],
      reward='The five brass dials whistle and the door opens. 20 gp in a teapot by the door.'),
 dict(id='galleon', tab='The Cabin Lock', house='Stranded Galleon', img='D3-The-Cabin-Lock', answer='RUNES',
      riddle='What the shipwright cut to keep the sea honest.',
      hints=['What are the marks the dwarves carve called?', 'It starts with R.'],
      reward='The five stone slots settle and the hatch opens. 20 gp in a boot beside it. Dormir can read the dwarven runes.'),
]


def I(id, name, xyr, nudge, found, what, helper=False):
    x, y, r = xyr
    return dict(id=id, name=name, x=x, y=y, r=r, nudge=nudge, found=found, what=what, helper=helper)


def loot(h, sxyr, pxyr):
    L = TR.LOOT[h]
    return [dict(I('scroll', 'Rolled scroll with a red seal', sxyr, L['scroll_nudge'], 'A spell scroll with a red wax seal: ' + L['scroll'] + '.', 'A rolled-up paper tied shut with a blob of red wax.'), pack=L['scroll']),
            dict(I('potion', 'Small red bottle', pxyr, L['potion_nudge'], 'A small red bottle. It is a Potion of Healing.', 'A little glass bottle of red liquid with a cork.'), pack=TR.POTION)]


SCENES = [
 dict(id='lantern', tab='The Chart Room', house='Lantern House', img='I1-Lantern-Chart-Room', title='The Chart Room',
      why='Eight things are hidden in the chart room. One of them will help you in the room under the lamp.',
      reward='Helper item: the signal mirror (bounces the lamp beam in room 5). Plus 30 gp in the biscuit tin.',
      items=[I('mirror', 'Signal mirror', (42, 41, 3.5), 'Something small, round and shiny is propped in a jar.', 'A small round signal mirror.', 'A small round mirror on a handle.', True),
             I('compass', 'Brass compass', (24, 77, 4), 'On the big map table.', 'A brass compass.', 'A round brass case with a needle that points north.'),
             I('spyglass', 'Spyglass', (73, 79, 4), 'Half under a chart.', 'A brass spyglass.', 'A short brass tube for looking at faraway things.'),
             I('bottle', 'Ship in a bottle', (22, 30, 5), 'On a shelf.', 'A tiny ship in a bottle.', 'A little sailing ship inside a glass bottle.'),
             I('conch', 'Conch shell', (67, 43, 3.5), 'On the windowsill.', 'A spiral conch shell.', 'A big spiral seashell.'),
             I('map', 'Ribbon-tied map', (90, 43, 5), 'Rolled up in the barrel.', 'A rolled map with a red ribbon.', 'A rolled paper map tied with a red bow.')] + loot('lantern', (31, 20, 4), (15, 47, 2.5)),
      bonus=[]),
 dict(id='thimble', tab='The Hall of Coats', house='Thimble Cottage', img='I2-Thimble-Hall-of-Coats', title='The Hall of Coats and Sewing Room',
      why='Eight things are hidden in the hall. One of them will help you in the bedroom at the back.',
      reward='Helper item: the lodestone (pulls metal; Biscuit hates it). Plus 30 gp from a button tin and a gold button (5 gp). The scissors, letters and calendar are in the picture as evidence. Do not point at them.',
      items=[I('lode', 'Lodestone on a string', (27, 44, 3), 'A red string hangs from a coat pocket.', 'A horseshoe-shaped lodestone on a red string.', 'A red and silver horseshoe magnet.', True),
             I('thimble', 'Brass thimble', (21, 65, 2.5), 'On the hall table.', 'A brass thimble.', 'A tiny metal cap that goes on a finger for sewing.'),
             I('buttons', 'Tin of buttons', (43, 57, 4), 'Somewhere a tin is rattling with buttons.', 'A tin of buttons.', 'A round tin full of buttons.'),
             I('tape', 'Yellow tape measure', (32, 64, 4), 'Look for a bright yellow ribbon with numbers.', 'A yellow tape measure.', 'A long yellow ribbon marked with lines for measuring.'),
             I('pin', 'Tomato pincushion', (32, 57, 3), 'A little red tomato with pins in it.', 'A tomato pincushion.', 'A red cushion shaped like a tomato, full of pins.'),
             I('thread', 'Red thread', (87, 90, 3), 'Poking out from under the rug.', 'A spool of red thread.', 'A spool of red thread.')] + loot('thimble', (78, 44, 3.5), (56, 54, 2.5)),
      bonus=[]),
 dict(id='gnarl', tab='The Great Room', house='Old Gnarl Treehouse', img='I3-Gnarl-Great-Room', title='The Great Room',
      why='Eight things are hidden in the great room. Two of them will help you in the honey room at the top.',
      reward='Helper items: the bee smoker and the wool blanket. Plus 30 gp in the honey jar and the honey jar itself (a jar that does not run out).',
      items=[I('smoker', 'Bee smoker', (16, 35, 4), 'A tin can with bellows, on the hearth.', 'A tin bee smoker with a bellows.', 'A metal can with a little bellows that puffs smoke to calm bees.', True),
             I('blanket', 'Wool blanket', (30, 58, 5), 'Folded up on a chair.', 'A thick wool blanket.', 'A thick folded blanket.', True),
             I('hat', "Beekeeper's hat with veil", (34, 26, 5), 'Hanging on a hook.', "A beekeeper's veiled hat.", 'A hat with a net hanging down to keep bees off your face.'),
             I('dipper', 'Honey dipper', (81, 66, 3.5), 'Standing in a jar.', 'A wooden honey dipper.', 'A wooden stick with grooves at the end for scooping honey.'),
             I('honey', 'Jar of honey', (85, 15, 4), 'On the shelf.', 'A jar of golden honey.', 'A glass jar of golden honey.'),
             I('cup', 'Acorn-cap teacup', (61, 76, 3.5), 'On the table.', 'An acorn-cap teacup.', 'A teacup shaped like an acorn.')] + loot('gnarl', (71, 15, 3.5), (88, 29, 2.5)),
      bonus=[]),
 dict(id='teahouse', tab='The Steam Valve', house='Cloud-Moored Teahouse', img='I5-Teahouse-Lounge', title='The Lounge',
      why='The spout\'s steam valve has lost six brass fittings, scattered around the lounge. Put them back and the spout will breathe again. Two more things are hidden here too.',
      reward='Helper item: a spare valve (vents the lid room\'s cloud). The house rises an inch and the chimes ring. Optional finds: silver teaspoon (5 gp), brass candle lantern (10 gp).', award='A spare valve',
      items=[I('wheel', 'Valve wheel', (18, 71, 4.5), 'Somebody sat on a cushion with something round and brassy.', 'A brass wheel, under the big red cushion.', 'A round brass wheel you turn, like a tiny steering wheel.'),
             I('gauge', 'Pressure gauge', (38, 62, 3.5), 'One teacup is holding more than tea.', 'A round pressure gauge, in a teacup.', 'A round dial with a needle. It shows how hard the steam is pushing.'),
             I('cork', 'Cork stopper', (55, 66, 3.5), 'The sugar bowl has an extra lump.', 'A cork, hiding in the sugar bowl.', 'A plug made of cork, like the top of a bottle.'),
             I('ring', 'Washer ring', (77, 25, 2.5), 'Things that hang with the spoons.', 'A flat brass ring on the spoon hooks.', 'A flat brass ring with a hole in the middle.'),
             I('whistle', 'Whistle cap', (86, 55, 2.5), 'Behind a chair, down low.', 'A little domed whistle cap, behind the chair.', 'A little brass cap that whistles when steam comes out.'),
             I('knob', 'Steam knob', (29, 29, 3), 'A windowsill with a view of the clouds.', 'A brass knob, on the windowsill.', 'A round brass handle you twist.')] + loot('teahouse', (48, 34, 3), (62, 72, 3)),
      bonus=[dict(id='spoon', name='Silver teaspoon', x=38, y=76, r=3, gp=5, found='A silver teaspoon on a saucer. Worth 5 gp.', what='A small spoon for stirring tea.'),
             dict(id='lantern', name='Brass lantern', x=69, y=64, r=3, gp=10, found='A small brass candle lantern, still warm. Worth 10 gp.', what='A little lamp with a handle and a candle inside.')]),
 dict(id='galleon', tab='The Great Cabin', house='Stranded Galleon', img='I4-Galleon-Great-Cabin', title='The Great Cabin',
      why='Eight things are hidden in the great cabin. One of them will help you in the flooded cabin below.',
      reward='Helper item: the rope with a grappling hook. Plus 30 gp in the tankard. The captain\'s coat and unfinished letter are in the picture as evidence.',
      items=[I('rope', 'Rope with a grappling hook', (89, 77, 6), 'Iron prongs poke out of a coil of rope.', 'A coil of rope with a small iron grappling hook.', 'A coil of rope with a metal hook on the end.', True),
             I('sextant', 'Brass sextant', (32, 50, 4.5), 'On the chart table.', 'A brass sextant.', 'A brass tool sailors use to measure the stars.'),
             I('glass', 'Sand hourglass', (55, 45, 2.5), 'A small glass with sand in it.', 'A small sand hourglass.', 'A glass timer with sand inside.'),
             I('tankard', 'Pewter tankard', (19, 55, 3.5), 'Something shiny and mug-shaped.', 'A pewter tankard.', 'A big metal mug with a handle.'),
             I('feather', 'Parrot feather', (41, 49, 3), 'Sticking out of an inkwell.', 'A bright parrot feather.', 'A bright rainbow feather.'),
             I('bell', 'Brass ship\'s bell', (73, 21, 3), 'On a shelf.', 'A little brass ship\'s bell.', 'A small brass bell.')] + loot('galleon', (13, 69, 4.5), (86, 42, 3)),
      bonus=[]),
]

WAGON = dict(id='wagon', tab="Bryan's Wagon", house='Proof for the confrontation', img='C3-Bryans-Wagon', title="Bryan's Wagon",
             why='Bryan says he is only a salesman. If you can find proof, he cannot talk his way out. Six things in his wagon will tell you more.',
             reward='Six proofs found. Bryan cannot talk his way out. The receipt book points the party at the other four listings.',
             items=[I('hat', 'Big hat', (36, 41, 7), 'Something with a wide brim, half under a rug.', 'Bryan\'s hat. Inside the lining is a sleeve for antennae. The brim is dusty with grey moth powder.', 'A big floppy hat.'),
                    I('coin', 'Moth coin', (35.7, 76.8, 4), 'Something shiny on the red rug at the bottom.', 'A gold coin stamped with a tiny moth. It matches the coins Pocket got from the brick on Wobble Lane.', 'A gold coin with a tiny moth on it.'),
                    I('book', 'Leather notebook', (62.8, 67.5, 5), 'On the cream cloth, with a clasp.', 'Bryan\'s receipt book. All five addresses, with notes: "inner rooms, two pieces, guarded."', 'A small leather notebook.'),
                    I('tag', 'Moth luggage tag', (72.9, 40.7, 4), 'Paper tags hang off every crate. Only one has a stamp on it.', 'A luggage tag stamped with the same tiny moth as the coins.', 'A paper tag on a string, with a stamp.'),
                    I('vial', 'Little glass bottle', (16.8, 78.8, 3.2), 'Down low at the left, corked and small.', 'A corked bottle of grey powder. It matches the dust on the hat brim: moth powder.', 'A tiny corked bottle of grey powder.'),
                    I('mothlamp', 'Smoky lantern', (72.9, 16.1, 6), 'Something hangs from the post, lit, high on the right.', 'Bryan\'s lantern, scratched with five tally marks, the glass grey with moth dust.', 'A lantern with smoky glass.')],
             bonus=[dict(id='amethyst', name='Purple crystals', x=13.2, y=70.7, r=3.4, gp=5, found='A cluster of amethyst crystals. Worth 5 gp.', what='A cluster of purple crystals.'),
                    dict(id='spoons', name='Silver spoons', x=28.5, y=65.5, r=6, gp=10, found='A set of silver spoons in a brass dish. Worth 10 gp.', what='A set of matching spoons.'),
                    dict(id='astrolabe', name='Brass astrolabe', x=63.4, y=24.7, r=5.5, gp=20, found='A brass astrolabe, a star-finding instrument. Worth 20 gp.', what='A brass circle of rings for finding stars.')])

ALL_SCENES = SCENES + [WAGON]
