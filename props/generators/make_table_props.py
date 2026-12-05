"""Session 3 print kit: blank character sheet for Katara, DM card, shared table props, listing kits.
Run from the repo root: python3 -I props/generators/make_table_props.py
Imports the shared CSS and helpers from make_starter_sheets.py."""
import sys, html
sys.path.insert(0, 'props/generators')
import make_starter_sheets as S
E = html.escape
OUT = 'props/session-3/'

EXTRA = '''
.blk{display:inline-block;min-width:28px;border-bottom:1.3px solid #000;height:14px;vertical-align:-2px}
.cardp{border:2.5px solid #000;border-radius:10px;padding:10px 14px;break-inside:avoid}
.cut{border:1.6px dashed #000;border-radius:10px;padding:8px 12px;break-inside:avoid}
.pp{width:7.9in;height:10.4in;page-break-after:always;break-after:page;display:flex;flex-direction:column;gap:8px;font-size:10pt}
.pp:last-child{page-break-after:auto;break-after:auto}
.pp h1{font:800 22pt Georgia,serif;border-bottom:4px solid #000;margin:0}
.note{font:italic 8.5pt system-ui;color:#333}
.paper{font:13pt/1.5 Georgia,serif}
.hand{font:italic 14pt/1.55 Georgia,serif}
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}
.grid4{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}
.tok{border:2px dashed #000;border-radius:50%;width:1.55in;height:1.55in;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;font:800 11pt system-ui;line-height:1.15;margin:auto}
.tok small{font:500 7.6pt system-ui;display:block}
.tok .big{font:800 26pt Georgia,serif}
table.dm{width:100%;border-collapse:collapse;font-size:8.4pt}
table.dm th{font:700 7.4pt system-ui;letter-spacing:.06em;text-align:left;border-bottom:1.6px solid #000;padding:2px 3px;background:#eee}
table.dm td{border-bottom:1px solid #999;padding:2px 3px;vertical-align:top}
table.trk{width:100%;border-collapse:collapse;font-size:10pt}
table.trk th{font:700 8pt system-ui;text-align:left;border-bottom:2px solid #000;padding:2px 4px}
table.trk td{border-bottom:1px solid #000;height:25px;padding:0 4px}
.dm h2{font:800 10pt system-ui;letter-spacing:.08em;text-transform:uppercase;border-bottom:2px solid #000;margin:6px 0 2px}
ul.t{margin:2px 0 2px 16px;padding:0}
ul.t li{margin:1px 0}
.lbl{font:700 7.5pt system-ui;letter-spacing:.1em;text-transform:uppercase;color:#333}
.hp{display:inline-block;width:11px;height:11px;border:1.5px solid #000;margin:1px}
'''
HEAD = ('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{t}</title><style>'
        + S.CSS + EXTRA + '</style></head><body>{b}</body></html>')
def write(name, title, body):
    open(OUT + name, 'w').write(HEAD.replace('{t}', title).replace('{b}', body))

def blank(n=3, w=''):
    return '<div class="blk" style="%s"></div>' % w
def lines(n, h=19):
    return '<div class="lines">' + ''.join('<div style="height:%dpx"></div>' % h for _ in range(n)) + '</div>'

# ----------------------------------------------------------------- blank sheet
def ab_blank(k):
    rows = '<div class="row sv"><span class="dot"></span> Saving throw <span class="b"><span class="blk" style="min-width:24px"></span></span></div>'
    for n, a in S.SKILLS:
        if a != k: continue
        rows += '<div class="row"><span class="dot"></span> %s <span class="b"><span class="blk" style="min-width:24px"></span></span></div>' % n
    return ('<div class="ab"><div class="h"><div class="sc"></div><div class="nm">%s</div>'
            '<div class="md"><span class="blk" style="min-width:30px;height:20px"></span><i>BONUS</i></div></div>%s</div>' % (S.NAMES[k], rows))

def grp_blank(cls, title, n):
    return ('<div class="grp %s" style="flex:%d"><div class="gh"><b>%s</b></div><div class="bd"><div class="fill" style="min-height:%dpx"></div></div></div>'
            % (cls, n, title, n * 12))

