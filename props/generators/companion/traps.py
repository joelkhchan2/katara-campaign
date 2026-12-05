"""Two saving-throw traps per house, plus the hidden scroll and potion in each Hidden Objects room.
Used by crawls5.py (companion) and make_storybook.py. Traps teach a different save in each house (DC 12, level 3 party, never deadly)."""

TEACH = 'A saving throw is a d20 roll plus your ability modifier (plus your proficiency bonus if your class is good at that save). Beat the DC and you dodge it.'

TRAPS = {
 'lantern': [
  dict(name='The Slick Steps', ability='DEX', dc=12, before='room 2', img='T1-Lantern-Slick-Steps',
       see='Inside the tower door the stone steps drop to the dock hall. They are green with weed and shiny with spray. The cave below breathes in and out.',
       spot='Perception or Nature DC 10: the weed and the shine are obvious.',
       avoid='Sand or a rope handrail, or walking slowly with a hand on the wall, lets them skip the save.',
       fail='They slip, slide 10 feet to the bottom, take 1d6 bludgeoning damage and land prone.', ok='They keep their balance.'),
  dict(name='The Oil Fumes', ability='CON', dc=12, before='room 4', img='T2-Lantern-Oil-Fumes',
       see='A narrow cellar passage leads toward the kitchen. A cracked jar of lamp oil leaks onto the floor. The air smells sharp and sweet.',
       spot='Investigation or Perception DC 12: a cracked jar and a spreading puddle.',
       avoid='Covering their faces with a cloth, opening the little window (an action) or plugging the crack (DC 10 Dexterity check) lets them skip the save.',
       fail='They cough and gag, take 1d6 poison damage and have disadvantage on their next attack roll.', ok='Half damage (round down), and no coughing. This is the half-on-success rule.')],
 'thimble': [
  dict(name='The Pin Volley', ability='DEX', dc=12, before='room 2', img='T3-Thimble-Pin-Volley',
       see='The dining room door stands ajar. A thin red thread is stretched across the doorway at ankle height. On the mantel across the room a fat tomato pincushion sits very still.',
       spot='Investigation DC 12 notices the thread. Anyone who steps over it carefully is safe. This pincushion is the one on the dining-room mantel, not the room 3 one.',
       avoid='Cutting the thread (any blade), stepping over it, or holding a shield up.',
       fail='A volley of pins flies out of the pincushion. 1d6 piercing damage.', ok='They duck and the pins rattle off the wall.'),
  dict(name='The Patchwork Hall', ability='INT', dc=12, before='room 4', img='T4-Thimble-Patchwork-Hall',
       see='Patchwork curtains hang in rows down a narrow hall. Each one is a different colour, and the hall seems to go on and on. A kitchen smell is somewhere ahead, or behind.',
       spot='Arcana or Investigation DC 12: the curtains are stitched in a loop, a clever seamstress illusion.',
       avoid='Following the thread on the floor, or closing their eyes and feeling along the wall, lets them walk straight through.',
       fail='They wander in circles. They cannot take reactions and have disadvantage on their next attack roll or ability check, until the end of their next turn.', ok='They see through the trick and find the kitchen door.')],
 'gnarl': [
  dict(name='The Sleepy Blossoms', ability='WIS', dc=12, before='room 2', img='T5-Gnarl-Sleepy-Blossoms',
       see='Pale flowers hang over the doorway to the Root Hall. They hum a very soft lullaby, and a little gold pollen drifts down like snow.',
       spot='Nature or Perception DC 12: this is sleep-pollen, and the hum is part of it.',
       avoid='Covering the nose and mouth, holding their breath, or blowing the pollen away.',
       fail='They grow drowsy. Disadvantage on attack rolls and ability checks until the end of their next turn.', ok='They stay wide awake. Willpower is a Wisdom save.'),
  dict(name='The Grabby Vines', ability='STR', dc=12, before='room 4', img='T6-Gnarl-Grabby-Vines',
       see='The hearth passage is thick with roots and soft green vines. Every now and then one twitches, a bit like a sleeping cat.',
       spot='Perception DC 12 notices a vine twitching. Sorrel (if she is with them) can ask them to stop.',
       avoid='Stepping only on the bare stone path (Investigation DC 10 shows it), or a soothing word (Nature DC 10).',
       fail='Vines wrap around their legs and they are restrained. They can use an action for a Strength (Athletics) check DC 12 to break free, or cut the vines (AC 10, 5 hit points).', ok='They shake the vines off before they get a grip.')],
 'teahouse': [
  dict(name='The Echo Chimes', ability='CHA', dc=12, before='room 2', img='T7-Teahouse-Echo-Chimes',
       see='At the top of the rope ladder, silver wind chimes hang across the door. When a wind blows they ring, and the ring sounds a little like voices.',
       spot='Perception DC 12: the chimes copy what they hear, a half-second late.',
       avoid='Whispering, or wrapping the chimes in a cloth (Sleight of Hand DC 10).',
       fail='Their voice rings back in a silly loud echo. Disadvantage on Stealth and on their next Charisma check until the end of their next turn, and the cloud pups notice them first.', ok='They keep their composure. Force of personality is a Charisma save.'),
  dict(name='The Steam Vent', ability='CON', dc=12, before='room 4', img='T8-Teahouse-Steam-Vent',
       see='The floor of the pantry corridor is dotted with small brass grilles. One of them hisses, softly, then louder. A white cloud is gathering.',
       spot='Perception DC 10: a hissing grille.',
       avoid='Closing the valve (Dexterity check DC 10), or the spare valve from room 3, which shuts it automatically (it is not used up).',
       fail='A burst of hot steam. 1d6 fire damage.', ok='Half damage, from stepping back in time.')],
 'galleon': [
  dict(name='The Rolling Barrels', ability='STR', dc=12, before='room 2', img='T9-Galleon-Rolling-Barrels',
       see='The main deck tilts toward the sea. At the high end of the deck three barrels sit tied with a single old rope. The rope creaks every time the wind blows.',
       spot='Perception DC 12: the rope is frayed and the barrels are heavy.',
       avoid='Cutting the rope first, wedging the barrels, or bracing against the mast.',
       fail='The rope snaps and the barrels roll. They are knocked prone, slide 10 feet and take 1d4 bludgeoning damage.', ok='They hold the rigging tight and the barrels roll past.'),
  dict(name='The Parrot Lure', ability='WIS', dc=12, before='room 4', img='T10-Galleon-Parrot-Lure',
       see='A cheerful voice calls from the dark rigging: "Jump overboard, matey! Treasure below!" It sounds a lot like a sea captain. Under the voice, the broken rail is just a step away.',
       spot='Insight DC 12: the voice is a parrot copying a captain.',
       avoid='Covering their ears or tying a rope to the mast.',
       fail='They step toward the rail and fall 10 feet into the rope net slung under it (the net is in the trap picture, not on the floor plan). 1d6 bludgeoning damage. A rope helps them up.', ok='They shake it off. Not being tricked is a Wisdom save.')],
}

