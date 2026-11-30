#!/usr/bin/env python3
"""Builds props/session-3/levi-sheets.html (7 pages: how-to card + six one-page sheets).
Render with: node props/generators/render_html_pdf.js props/session-3/levi-sheets.html props/session-3/Levi-Character-Sheets.pdf
All numbers are for a level-3 Human on the 2014 rules and were checked against SRD data and the
PHB/TCE class text (see sessions/Session 3 Prep.md). Design follows research on kid-friendly sheets:
big shapes for key stats, action-first layout, plain-language skills, tick boxes, short prompts."""
import html

COMMON = ("""@page{size:Letter;margin:0.4in}
*{box-sizing:border-box}
html,body{margin:0;background:#fff;color:#000}
body{font:13pt/1.3 system-ui,Arial,sans-serif}
.page{height:10.15in;page-break-after:always;break-after:page;display:flex;flex-direction:column;gap:6px}
.page:last-child{page-break-after:auto;break-after:auto}
.head{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:4px solid #000;padding-bottom:4px}
.head h1{margin:0;font:800 30pt/1 Georgia,serif}
.head .sub{font:600 12pt system-ui}
.blank{display:flex;gap:16px;font-size:12.5pt}
.blank span{flex:1;border-bottom:1.5px solid #000;min-height:26px;padding-top:2px}
.shapes{display:flex;gap:12px;justify-content:space-between;align-items:center}
.shape{text-align:center;font:700 10.5pt system-ui;letter-spacing:.06em}
.shape b{display:flex;align-items:center;justify-content:center;font:800 27pt Georgia,serif;margin:0 auto 2px}
.hp b{width:92px;height:92px;border-radius:50%;border:6px solid #000}
.ac b{width:84px;height:100px;border:6px solid #000;border-radius:8px 8px 50% 50%}
.sp b{width:92px;height:92px;border:6px solid #000;border-radius:16px}
.nt b{width:78px;height:78px;border:6px solid #000;transform:rotate(45deg);margin-top:8px}
.nt b i{transform:rotate(-45deg);font-style:normal}
.fi b{width:90px;height:90px;border:6px solid #000;border-radius:16px 16px 46px 16px}
.abil{display:flex;gap:6px}
.abil div{flex:1;border:3px solid #000;border-radius:8px;text-align:center;padding:4px 0;font:700 10pt system-ui}
.abil div b{display:block;font:800 15pt Georgia,serif}
h2{margin:2px 0 2px;font:800 12pt system-ui;letter-spacing:.08em;text-transform:uppercase}
.acts{display:grid;grid-template-columns:1fr 1fr;gap:6px}
.act{border:3px solid #000;border-radius:8px;overflow:hidden;font-size:11.2pt;break-inside:avoid}
.act .t{padding:2px 8px;font:800 10.5pt system-ui;letter-spacing:.12em;color:#000;border-left:16px solid #222;border-bottom:2px solid #000}
.act.attack .t{border-left-color:#c0392b}
.act.special .t{border-left-color:#5b4bb0}
.act.heal .t{border-left-color:#1f8a63}
.act.spell .t{border-left-color:#c27d10}
.act .d{padding:3px 8px 4px}
.act .d b{font-size:11.8pt}
.box{display:inline-block;width:20px;height:20px;border:2.5px solid #000;margin-right:4px;vertical-align:-4px;border-radius:4px}
.skills{border:3px solid #000;border-radius:8px;padding:4px 10px;font-size:11.5pt}
.skills div{margin:1px 0}
.skills b{display:inline-block;min-width:125px}
.prompt{border:3px dashed #000;border-radius:8px;padding:5px 11px;font-size:12pt}
.prompt .line{display:inline-block;min-width:130px;border-bottom:1.5px solid #000}
.foot{margin-top:auto;font:italic 9.8pt system-ui;text-align:center;border-top:1.5px solid #000;padding-top:4px}
.how li{margin:3px 0}
.how .act{margin:4px 0}
""")