def blank_p1():
    top = ('<div class="band"><div class="portrait"></div><div class="t"><h1>MY HERO</h1></div>'
           '<div class="f"><div>Hero name <span></span></div><div>Player <span></span></div>'
           '<div>Race <span></span></div><div>Class and subclass <span></span></div>'
           '<div>Level <span></span></div><div>Background <span></span></div></div></div>')
    big = lambda label, extra='': ('<div class="num" style="min-height:62px"><b>&nbsp;</b><small>%s</small>%s</div>' % (label, extra))
    nums = ('<div class="nums">'
            '<div class="num" style="min-height:62px"><span class="sv">%s</span><small>ARMOR CLASS</small></div>' % S.SHIELD
            + big('INITIATIVE') + big('SPEED') + big('PROFICIENCY') + big('PASSIVE PERCEPTION') + big('HIT DICE')
            + '</div>'
            '<div class="nums" style="grid-template-columns:2fr 1fr 1fr">'
            '<div class="num hpbox" style="grid-column:auto"><span class="sv">%s</span><div><small>HIT POINTS</small><br>Max <span class="blk" style="width:48px"></span> Now <span class="blk" style="width:48px"></span> Temp <span class="blk" style="width:36px"></span></div></div>'
            '<div class="num" style="align-items:flex-start;padding:4px 8px"><small>ASLEEP SAVES</small><div>Wake <span class="ck"></span><span class="ck"></span><span class="ck"></span></div><div>Fail <span class="ck"></span><span class="ck"></span><span class="ck"></span></div></div>'
            '<div class="num" style="align-items:flex-start;padding:4px 8px"><small>INSPIRATION</small><div style="margin-top:2px"><span class="ck" style="width:20px;height:20px"></span></div></div>'
            '</div>' % S.HEART)
    colA = ab_blank('STR') + ab_blank('DEX') + ab_blank('INT')
    colB = ab_blank('CON') + ab_blank('WIS') + ab_blank('CHA')
    prof = ('<div class="box" style="flex:1;display:flex;flex-direction:column"><h2>Proficiencies and languages</h2>'
            '<div class="tiny">Armor, weapons, tools, languages</div><div class="fill"></div></div>')
    left = '<div class="abwrap" style="min-height:0"><div class="ab2"><div class="col">%s</div><div class="col">%s</div></div>%s</div>' % (colA, colB, '@@ATK@@')
    atk = ('<div class="box"><h2>Attacks</h2><table class="at"><tr><th style="width:36%">NAME</th><th style="width:14%">HIT</th><th style="width:22%">DAMAGE</th><th>NOTES</th></tr>'
           + ''.join('<tr><td style="height:23px"></td><td></td><td></td><td></td></tr>' for _ in range(7)) + '</table></div>')
    atk = atk.replace('<div class="box">','<div class="box" style="flex:1">',1)
    left = left.replace('@@ATK@@', atk)
    right = (grp_blank('action', 'ACTION', 6) + grp_blank('bonus', 'BONUS ACTION', 3)
             + grp_blank('react', 'REACTION', 3) + grp_blank('free', 'FREE', 2) + grp_blank('always', 'ALWAYS ON', 4) + prof)
    return '<div class="page">%s%s<div class="cols">%s<div class="col" style="gap:4px">%s</div></div></div>' % (top, nums, left, right)

def blank_p2():
    gear = ''.join('<div class="feat" style="margin:5px 0"><span class="ck"></span><span style="display:inline-block;width:86%;border-bottom:1px solid #000">&nbsp;</span></div>' for _ in range(11))
    coins = ('<div class="feat" style="margin-top:6px">' + ' &nbsp; '.join('%s <span class="blk" style="width:34px"></span>' % c for c in ('CP', 'SP', 'EP', 'GP', 'PP')) + '</div>')
    log = ('<div class="box"><h2>Level-up log</h2><table class="at"><tr><th style="width:12%">LEVEL</th><th style="width:16%">HP</th><th>NEW THINGS</th></tr>'
           + ''.join('<tr><td style="height:22px"><b>%d</b></td><td></td><td></td></tr>' % l for l in range(2, 13)) + '</table></div>')
    left = '<div class="box"><h2>Gear</h2>%s%s</div>%s' % (gear, coins, log)
    slots = ''.join('<div class="feat" style="margin:3px 0"><b>Level&nbsp;%d</b> &nbsp; Slots <span class="blk" style="width:28px"></span> &nbsp; Used %s</div>' % (l, ''.join('<span class="ck"></span>' for _ in range(4))) for l in range(1, 6))
    spells = ('<div class="box"><h2>Spells</h2><div class="feat">Spell save DC <span class="blk" style="width:34px"></span> &nbsp; Spell attack <span class="blk" style="width:34px"></span> &nbsp; Casting ability <span class="blk" style="width:34px"></span></div>'
              + slots + '<div class="tiny" style="margin-top:4px">Cantrips and spells</div>'
              '<table class="at"><tr><th style="width:12%">LEVEL</th><th style="width:12%">READY</th><th>NAME AND NOTES</th></tr>'
              + ''.join('<tr><td style="height:22px"></td><td><span class="ck"></span></td><td></td></tr>' for _ in range(11)) + '</table></div>')
    feats = '<div class="box" style="flex:1;display:flex;flex-direction:column;min-height:60px"><h2>Features and traits</h2><div class="fill"></div></div>'
    right = spells + feats
    def pb(t, n=3): return '<div class="box pbox"><h2>%s</h2>%s</div>' % (t, S.blanklines(n))
    pers = ('<div class="grid2" style="grid-column:1/3">%s%s%s%s</div>' % (pb('Personality traits'), pb('Ideals'), pb('Bonds'), pb('Flaws')))
    story = ('<div class="grid2" style="grid-column:1/3"><div class="box pbox"><h2>My hero\'s story</h2>%s</div>'
             '<div class="box pbox"><h2>Notes</h2>%s</div></div>' % (S.blanklines(5), S.blanklines(5)))
    return ('<div class="page"><div class="band" style="padding:3px 9px"><div class="t"><h1 style="font-size:16pt">MY HERO, PAGE 2</h1></div>'
            '<div class="f" style="grid-template-columns:1fr"><div>Hero name <span></span></div></div></div>'
            '<div class="pg2"><div class="col">%s</div><div class="col">%s</div>%s%s</div></div>' % (left, right, pers, story))