LOOT = {  # scroll (a first-level cleric spell so Dormir can use it) and a Potion of Healing hidden in every Hidden Objects room
 'lantern': dict(scroll='Spell scroll (Guiding Bolt)', scroll_nudge='A rolled scroll with a red wax seal is tucked high between brass instruments.', potion_nudge='A small red bottle sits among the jars on the biscuit shelf.',
                 scroll_where='tucked between the brass instruments on the top shelf', potion_where='among the jars on the biscuit shelf'),
 'thimble': dict(scroll='Spell scroll (Sanctuary)', scroll_nudge='A rolled scroll with a red wax seal is sticking out of the umbrella stand.', potion_nudge='A small red bottle is tucked into a boot.',
                 scroll_where='sticking out of the umbrella stand', potion_where='tucked into a boot'),
 'gnarl': dict(scroll='Spell scroll (Healing Word)', scroll_nudge='A rolled scroll with a red wax seal is tied to a bundle of hanging herbs.', potion_nudge='A small red bottle is standing in a row of seed jars.',
               scroll_where='tied to a bundle of hanging herbs', potion_where='in the row of seed jars on the shelf'),
 'teahouse': dict(scroll='Spell scroll (Bless)', scroll_nudge='A rolled scroll with a red wax seal is tucked inside a teapot.', potion_nudge='A small red bottle is hiding among the sugar bowls.',
                  scroll_where='tucked inside a teapot', potion_where='among the sugar bowls'),
 'galleon': dict(scroll='Spell scroll (Cure Wounds)', scroll_nudge='A rolled scroll with a red wax seal is in the chart-case barrel.', potion_nudge='A small red bottle is in the hammock.',
                 scroll_where='in a leather chart case in the barrel', potion_where='in the hammock'),
}
POTION = 'Potion of Healing'


def trap_html(t, n):
    return ('<h3>Trap %s: %s <span class="tag">%s save, DC %s, before %s</span></h3>' % (n, t['name'], t['ability'], t['dc'], t['before'])
            + '<div class="read">%s</div>' % t['see']
            + '<ul><li><b>Notice:</b> %s</li><li><b>Avoid:</b> %s</li><li><b>Save: %s DC %s.</b> Fail: %s Success: %s</li></ul>'
              '<p><b>Teach it.</b> Say: "Roll a d20 and add your %s modifier." %s Ask: "What does your character do?" before any roll, and give a clever answer a bonus or a free pass.</p>' % (
                t['spot'], t['avoid'], t['ability'], t['dc'], t['fail'], t['ok'], t['ability'], TEACH))