def acts(cards):
    out=''
    for kind,title,text in cards:
        label={'attack':'ATTACK','special':'SPECIAL','heal':'HEAL','spell':'SPELL'}[kind]
        out+=f'<div class="act {kind}"><div class="t">{label}</div><div class="d"><b>{html.escape(title)}</b> {text}</div></div>'
    return out

def skills(rows):
    return ''.join(f'<div><b>{html.escape(n)} {b}</b> {html.escape(d)}</div>' for n,b,d in rows)

def sheet(c):
    ab=''.join(f'<div>{k}<b>{v}</b>{m}</div>' for k,v,m in c['abil'])
    uses=''.join(f'<div class="prompt" style="padding:4px 10px;font-size:12pt">{html.escape(n)} {"".join(["<span class=box></span>"]*k)}</div>' for n,k in c.get('uses',[]))
    return f'''<div class="page">
<div class="head"><h1>{c["name"]}</h1><div class="sub">Level 3 &middot; {c["tag"]}</div></div>
<div class="blank"><span>My name:</span><span>I look like:</span></div>
<div class="shapes">
<div class="shape hp"><b>{c["hp"]}</b>HIT POINTS<br><small>now: ______</small></div>
<div class="shape ac"><b>{c["ac"]}</b>ARMOR (AC)</div>
<div class="shape sp"><b>30</b>SPEED (feet)</div>
<div class="shape nt"><b><i>{c["notice"]}</i></b><br>NOTICE</div>
<div class="shape fi"><b>{c["init"]}</b>GO FIRST</div>
</div>
<div class="abil">{ab}</div>
<h2>On my turn I do ONE of these</h2>
<div class="acts">{acts(c["acts"])}</div>
{('<div style="display:flex;gap:6px;flex-wrap:wrap">'+uses+'</div>') if uses else ''}
<h2>I'm good at (add this number to a d20)</h2>
<div class="skills">{skills(c["skills"])}</div>
<div class="prompt"><b>My character:</b> I love <span class="line"></span> &nbsp; I'm scared of <span class="line"></span> &nbsp; I want <span class="line"></span></div>
<div class="foot">Stuck? Say: "I want to try to..." and tell the DM what you imagine. Gear: {c["gear"]}</div>
</div>'''

AB_STD=[('STR',16,'+3'),('DEX',14,'+2'),('CON',15,'+2'),('INT',9,'-1'),('WIS',13,'+1'),('CHA',11,'+0')]
FIGHT_ACTS=[('attack','Longsword','+5 to hit, 1d8+3 damage (1d10+3 with two hands).'),
 ('attack','Light crossbow','+4 to hit, 1d8+2, far away (80 feet, up to 320).'),
 ('heal','Second Wind','Once per rest, as a bonus action: heal yourself 1d10+3.'),
 ('special','Action Surge','Once per rest: do one extra action this turn.')]