def blank_p3():
    cols = ('<div class="box pbox"><h2>More gear and treasure</h2>%s</div><div class="box pbox"><h2>People, places and notes</h2>%s</div>'
            % (S.blanklines(26), S.blanklines(26)))
    return ('<div class="page"><div class="band" style="padding:3px 9px"><div class="t"><h1 style="font-size:16pt">MY HERO, EXTRA PAGE</h1></div>'
            '<div class="f" style="grid-template-columns:1fr"><div>Hero name <span></span></div></div></div>'
            '<div class="grid2" style="flex:1">%s</div></div>' % cols)

# ----------------------------------------------------------------- icons for props
def svg(w, h, inner, vb=None):
    return '<svg viewBox="%s" width="%s" height="%s" fill="none" stroke="#000" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">%s</svg>' % (vb or '0 0 100 100', w, h, inner)
ANIMALS = {
 'Fox': '<path d="M20 14 L38 36 L62 36 L80 14 L84 52 C84 70 66 86 50 90 C34 86 16 70 16 52 Z"/><circle cx="38" cy="54" r="3"/><circle cx="62" cy="54" r="3"/><path d="M44 74 L50 80 L56 74"/>',
 'Owl': '<path d="M22 20 L36 30 H64 L78 20 V54 C78 76 66 90 50 90 C34 90 22 76 22 54 Z"/><circle cx="38" cy="50" r="10"/><circle cx="62" cy="50" r="10"/><circle cx="38" cy="50" r="3"/><circle cx="62" cy="50" r="3"/><path d="M45 62 L50 70 L55 62 Z"/>',
 'Hare': '<path d="M36 50 C26 30 28 8 38 8 C48 8 46 30 46 44"/><path d="M64 50 C74 30 72 8 62 8 C52 8 54 30 54 44"/><ellipse cx="50" cy="66" rx="24" ry="22"/><circle cx="41" cy="62" r="3"/><circle cx="59" cy="62" r="3"/><path d="M46 74 L50 78 L54 74"/>',
 'Heron': '<path d="M62 12 L82 18 L64 22"/><path d="M62 12 C50 12 50 28 58 36 C66 46 50 52 46 60 C40 70 44 80 44 92"/><circle cx="60" cy="17" r="2"/><path d="M34 62 C40 54 56 54 62 62 C56 70 40 70 34 62 Z"/><path d="M44 92 L36 98 M44 92 L52 98"/>',
}
def animal(n, s=90): return svg(s, s, ANIMALS[n])
def foot(rot):
    return svg(70, 70, '<g transform="rotate(%d 50 50)"><ellipse cx="50" cy="62" rx="14" ry="22"/><circle cx="36" cy="30" r="4.5"/><circle cx="45" cy="24" r="4.5"/><circle cx="55" cy="24" r="4.5"/><circle cx="64" cy="30" r="4.5"/></g>' % rot)

