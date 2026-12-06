"""Typed, fillable level 3 character sheets (PDF form fields). Every field stays editable.
Run from the repo root: python3 -I props/generators/make_fillable_sheets.py
Output: props/standing/Sheet-<Name>.pdf, plus Sheet-Blank.pdf.
Prefilled from the Session 3 table, characters/*.md and make_starter_sheets.py. Values marked (check) are guesses."""
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.colors import black, HexColor

W, H = letter
AB = ['STR', 'DEX', 'CON', 'INT', 'WIS', 'CHA']
SK = [('Acrobatics', 'DEX'), ('Animal Handling', 'WIS'), ('Arcana', 'INT'), ('Athletics', 'STR'), ('Deception', 'CHA'),
      ('History', 'INT'), ('Insight', 'WIS'), ('Intimidation', 'CHA'), ('Investigation', 'INT'), ('Medicine', 'WIS'),
      ('Nature', 'INT'), ('Perception', 'WIS'), ('Performance', 'CHA'), ('Persuasion', 'CHA'), ('Religion', 'INT'),
      ('Sleight of Hand', 'DEX'), ('Stealth', 'DEX'), ('Survival', 'WIS')]
PB = 2
GREY = HexColor('#eef1f6')


def mod(s):
    return (s - 10) // 2


def sg(n):
    return '%+d' % n


C = {}
C['Judy'] = dict(
    name='Judy', player='Katara', cls='Fighter 3 (Eldritch Knight)', race='Elf (Christmas elf)', bg='Raised at the North Pole',
    ab=dict(STR=16, DEX=15, CON=14, INT=13, WIS=10, CHA=10), saves=['STR', 'CON'], skills={'Athletics': 1, 'Perception': 1},
    ac='18', hp='31', speed='30 ft', hd='3d10',
    attacks='Longsword: +5 to hit, 1d8+5 slashing (Dueling). Two hands: 1d10+3.\n'
            'Longbow: +4 to hit, 1d8+2 piercing, 150/600 ft.\n'
            'Shocking Grasp (cantrip): spell attack +3, 1d8 lightning, advantage vs metal armor, target loses its reaction.',
    features='Fighting Style: Dueling (+2 damage with a one-handed weapon and no other weapon).\n'
             'Second Wind: bonus action, heal 1d10+3. Once per short rest.\n'
             'Action Surge: one extra action on your turn. Once per short rest.\n'
             'Weapon Bond: bond with your weapon; you cannot be disarmed of it and can call it to your hand (bonus action).\n'
             'Elf: Darkvision 60 ft, advantage vs charm, no magic sleep, Trance (4-hour rest).',
    spells='Spell save DC 11, spell attack +3 (Intelligence). 1st-level slots: 2.\n'
           'Cantrips: Shocking Grasp, Mage Hand.\n'
           '1st level: Burning Hands (15-ft cone, Dex save DC 11, 3d6 fire, half on a pass). ______________ . ______________ .\n'
           '(Shield is a good pick: reaction, +5 AC until your next turn.)',
    pet='',
    items='Breastplate, shield, longsword, longbow and arrows.\nHelm of Telepathy: Detect Thoughts at will; Suggestion once a day (DC 13).\n'
          'Astrolabe (20 gp). Rope of climbing. Health potions: ___.\nBook: "Art of the ____ Book".\n'
          'Nog Wild: drink for 2d4 temp HP, then roll d100 for a random effect.\nCocoa Thermos: 5 temp HP and advantage against cold.',
    gold='150 (check)', notes='Langs: Common, Elvish, + ______.')