FIGHT_SK=[('Athletics','+5','I climb, jump, push and lift.'),('Perception','+3','I notice sounds, smells and small details.')]
CLASSES=[
 dict(name='BARBARIAN',tag='Totem Warrior, Eagle spirit',hp=32,ac=14,notice=13,init='+2',abil=AB_STD,
  acts=[('attack','Greataxe','+5 to hit, 1d12+3 damage.'),
   ('attack','Throw a handaxe','+5 to hit, 1d6+3, 20 feet close or 60 feet far.'),
   ('special','RAGE','(3 times a day, bonus action) Take half damage from weapons and add +2 to your damage. <b>Eagle spirit:</b> while raging, Dash as a bonus action, and enemies have disadvantage on swings at you when you run away.'),
   ('special','Reckless Attack','Attack with advantage (roll two d20s, take the higher). Enemies get advantage on you until your next turn.')],
  uses=[('Rage',3)],skills=FIGHT_SK+[('Danger Sense','','I get advantage on Dexterity saves against things I can see.')],gear='greataxe, 2 handaxes, explorer\'s pack.'),
 dict(name='FIGHTER',tag='Champion',hp=28,ac=19,notice=13,init='+2',abil=AB_STD,
  acts=FIGHT_ACTS+[('special','Improved Critical','Your attacks are critical hits on a natural 19 or 20. Roll the damage dice twice.')],
  uses=[('Second Wind',1),('Action Surge',1)],skills=FIGHT_SK,gear='chain mail, shield, longsword, crossbow, 20 bolts. Style: Defense (+1 armor).'),
 dict(name='FIGHTER',tag='Battle Master',hp=28,ac=19,notice=13,init='+2',abil=AB_STD,
  acts=FIGHT_ACTS+[('special','Maneuvers','You have <b>4 special d8 dice</b> (refill on a rest). Spend one on a hit. <b>Trip Attack:</b> add it to damage; a target that fails a Strength save (DC 13) falls down. <b>Precision Attack:</b> add it to an attack roll. <b>Riposte:</b> when an enemy misses you, hit back and add it to damage.')],
  uses=[('Second Wind',1),('Action Surge',1),('Special dice',4)],skills=FIGHT_SK,gear='chain mail, shield, longsword, crossbow, 20 bolts. Style: Defense (+1 armor). Smith\'s tools.'),
 dict(name='ROGUE',tag='Thief',hp=24,ac=14,notice=12,init='+3',abil=[('STR',9,'-1'),('DEX',16,'+3'),('CON',15,'+2'),('INT',13,'+1'),('WIS',11,'+0'),('CHA',14,'+2')],
  acts=[('attack','Rapier','+5 to hit, 1d8+3 damage.'),
   ('attack','Shortbow','+5 to hit, 1d6+3, far away (80 feet, up to 320).'),
   ('attack','Throw a dagger','+5 to hit, 1d4+3, 20 feet close or 60 feet far.'),
   ('special','SNEAK ATTACK','Once per turn, add <b>2d6</b> damage if you have advantage, or a friend is next to your target.'),
   ('special','Cunning Action','(bonus action) Dash, walk away safely (Disengage), or Hide.'),
   ('special','Thief tricks','Use an object or pick a lock as a bonus action. Climb as fast as you walk.')],
  skills=[('Stealth','+7','I sneak and hide.'),('Acrobatics','+5','I flip, balance and dodge.'),('Investigation','+3','I find clues and work out how things fit.'),('Perception','+2','I notice small details.'),("Thieves' tools",'+7','I pick locks and disarm traps.')],gear="leather armor, rapier, shortbow, 20 arrows, 2 daggers, thieves' tools."),
 dict(name='RANGER',tag='Beast Master, bird companion',hp=28,ac=15,notice=14,init='+3',abil=[('STR',13,'+1'),('DEX',16,'+3'),('CON',14,'+2'),('INT',9,'-1'),('WIS',15,'+2'),('CHA',11,'+0')],
  acts=[('attack','Longbow','+7 to hit, 1d8+3, far away (150 feet, up to 600).'),
   ('attack','Shortsword','+5 to hit, 1d6+3 damage.'),
   ('special','YOUR BIRD','(16 HP, armor 15, flies 60 feet.) It moves on your turn but only dodges unless you give an order. <b>Bonus action:</b> tell it to attack (+4 to hit, 1d4+5), help, or dash.'),
   ('spell','Hunter\'s Mark','(bonus action) Pick a target. Your weapon hits do +1d6 extra damage to it.'),
   ('heal','Cure Wounds','Touch a friend: heal 1d8+2.'),
   ('spell','Speak with Animals','Talk to animals for 10 minutes. Great for eagles.')],
  uses=[('Spell slots (each spell uses one)',3)],skills=[('Perception','+4','I notice sounds, smells and small details.'),('Stealth','+5','I sneak and hide.'),('Survival','+4','I follow tracks and find my way.')],gear='studded leather, longbow, 20 arrows, shortsword. Style: Archery (+2 with a bow).'),
 dict(name='ARTIFICER',tag='Armorer',hp=24,ac='16',notice=13,init='+2',abil=[('STR',9,'-1'),('DEX',14,'+2'),('CON',15,'+2'),('INT',16,'+3'),('WIS',13,'+1'),('CHA',11,'+0')],
  acts=[('attack','Thunder gauntlets','+5 to hit, 1d8+3 thunder. An enemy you hit has disadvantage on attacks against anyone but you until your next turn.'),
   ('attack','Fire Bolt','(cantrip, free to use) +5 to hit, 1d10 fire, 120 feet.'),
   ('special','Defensive Field','(twice a day, bonus action) Your armor gives you 3 extra HP.'),
   ('spell','Magic Missile','Three glowing darts, each 1d4+1 damage. They never miss.'),
   ('spell','Thunderwave','A blast around you: enemies make a Constitution save (DC 13) or take 2d8 and get pushed back 10 feet.'),
   ('heal','Cure Wounds','Touch a friend: heal 1d8+3.')],
  uses=[('Spell slots (each spell uses one)',3),('Defensive Field',2)],skills=[('Arcana','+5','I know how magic works.'),('Investigation','+5','I find clues and work out how things fit.'),('Perception','+3','I notice small details.'),("Tinker's tools",'+5','I fix and build gadgets.')],gear="scale mail (Arcane Armor), smith's tools, tinker's tools. Also: Faerie Fire, Detect Magic, Longstrider, Mending. Enhanced Defense: +1 armor."),
]