# ----------------------------------------------------------------- DM card
def dm_pages():
    p1 = '''<div class="pp dm"><h1>Session 3 DM Card: Gawkers and Gables</h1>
<div class="note">DM only. 3 hours, 15-minute break, level 3, 2014 rules. Judy (Katara), Dormir (Gabrielle), Levi (first time).</div>
<h2>Run order</h2>
<table class="dm"><tr><th style="width:15%">Time</th><th>Beat and cues</th></tr>
<tr><td>0:00 to 0:15</td><td><b>Setup and shop.</b> Levi picks a sheet and answers three questions (name, look, what he wants). Katara and Gabrielle chose their level 3 options before the session. Read "Previously" and the monologue. Katara describes the shop in a sentence.</td></tr>
<tr><td>0:15 to 0:35</td><td><b>Levi, Squawk, Pocket.</b> Levi walks in for a book. Squawk hands over the Gate and Ledger and shouts news. Pocket steals the book. Chase with three obstacles, two successes end it. Deliver the moths and the odd houses. Then Katara reads the Sightings box.</td></tr>
<tr><td>0:35 to 0:45</td><td><b>Starsilver and crowd.</b> Gabrielle and the Starsilver. One Persuasion or Intimidation check for the crowd.</td></tr>
<tr><td>0:45 to 0:55</td><td><b>Family huddle and base.</b> Back room. Ask Katara "What does Judy call them?" Levi asks, Katara and Gabrielle brief him. Two or three knocks and faces at the window (favors, rumors): the shop cannot be a base. Parents say the party needs a base of operations and offer to research the Wonders (cousin at the Lyceum). Ask Levi "Do you want to go with them?" Each player names one thing a home needs. <b>No new clue.</b> Passive Perception 13: a pale moth on the window latch. Then a hand with five slips comes through the window.</td></tr>
<tr><td>0:55 to 1:05</td><td><b>Bryan.</b> Insight DC 10: selling hard. DC 13: hiding a small complication. Pay about 250 gp (they do not have it) or clear it and keep it free. They choose one of five.</td></tr>
<tr><td>1:05 to 1:40</td><td><b>Rooms 1 and 2.</b> A puzzle or hazard (15 to 20 min), then a short fight or social scene (about 20). Bryan waits at the foot with the wagon.</td></tr>
<tr><td>1:40 to 1:55</td><td><b>Break.</b> Then a short rest: "take an hour."</td></tr>
<tr><td>1:55 to 2:25</td><td><b>Finale.</b> Talk, trick and fight routes. Moth detail. Second map piece.</td></tr>
<tr><td>2:25 to 2:45</td><td><b>Bryan at the gate.</b> Unmask, chase or fight (hat-off ladder). Wagon search if time.</td></tr>
<tr><td>2:45 to 3:00</td><td><b>Wrap-up.</b> 2:45 Bryan and the wagon. 2:46 the owner's gift and the deed. 2:49 Welcome Home (per-PC beats as they fill it in; d4 bless). 2:53 the parents' crate and the Wonder Map reveal (two pieces fit, eight fogged). 2:58 six lead cards, the table picks Session 4. Optional moth stinger.</td></tr></table>
<div class="note">If long: cut the crowd beat first, then shorten the huddle to the offer alone, then room 2 to a skirmish, then the wrap-up to the crate and the lead pick.</div>
<h2>House rules</h2>
<ul class="t"><li><b>Free objects:</b> object interactions are free.</li>
<li><b>Healing potion:</b> bonus action, roll the dice. Whole action, take the highest possible number.</li>
<li><b>Crit:</b> every damage die counts as its highest number, then roll the dice again and add them, plus the bonus once (Sneak Attack dice too).</li>
<li><b>Asleep saves:</b> at 0 HP, nobody dies this session. A friend or a healing word wakes them.</li>
<li><b>Inspiration:</b> a clever idea earns it. It is a d20 rolled with advantage, used any time.</li>
<li><b>Base bless:</b> after a long rest at the base, each PC gets a d4 to add to one attack, check or save before the next long rest.</li>
<li><b>Creatures here:</b> nothing demonic, nothing ghostly. Animals, fey, plants, enchanted things.</li></ul>
<h2>Setting a number</h2>
<ul class="t"><li>No roll if the plan is obvious and the stakes are small. Say "yes, and." Then DC 10 easy, 13 moderate, 15 hard.</li>
<li>Good plan: advantage. Rushed: none. Bad: disadvantage. Failure costs time or is funny. It never hurts for trying.</li>
<li>Shove and Grab: replace one attack. Strength (Athletics) against Athletics or Acrobatics, at most one size larger. A tie changes nothing.</li>
<li>Ask first: "What does that look like?" Reward cleverness with inspiration.</li></ul>
<h2>Hint ladder (every puzzle)</h2>
<ul class="t"><li>1. A clue sits in the room. 2. A nudge as a question. 3. Say the answer plainly. Cleverness counts even if it is not the planned answer.</li></ul>
<h2>Do not reveal</h2><div>The Breaking, Linden Lunaris, Elowen, or what the Vial means. Do not say who The Hawk was.</div></div>'''
    p2 = '''<div class="pp dm"><h1>Five listings at a glance</h1>
<table class="dm"><tr><th style="width:11%">Listing</th><th style="width:21%">Room 1</th><th style="width:17%">Room 2</th><th style="width:22%">Finale</th><th style="width:15%">Levers</th><th>Lead</th></tr>
<tr><td><b>Lantern House</b></td><td>Gate Lock: Word Lock FLAME. Hints: what a keeper tends all night, then "starts with F".</td><td>Sea cave: 5 glow-crabs, tide clock (6 boxes). Easy.</td><td>2 raven swarms and a giant eagle. Medium. Mirrors, talk or fight. Moths leave and the birds calm.</td><td>Chipped claw, shove, Light on a coin.</td><td>Six marks and the moths (Horn).</td></tr>
<tr><td><b>Thimble Cottage</b></td><td>Hall of Coats: Hidden Objects, 4 animal tiles (rug, shelf, coat pocket, umbrella stand).</td><td>Teaspoon Brigade, 3 flying spoons. Tea, then Who&#39;s Fibbing: the Teaspoon lies about the scissors. Easy.</td><td>Rust monster. Nails in the cellar (Investigation DC 10). Animal Handling DC 13 calms it. Easy.</td><td>Nail bucket, readied hatch, horseshoe.</td><td>Stopped clock (Vial).</td></tr>
<tr><td><b>Old Gnarl Treehouse</b></td><td>Trunk Door: Word Lock GLADE. Hints: a clearing in the forest, then "starts with G".</td><td>Sorrel the dryad (friend). She asks how they go up: stair, bridges, or vine lift. Goodberries.</td><td>2 giant wasps and a shrieker. Easy to Medium. Smoke, honey, or Sorrel entangles them.</td><td>Shove a wasp, blanket on the shrieker.</td><td>Seed packet and a grove map (Seed).</td></tr>
<tr><td><b>Cloud-Moored Teahouse</b></td><td>Steam Valve: Hidden Objects, 6 brass parts in the lounge. The house sinks an inch a minute (flavor only).</td><td>Gobbet in Gran&#39;s pantry: feed it, rig its snack (Sleight of Hand DC 12), or lullaby it (DC 10). Key Lime Pie turns it into the key. Forms: baby, Mamma Mia, chicken, mouse, honey bear, sneezer, bouncer.</td><td>Pseudodragon on the sugar hoard. Insight DC 10: lonely. Persuasion DC 13 with a gift. Easy.</td><td>Gift, reunion if Levi&#39;s hook is here.</td><td>Listening shell and tide chart (Song).</td></tr>
<tr><td><b>Stranded Galleon</b></td><td>Cabin Lock: Word Lock RUNES (Dormir reads dwarven script). Hints: what dwarves carve, then "starts with R".</td><td>Parrots (2 raven swarms) repeat what they hear, including Bryan. Easy.</td><td>Old Bilge, giant octopus, in the flooded hold. Easy. Fish, Speak with Animals, or shut the hatch.</td><td>Grab contest on a tentacle, hatch, fish.</td><td>Amberspire mark on the anvil (Hammer).</td></tr></table>
<h2>Creatures (2014 SRD)</h2>
<table class="dm"><tr><th>Creature</th><th>AC</th><th>HP</th><th>Attack</th><th>Notes</th></tr>
<tr><td>Giant crab (x5)</td><td>15</td><td>13</td><td>Claw +3, 1d6+1, grapple DC 11</td><td>Blindsight 30. Easy.</td></tr>
<tr><td>Swarm of ravens (x2)</td><td>12</td><td>24</td><td>Beaks +4, 2d6 (1d6 at half HP)</td><td>Resist B, P, S. Fly 50.</td></tr>
<tr><td>Giant eagle</td><td>13</td><td>26</td><td>Beak +5 1d6+3, talons +5 2d6+3</td><td>Fights only if the nest is hit.</td></tr>
<tr><td>Flying sword, spoon (x3)</td><td>17</td><td>17</td><td>+3, 1d8+1 "poking"</td><td>Immune poison, psychic.</td></tr>
<tr><td>Rust monster</td><td>14</td><td>27</td><td>Bite +3, 1d8+1</td><td>Antennae corrode; speed 40.</td></tr>
<tr><td>Giant wasp (x2)</td><td>12</td><td>13</td><td>Sting +4, 1d6+2, Con DC 11, 3d6 poison</td><td>At 0 HP: asleep, not dead.</td></tr>
<tr><td>Shrieker</td><td>5</td><td>13</td><td>None</td><td>Shrieks (calls wasps).</td></tr>
<tr><td>Dryad (friend)</td><td>11</td><td>22</td><td>Club +2</td><td>Do not fight her. Two awakened shrubs (AC 9, HP 10).</td></tr>
<tr><td>Gobbet (forms)</td><td>8 to 13</td><td>6 to 24</td><td>Honey Bear claw +5, 2d6+2</td><td>Swipes a snack each odd round. Pie = key.</td></tr>
<tr><td>Pseudodragon</td><td>13</td><td>7</td><td>Bite +4, sting +4 (Con DC 11)</td><td>Telepathy. Magic resistance.</td></tr>
<tr><td>Giant fire beetle (x4)</td><td>13</td><td>4</td><td>Bite +1, 1d6-1</td><td>Glows 10 ft.</td></tr>
<tr><td>Giant owl (x2)</td><td>12</td><td>19</td><td>Talons +3, 2d6+1</td><td>Likes dark and quiet.</td></tr></table>
<div class="note">Reward each base: about 150 gp, one item and a fully outfitted home. Bryan&#39;s wagon adds about 300 gp and a Bag of Holding.</div></div>'''
    rows = ''.join('<tr><td></td><td></td><td></td><td></td><td></td></tr>' for _ in range(12))
    p3 = ('<div class="pp"><h1>Initiative tracker</h1><table class="trk"><tr><th style="width:34%">NAME</th><th style="width:9%">INIT</th><th style="width:9%">AC</th><th style="width:16%">HP</th><th>CONDITIONS</th></tr>' + rows + '</table>'
          '<h1 style="font-size:16pt">Monster HP</h1><div class="grid3" style="gap:6px">'
          + ''.join('<div class="cardp" style="padding:4px 8px"><div class="lbl">Creature</div><div style="border-bottom:1px solid #000;height:18px"></div><div class="lbl" style="margin-top:3px">HP</div>%s</div>' % ''.join('<span class="hp"></span>' for _ in range(13)) for _ in range(9))
          + '</div></div>')
    return p1 + p2 + p3