C['Dormir'] = dict(
    name='Dormir Amberforge', player='Gabrielle', cls='Cleric 3 (Light domain)', race='Mountain dwarf', bg='Amberspire smith family',
    ab=dict(STR=16, DEX=14, CON=14, INT=10, WIS=15, CHA=10), saves=['WIS', 'CHA'],
    skills={'History': 1, 'Insight': 1, 'Medicine': 1, 'Persuasion': 1, 'Religion': 1},
    ac='18', hp='25 (check)', speed='25 ft', hd='3d8',
    attacks='Battleaxe: +5 to hit, 1d8+3 slashing. Two hands: 1d10+3.\nLight crossbow: +4 to hit, 1d8+2 piercing, 80/320 ft.\n'
            'Sacred Flame (cantrip): Dex save or 1d8 radiant.\nWord of Radiance (cantrip): enemies within 5 ft, Con save or 1d6 radiant.',
    features='Channel Divinity (1 per rest): Turn Undead, or Radiance of the Dawn (30 ft, dispels magical darkness, '
             'enemies take 2d10+3 radiant, Con save for half).\n'
             'Warding Flare: reaction, attacker within 30 ft has disadvantage. Uses = Wis mod (2) per long rest.\n'
             'Dwarf: Darkvision 60 ft, resistance to poison, advantage on saves vs poison, Stonecunning.',
    spells='Spell save DC ___ , spell attack ___ (Wisdom). Table used DC 13; Wis 15 works out to DC 12, +4.\n'
           'Slots: 1st 4, 2nd 2.  Cantrips: Light, Guidance, Sacred Flame, Word of Radiance.\n'
           'Domain (always ready): Burning Hands, Faerie Fire, Flaming Sphere, Scorching Ray.\n'
           'Prepared (Wis + 3 = 5): Cure Wounds, Guiding Bolt, Inflict Wounds, Hold Person, ______________ .',
    pet='',
    items='Breastplate, shield, battleaxe, light crossbow and bolts.\nStarsilver (a piece of the Star).\n'
          'Pearl of Power (check: swapped with Levi?).\nSmith\'s tools (check).',
    gold='150 (check)', notes='Langs: Common, Dwarvish. She/her (check with Gabrielle).')
C['Chibi'] = dict(
    name='Chibi Shimmersons', player='Levi', cls='Rogue 3 (Thief)', race='Halfling', bg='Sole survivor of a college',
    ab=dict(STR=9, DEX=16, CON=15, INT=13, WIS=11, CHA=14), saves=['DEX', 'INT'],
    skills={'Acrobatics': 1, 'Investigation': 1, 'Perception': 1, 'Stealth': 2},
    ac='14', hp='24', speed='25 ft', hd='3d8',
    attacks='Rapier: +5 to hit, 1d8+3 piercing.\nShortbow: +5 to hit, 1d6+3 piercing, 80/320 ft.\nDagger: +5 to hit, 1d4+3, throw 20/60 ft.\n'
            'Sneak Attack: +2d6 once a turn, if you have advantage or a friend is next to the target.',
    features='Cunning Action: bonus action to Dash, Disengage or Hide.\nFast Hands: bonus action to use an object or pick a lock.\n'
             'Second-Story Work: climb at full speed.\nExpertise: Stealth and thieves\' tools (+7).\n'
             'Halfling: Lucky (reroll a natural 1), Brave, move through bigger creatures\' spaces.',
    spells='',
    pet='SMOG, baby lightning dragon. Acts on your turn.\nBreath: one target makes a Dex save (DC ___ ) or takes 2d6 lightning, half on a pass.\n'
        'After a breath, roll a d6 at the start of your turn. 5 or 6: ready again.',
    items='Leather armor, rapier, shortbow and arrows, 2 daggers, thieves\' tools.\nMap of Faerun.\nSlippers of Spider Climbing: walk on walls and ceilings.\n'
          'Potion of Healing (2d4+2).\nEyes of Charming (check: 3 charges, Charm Person DC 13).',
    gold='150 (check)', notes='Numbers came from a pre-built Human sheet. As a halfling: Dex +2 and Cha +1 instead (check with Joel).')