HOW='''<div class="page how">
<div class="head"><h1>HOW TO PLAY</h1><div class="sub">Your one-page card</div></div>
<h2>On your turn</h2>
<ul>
<li><b>Move</b> up to your speed (usually 30 feet).</li>
<li>Then do <b>ONE thing</b> from your sheet.</li>
</ul>
<div class="acts">
<div class="act attack"><div class="t">ATTACK</div><div class="d">Roll a <b>d20</b>. Add the number next to your weapon. If you reach the monster's armor number, you hit. Then roll your damage dice.</div></div>
<div class="act special"><div class="t">SPECIAL OR SPELL</div><div class="d">Use a power from your sheet. It tells you what to roll.</div></div>
<div class="act heal"><div class="t">HEAL OR HELP</div><div class="d">Heal a friend, or help a friend (they roll with advantage).</div></div>
<div class="act"><div class="t">TRY SOMETHING</div><div class="d">Say <b>"I want to try to..."</b>. The DM may ask you to roll a d20 and add a number from "I'm good at."</div></div>
</div>
<h2>Dice you will use</h2>
<div class="prompt">d20 for anything tricky and for attacks. Damage dice (d4, d6, d8, d10, d12) are written on your sheet, like <b>1d8+3</b>: roll one d8, then add 3.</div>
<h2>Advantage and disadvantage</h2>
<div class="prompt"><b>Advantage:</b> roll two d20 and use the <b>higher</b>. <b>Disadvantage:</b> roll two d20 and use the <b>lower</b>. The DM or your friends will tell you when.</div>
<h2>Hit points (HP)</h2>
<div class="prompt">Your HP is how much you can take. At 0 you fall asleep (nobody dies in this game). A friend can wake you. Resting gets HP and your special powers back.</div>
<h2>Three questions to ask yourself</h2>
<div class="prompt" style="font-size:12pt"><b>Can I talk to it? Can I trick it? Can I fight it?</b></div>
<h2>Your helpers</h2>
<div class="prompt">Katara and Gabrielle can answer questions. Ask the DM anything. It is always fine to say "I don't know what I can do."</div>
<div class="foot">Your DM keeps your full sheet. You never have to do the math.</div>
</div>'''

def main():
    body=HOW+''.join(sheet(c) for c in CLASSES)
    open('props/session-3/levi-sheets.html','w').write('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Levi Character Sheets</title><style>'+COMMON+'</style></head><body>'+body+'</body></html>')
main()