# ----------------------------------------------------------------- shared player props
def table_props():
    p1 = '''<div class="pp"><div class="cardp" style="border-width:4px"><div style="font:800 24pt Georgia,serif;text-align:center">Listington Properties</div>
<div style="text-align:center;font:italic 12pt Georgia,serif">"Every home is a real gem."</div>
<div style="font:800 17pt Georgia,serif;text-align:center;margin:8px 0 6px;border-top:3px solid #000;border-bottom:3px solid #000;padding:3px">Welcome Home</div>
<div class="paper" style="font-size:12pt">Your home comes with everything: four bedrooms, a kitchen, a library, baths, a forge and room to grow. Pick your room and make it yours.</div>
<table class="at" style="font-size:12pt;margin-top:6px"><tr><th style="width:26%">HERO</th><th style="width:26%">MY ROOM</th><th>WHAT IS ON THE WALL</th></tr>
<tr><td>&nbsp;<br>&nbsp;</td><td></td><td></td></tr><tr><td>&nbsp;<br>&nbsp;</td><td></td><td></td></tr><tr><td>&nbsp;<br>&nbsp;</td><td></td><td></td></tr><tr><td>&nbsp;<br>&nbsp;</td><td></td><td></td></tr></table>
<div style="margin-top:8px;border-top:2px solid #000;padding-top:4px"><b>Our home is called:</b> ________________________________</div></div>
<div class="cardp"><div style="font:800 13pt system-ui;letter-spacing:.1em">HOME COMFORT</div>
<div class="paper" style="font-size:12pt">After a long rest at home, each hero gets a d4. Add 1d4 to one attack roll, ability check or saving throw before your next long rest. Once you use it, it is gone.</div></div>
<div class="note" style="margin-top:auto">DM: closing beat. Cut out the note below and place it on top of the crate. Write the parents\' names on the line once Katara has chosen them.</div><div class="cut">
<div class="hand" style="padding:6px 10px">You have been in the paper.<br>Here is what the Lyceum would say if the Lyceum could agree.<br>Eat something. Read everything. Write back.<br><br>From ______________________ and ______________________</div></div></div>'''
    tok = lambda a, b, big='': '<div class="tok"><div>%s<small>%s</small></div></div>' % (a, b)
    inspo = ''.join('<div class="tok"><div class="big">!</div>CLEVER IDEA<small>roll a d20 with advantage, any time</small></div>' for _ in range(6))
    bless = ''.join('<div class="tok"><div class="big">d4</div>HOME BLESS<small>add to one roll</small></div>' for _ in range(6))
    conds = ''.join('<div class="tok">%s<small>%s</small></div>' % (n, d) for n, d in [('PRONE', 'on the ground'), ('GRABBED', 'speed is 0'), ('GLOWING', 'attacks on you have advantage'), ('HIDDEN', 'unseen'), ('ASLEEP', 'at 0 HP'), ('HELPED', 'advantage on the next roll')])
    p2 = '<div class="pp"><h1>Tokens: cut out along the dashes</h1><div class="grid3" style="flex:1;align-content:space-between">%s%s%s</div></div>' % (inspo, bless, conds)
    return p1 + p2