C['Sylvana'] = dict(
    name='Sylvana Oakenson', player='Paris', cls='Artificer 3 (Armorer)', race='Forest elf', bg='',
    ab=dict(STR=9, DEX=14, CON=15, INT=16, WIS=13, CHA=11), saves=['CON', 'INT'],
    skills={'Arcana': 1, 'Investigation': 1, 'Perception': 1},
    ac='16', hp='24', speed='35 ft', hd='3d8',
    attacks='Thunder Gauntlets: +5 to hit, 1d8+3 thunder. A target you hit has disadvantage to hit anyone but you.\n'
            'Fire Bolt (cantrip): spell attack +5, 1d10 fire, 120 ft.',
    features='Arcane Armor: your armor is magic and cannot be taken off you.\nDefensive Field: bonus action, gain 3 temp HP. 2 uses per long rest.\n'
             'Magical Tinkering: make a tiny object glow, chime or play a message.\nInfusions: Enhanced Defense, Enhanced Weapon, ______ , ______ .\n'
             'Forest elf: Darkvision, Mask of the Wild (hide in light cover), advantage vs charm.',
    spells='Spell save DC 13, spell attack +5 (Intelligence). 1st-level slots: 3.\nCantrips: Fire Bolt, Mending.\n'
           'Always ready: Magic Missile (3 darts, 1d4+1 each, never miss), Thunderwave (15-ft cube, Con save, 2d8, pushed 10 ft).\n'
           'Prepared: Cure Wounds, Faerie Fire, Detect Magic, Longstrider (check which).',
    pet='ALFRED, awakened guinea pig. Talks. Acts on your turn.\nTricks (Tiny Toot and friends): d20 + 5 against a number Joel sets.',
    items='Scale mail (Arcane Armor). Smith\'s, tinker\'s and thieves\' tools.\nMap of the Feywild gates.\nBroom of Flying (command word: "Alfred"? check).\n'
          'Spell Scroll of Sanctuary.\nPotion of Healing (2d4+2).',
    gold='150 (check)', notes='Numbers came from a pre-built sheet. As a forest elf: Dex +2, Wis +1 (check with Joel).')


class Sheet:
    def __init__(self, path):
        self.c = canvas.Canvas(path, pagesize=letter)
        self.f = self.c.acroForm
        self.n = 0

    def lab(self, x, y, t, s=6.5):
        self.c.setFont('Helvetica-Bold', s)
        self.c.setFillColor(black)
        self.c.drawString(x, y, t.upper())

    def fld(self, name, x, y, w, h, val='', size=9, multi=False, label=None, align=0):
        self.n += 1
        if label:
            self.lab(x, y + h + 2, label)
        self.f.textfield(name=name, value=val, x=x, y=y, width=w, height=h, fontName='Helvetica', fontSize=size,
                         borderWidth=0.8, borderColor=black, fillColor=GREY, textColor=black,
                         fieldFlags='multiline' if multi else '', forceBorder=True)

    def save(self):
        self.c.save()