# ----------------------------------------------------------------- listing kits
def kit_header(title, sub):
    return '<h1>%s</h1><div class="note">%s Print only if this listing is chosen. Cut along the dashes.</div>' % (title, sub)

def six_marks():
    import math
    glyphs = ['<circle r="6"/><circle r="1.5"/>', '<path d="M-7 6 L0 -7 L7 6 Z"/>', '<path d="M0 0 C4 0 4 -5 0 -5 C-7 -5 -7 6 2 6 C10 6 10 -8 -2 -9"/>',
              '<path d="M-8 0 C-5 -6 -3 -6 0 0 C3 6 5 6 8 0"/>', '<path d="M0 -8 V8 M-8 0 H8"/>', '<path d="M0 -8 L7 0 L0 8 L-7 0 Z"/>']
    g = ''
    for i, gl in enumerate(glyphs):
        a = math.radians(-90 + i * 60)
        g += '<g transform="translate(%.1f %.1f) scale(1.6)">%s</g>' % (100 + 62 * math.cos(a), 100 + 62 * math.sin(a), gl)
    return svg(220, 220, '<circle cx="100" cy="100" r="86" stroke-dasharray="2 6" stroke-width="2"/>' + g, '0 0 200 200')

def clock(h, m, s=160):
    import math
    ha = math.radians(h % 12 * 30 + m * 0.5 - 90); ma = math.radians(m * 6 - 90)
    ticks = ''.join('<path d="M%.1f %.1f L%.1f %.1f"/>' % (50 + 42 * math.cos(math.radians(i * 30)), 50 + 42 * math.sin(math.radians(i * 30)), 50 + 47 * math.cos(math.radians(i * 30)), 50 + 47 * math.sin(math.radians(i * 30))) for i in range(12))
    return svg(s, s, '<circle cx="50" cy="50" r="48" stroke-width="2.5"/>%s<path d="M50 50 L%.1f %.1f" stroke-width="3.5"/><path d="M50 50 L%.1f %.1f" stroke-width="2.5"/><circle cx="50" cy="50" r="2.5"/>' % (ticks, 50 + 24 * math.cos(ha), 50 + 24 * math.sin(ha), 50 + 38 * math.cos(ma), 50 + 38 * math.sin(ma)))