def build(path, d):
    s = Sheet(path)
    c = s.c
    blank = not d
    d = d or dict(ab={}, saves=[], skills={})
    g = lambda k: '' if blank else d.get(k, '')
    c.setFont('Helvetica-Bold', 16)
    c.drawString(36, H - 44, 'CHARACTER SHEET')
    c.setFont('Helvetica', 8)
    c.drawRightString(W - 36, H - 44, 'Type in any box. Save the file to keep changes.')
    y = H - 82
    s.fld('Name', 36, y, 200, 18, g('name'), 11, label='Name')
    s.fld('Class', 244, y, 150, 18, g('cls'), 9, label='Class and level')
    s.fld('Race', 402, y, 100, 18, g('race'), 9, label='Race')
    s.fld('Player', 510, y, 66, 18, g('player'), 9, label='Player')
    # abilities
    y = H - 140
    for i, a in enumerate(AB):
        x = 36 + i * 91
        sc = d['ab'].get(a)
        s.fld(a, x, y, 40, 26, str(sc) if sc else '', 14, label=a)
        s.fld(a + 'mod', x + 44, y, 40, 26, sg(mod(sc)) if sc else '', 14, label='mod')
    # combat row
    y = H - 190
    row = [('AC', g('ac'), 'Armor class'), ('HPmax', g('hp'), 'Most HP'), ('HPnow', '', 'HP now'), ('HPtemp', '', 'Temp HP'),
           ('Speed', g('speed'), 'Speed'), ('Init', '' if blank else sg(mod(d['ab']['DEX'])), 'Initiative'),
           ('Prof', '' if blank else '+2', 'Prof. bonus'), ('HD', g('hd'), 'Hit dice')]
    for i, (k, v, lb) in enumerate(row):
        s.fld(k, 36 + i * 68.5, y, 62, 22, v, 10, label=lb)
    # saves and skills, left column
    y0 = H - 222
    s.lab(36, y0, 'Saving throws', 7.5)
    for i, a in enumerate(AB):
        yy = y0 - 16 - i * 15
        v = '' if blank else sg(mod(d['ab'][a]) + (PB if a in d['saves'] else 0))
        s.fld('Save' + a, 36, yy, 30, 12, v, 8)
        c.setFont('Helvetica', 8)
        c.drawString(70, yy + 3, a + (' *' if a in d['saves'] else ''))
    y1 = y0 - 16 - 6 * 15 - 8
    s.lab(36, y1, 'Skills (* = trained)', 7.5)
    for i, (sk, a) in enumerate(SK):
        yy = y1 - 16 - i * 14.2
        p = d['skills'].get(sk, 0)
        v = '' if blank else sg(mod(d['ab'][a]) + PB * p)
        s.fld('Skill' + sk.replace(' ', ''), 36, yy, 30, 11.5, v, 8)
        c.setFont('Helvetica', 7.5)
        c.drawString(70, yy + 3, '%s (%s)%s' % (sk, a[:3].title(), ' *' * p))
    yy = y1 - 16 - 18 * 14.2 - 18
    pp = '' if blank else str(10 + mod(d['ab']['WIS']) + PB * d['skills'].get('Perception', 0))
    s.fld('PassivePerception', 36, yy, 30, 13, pp, 9)
    c.setFont('Helvetica', 7.5)
    c.drawString(70, yy + 3, 'Passive Perception')
    # right column
    x, w = 186, W - 36 - 186
    top = H - 232
    blocks = [('Attacks', g('attacks'), 88), ('Features', g('features'), 130), ('Spells', g('spells'), 112), ('Pet', g('pet'), 58)]
    labels = {'Attacks': 'Attacks', 'Features': 'Features and abilities', 'Spells': 'Spells', 'Pet': 'Pet / companion'}
    for k, v, h in blocks:
        top -= h
        s.fld(k, x, top, w, h, v, 8, multi=True, label=labels[k])
        top -= 14
    c.showPage()
    c.setFont('Helvetica-Bold', 14)
    c.drawString(36, H - 44, (g('name') or 'Character') + ': gear and story')
    s.fld('Items', 36, H - 330, W - 72, 260, g('items'), 9, multi=True, label='Items and magic items')
    s.fld('Gold', 36, H - 370, 120, 18, g('gold'), 10, label='Gold')
    s.fld('Silver', 166, H - 370, 90, 18, '', 10, label='Silver')
    s.fld('Copper', 266, H - 370, 90, 18, '', 10, label='Copper')
    s.fld('Background', 366, H - 370, W - 36 - 366, 18, g('bg'), 9, label='Background')
    s.fld('Notes', 36, H - 560, W - 72, 170, g('notes'), 9, multi=True, label='Notes (languages, friends, clues, things to remember)')
    s.fld('Story', 36, H - 740, W - 72, 160, '', 9, multi=True, label='Story and personality')
    s.save()


if __name__ == '__main__':
    for k, d in C.items():
        build('props/standing/Sheet-%s.pdf' % k, d)
    build('props/standing/Sheet-Blank.pdf', None)
    print('ok')