def kits():
    out = ''
    # --- Lantern House
    out += '<div class="pp">' + kit_header('The Lantern House', 'Lighthouse kit.') + '''
<div class="cut" style="text-align:center;padding:16px"><div class="lbl">Hangs from one hinge at the gate</div><div style="font:800 24pt Georgia,serif;margin:6px 0">KEEPER WANTED</div><div style="font:800 16pt Georgia,serif">DO NOT APPLY BEFORE BREAKFAST</div></div>
<div class="cut"><div class="lbl">The keeper's log. Pages torn out.</div><div class="hand" style="font-size:12.5pt;line-height:1.6">
<b>Marpenoth 1.</b> Lamp trimmed. Wind from the north. Roses on the stair again, and it is nearly winter.<br>
<b>Marpenoth 2.</b> Moths at the glass at dusk. Counted forty before supper, in rows. Neat as a parade.<br>
<b>Marpenoth 3.</b> Moths again. I have drawn what is chalked on the floor, in case I am the only one who sees it. (A small ring of six marks is drawn in the margin.)<br>
<div style="height:10px;border-top:2px dashed #000;margin:6px 0"></div><i>(torn)</i><br>
<b>Marpenoth 9.</b> They came back.</div></div>
<div class="cut" style="text-align:center"><div class="lbl">Drawn in the dust beneath the lens</div>''' + six_marks() + '</div></div>'
    # --- Thimble Cottage
    tiles = ''.join('<div class="cut" style="text-align:center;padding:10px">%s<div style="font:800 12pt Georgia,serif">%s</div></div>' % (animal(a, 100), a.upper()) for a in ANIMALS)
    door = ''.join('<div style="text-align:center;border:3px solid #000;border-radius:8px;padding:6px">%s<div style="border:2px solid #000;border-radius:4px;height:24px;margin-top:4px"></div></div>' % animal(a, 70) for a in ('Fox', 'Owl', 'Hare', 'Heron'))
    out += '<div class="pp">' + kit_header('Thimble Cottage', 'Cottage kit. Hide the four tiles around the room.') + '''
<div class="cardp"><div class="lbl">The inner door. Four carved animals, each over an empty brass slot.</div><div class="grid4" style="margin-top:6px">''' + door + '''</div></div>
<div class="lbl">Four brass tiles. Cut them out and hide them (rug, shelf, coat pocket, umbrella stand).</div><div class="grid4">''' + tiles + '''</div>
<div class="grid2"><div class="cut" style="text-align:center"><div class="lbl">Mantel clock</div>''' + clock(4, 47) + '''<div class="note">Stopped.</div></div><div class="cut" style="text-align:center"><div class="lbl">Attic clock</div>''' + clock(4, 47) + '''<div class="note">Also stopped. Same minute.</div></div></div></div>'''
    # --- Skyglass Tower
    out += '<div class="pp">' + kit_header('The Skyglass Tower', 'Tower kit. The Sun Lock uses a real flashlight and a small mirror on the table.') + '''
<div class="cardp"><div class="lbl">The Sun Lock hall, from above</div>''' + svg('100%', 240, '''<rect x="6" y="6" width="288" height="188" rx="10" stroke-width="2"/>
<circle cx="40" cy="30" r="14"/><path d="M40 8 V0 M62 30 H72 M18 30 H8 M56 14 L62 8 M24 14 L18 8" stroke-width="2"/><text x="60" y="50" font-size="11" font-family="Georgia" stroke="none" fill="#000">the beam</text>
<rect x="90" y="110" width="40" height="8" transform="rotate(-30 110 114)"/><text x="82" y="140" font-size="10" font-family="Georgia" stroke="none" fill="#000">pane 1</text>
<rect x="170" y="60" width="40" height="8" transform="rotate(30 190 64)"/><text x="165" y="90" font-size="10" font-family="Georgia" stroke="none" fill="#000">pane 2</text>
<rect x="210" y="130" width="40" height="8" transform="rotate(-70 230 134)"/><text x="190" y="160" font-size="10" font-family="Georgia" stroke="none" fill="#000">pane 3</text>
<path d="M258 168 C250 160 250 148 258 142 C266 148 266 160 258 168 Z" stroke-width="2.5"/><circle cx="258" cy="155" r="3"/><text x="150" y="186" font-size="10" font-family="Georgia" stroke="none" fill="#000">rose lock (in shadow)</text>''', '0 0 300 200') + '''<div class="note">Each pane has a crank. The beam bends the same way every time a pane catches it.</div></div>
<div class="grid2"><div class="cut" style="text-align:center"><div class="lbl">Seed packet, front</div><div style="font:800 20pt Georgia,serif;margin:6px 0">GROVE SEED</div><div class="paper" style="font-size:11pt">Plant at dusk.<br>Stand back.<br><i>Do not count on tomorrow's view.</i></div></div>
<div class="cut"><div class="lbl">Seed packet, back: a hand-drawn map</div>''' + svg('100%', 200, '''<path d="M20 160 C60 120 70 150 110 110 C150 70 170 100 230 50" stroke-dasharray="6 6" stroke-width="2.5"/>
<g stroke-width="2.5"><circle cx="40" cy="70" r="12"/><circle cx="66" cy="54" r="12"/><circle cx="92" cy="76" r="12"/><circle cx="60" cy="90" r="12"/><circle cx="248" cy="40" r="12"/><circle cx="270" cy="66" r="12"/><circle cx="244" cy="76" r="12"/></g>
<path d="M120 100 L136 116 M136 100 L120 116" stroke-width="4"/><text x="84" y="150" font-size="11" font-family="Georgia" stroke="none" fill="#000">the grove grows back</text><text x="214" y="24" font-size="11" font-family="Georgia" stroke="none" fill="#000">the lane</text>''', '0 0 300 190') + '</div></div></div>'
    # --- Teahouse
    toks = ''.join('<div class="cut" style="text-align:center;padding:8px"><div class="big" style="font:800 30pt Georgia,serif">%d</div><div class="note">crate</div></div>' % n for n in (1, 1, 2, 2, 3, 3))
    out += '<div class="pp">' + kit_header('The Cloud-Moored Teahouse', 'Teahouse kit.') + '''
<div class="cardp"><div class="lbl">The balance beam</div>''' + svg('100%', 210, '''<path d="M150 180 V80 M110 180 H190" stroke-width="4"/><path d="M30 70 L270 70" stroke-width="5"/>
<path d="M50 70 L36 118 H64 Z M250 70 L236 118 H264 Z" stroke-width="2.5"/><rect x="26" y="118" width="48" height="12" rx="3"/><rect x="226" y="118" width="48" height="12" rx="3"/>
<rect x="232" y="94" width="36" height="24" rx="4" stroke-width="2.5"/><text x="250" y="112" text-anchor="middle" font-size="18" font-weight="700" font-family="Georgia" stroke="none" fill="#000">6</text>
<text x="50" y="150" text-anchor="middle" font-size="11" font-family="Georgia" stroke="none" fill="#000">your crates here</text><text x="250" y="150" text-anchor="middle" font-size="11" font-family="Georgia" stroke="none" fill="#000">brass weight</text>
<path d="M150 76 L150 56 M144 62 L150 54 L156 62" stroke-width="2.5"/>''', '0 0 300 190') + '''<div class="note">The pointer is level when both sides weigh the same.</div></div>
<div class="lbl">Six crates. Cut out the tokens.</div><div class="grid3">''' + toks + '''</div>
<div class="grid2"><div class="cut"><div class="lbl">Tide chart on the wall</div>''' + svg('100%', 140, '<path d="M10 100 C40 50 70 50 100 100 C130 150 160 150 190 100 C220 50 250 50 290 100" stroke-width="3"/><path d="M10 120 H290 M10 80 H290" stroke-width="1.2" stroke-dasharray="4 5"/><text x="12" y="20" font-size="12" font-family="Georgia" stroke="none" fill="#000">High and low, as marked by the harbor</text>', '0 0 300 150') + '''</div>
<div class="cut" style="text-align:center"><div class="lbl">Spiral shell on the windowsill</div>''' + svg(130, 130, '<path d="M50 50 C50 44 58 44 58 52 C58 64 40 66 38 50 C36 30 64 24 72 46 C80 70 50 86 30 70 C8 52 22 14 52 10"/>') + '''<div class="note">Hold it to your ear.</div></div></div></div>'''
    # --- Upside-Down House
    out += '<div class="pp">' + kit_header('The Upside-Down House', 'House kit. Post the strip near the cranks.') + '''
<div class="cardp" style="text-align:center"><div class="lbl">Three brass cranks at the end of the hall</div><div class="grid3" style="margin-top:6px">''' + ''.join('<div style="border:3px solid #000;border-radius:10px;padding:14px"><div style="font:800 26pt Georgia,serif">%s</div></div>' % w for w in ('UP', 'DOWN', 'SIDE')) + '''</div></div>
<div class="cardp" style="text-align:center"><div class="lbl">On the wall, left to right</div><div style="display:flex;justify-content:space-around;margin-top:8px">''' + foot(180) + foot(270) + foot(0) + '''</div></div>
<div class="cut" style="text-align:center"><div class="lbl">Carved on the foundation stone</div><div style="transform:rotate(180deg);display:inline-block">''' + svg(160, 160, '<path d="M14 80 L38 40 L50 58 L66 24 L86 80 Z"/><path d="M50 90 L60 100 L50 110 L40 100 Z"/><path d="M10 92 H90" stroke-width="2"/>') + '''</div></div></div>'''
    return out

def main():
    write('blank-character-sheet.html', 'Blank Character Sheet', blank_p1() + blank_p2() + blank_p3())
    write('dm-table-card.html', 'DM Table Card', dm_pages())
    write('table-props.html', 'Table Props', table_props())
    write('listing-kits.html', 'Listing Kits', kits())

if __name__ == '__main__':
    main()
