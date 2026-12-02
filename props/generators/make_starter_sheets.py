#!/usr/bin/env python3
"""Starter Set style character sheets (2 pages each) for Levi's six level-3 class options.
Output: props/session-3/starter-sheets.html -> render with node props/generators/render_html_pdf.js.
Personality, ideals, bonds and flaws are deliberately BLANK. Background is blank too.
Numbers: level 3 Human, standard array +1 each, proficiency +2, 2014 rules."""
import html
E=html.escape
PB=2
SKILLS=[('Acrobatics','DEX'),('Animal Handling','WIS'),('Arcana','INT'),('Athletics','STR'),('Deception','CHA'),('History','INT'),('Insight','WIS'),('Intimidation','CHA'),('Investigation','INT'),('Medicine','WIS'),('Nature','INT'),('Perception','WIS'),('Performance','CHA'),('Persuasion','CHA'),('Religion','INT'),('Sleight of Hand','DEX'),('Stealth','DEX'),('Survival','WIS')]
NAMES={'STR':'STRENGTH','DEX':'DEXTERITY','CON':'CONSTITUTION','INT':'INTELLIGENCE','WIS':'WISDOM','CHA':'CHARISMA'}
HINT={'STR':'push, lift, hit','DEX':'quick, sneaky, aim','CON':'tough, stamina','INT':'smart, clues, magic','WIS':'notice, sense, nature','CHA':'charm, bold, perform'}
def mod(s): return (s-10)//2
def sg(n): return f'+{n}' if n>=0 else f'{n}'

ICON={
'axe':'<path d="M18 56 L44 8" /><path d="M36 12 C52 8 58 18 56 30 C48 28 40 26 34 22 Z" />',
'sword':'<path d="M32 4 L38 12 V40 H26 V12 Z" /><path d="M16 40 H48" /><path d="M32 40 V52" /><circle cx="32" cy="57" r="3" />',
'dagger':'<path d="M32 6 L38 14 V38 H26 V14 Z" /><path d="M20 38 H44" /><path d="M32 38 V54" />',
'bow':'<path d="M18 6 C50 20 50 44 18 58" /><path d="M18 6 V58" /><path d="M10 32 H52 M46 26 L52 32 L46 38" />',
'sun':'<circle cx="32" cy="32" r="11" /><path d="M32 6 V16 M32 48 V58 M6 32 H16 M48 32 H58 M14 14 L21 21 M43 43 L50 50 M50 14 L43 21 M21 43 L14 50" />','gear':'<circle cx="32" cy="32" r="11" /><circle cx="32" cy="32" r="4" /><path d="M32 6 V14 M32 50 V58 M6 32 H14 M50 32 H58 M14 14 L20 20 M44 44 L50 50 M50 14 L44 20 M20 44 L14 50" />'}
def icon(k,size=64): return f'<svg viewBox="0 0 64 64" width="{size}" height="{size}" fill="none" stroke="#000" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round">{ICON[k]}</svg>'
SHIELD='<svg viewBox="0 0 64 64" width="58" height="58" fill="none" stroke="#000" stroke-width="3.5"><path d="M32 4 L56 12 V32 C56 46 46 56 32 60 C18 56 8 46 8 32 V12 Z"/></svg>'
HEART='<svg viewBox="0 0 64 64" width="52" height="52" fill="none" stroke="#000" stroke-width="3.5"><path d="M32 56 C8 38 6 22 16 14 C24 8 32 14 32 20 C32 14 40 8 48 14 C58 22 56 38 32 56 Z"/></svg>'

def classes():
    A_FIGHT=dict(STR=16,DEX=14,CON=15,INT=9,WIS=13,CHA=11)
    fighter_prof=dict(armor='All armor and shields',weapons='Simple and martial weapons',tools='(none from class)')
    fighter_skills={'Athletics':1,'Perception':1}
    fighter_feat_common=[("Fighting Style: Defense","+1 AC while wearing armor.",0),("Second Wind","Bonus action: heal 1d10+3.",1),("Action Surge","Take one extra action on your turn.",1)]
    fighter_gear=['Chain mail, shield','Longsword','Light crossbow, 20 bolts',"Explorer's pack"]
    fighter_atk=[('Longsword','+5','1d8+3 slashing','1d10+3 with two hands'),('Light crossbow','+4','1d8+2 piercing','80/320 ft, loading')]
    return [
     dict(key='barb',name='BARBARIAN',sub='Totem Warrior (Eagle)',icon='axe',hd='3d12',hp=32,ac=14,ab=dict(STR=16,DEX=14,CON=15,INT=9,WIS=13,CHA=11),saves=['STR','CON'],skills={'Athletics':1,'Perception':1},
       prof=dict(armor='Light and medium armor, shields',weapons='Simple and martial weapons',tools='(none from class)'),
       atk=[('Greataxe','+5','1d12+3 slashing','heavy, two hands'),('Handaxe','+5','1d6+3 slashing','light, throw 20/60 ft')],
       feat=[("Rage","Bonus action: half damage from weapons, +2 to your hits. Eagle: Dash as a bonus action while raging.",3),("Reckless Attack","Attack with advantage; enemies get advantage on you till your next turn.",0),("Danger Sense","Advantage on Dex saves against things you can see.",0),("Unarmored Defense","AC = 10 + Dex + Con (no armor).",0)],
       gear=['Greataxe','2 handaxes',"Explorer's pack"],casting=None,extra=None),
     dict(key='champ',name='FIGHTER',sub='Champion',icon='sword',hd='3d10',hp=28,ac=19,ab=A_FIGHT,saves=['STR','CON'],skills=fighter_skills,prof=fighter_prof,atk=fighter_atk,
       feat=fighter_feat_common+[("Improved Critical","Your attacks crit on a natural 19 or 20.",0)],gear=fighter_gear,casting=None,extra=None),
     dict(key='bm',name='FIGHTER',sub='Battle Master',icon='sword',hd='3d10',hp=28,ac=19,ab=A_FIGHT,saves=['STR','CON'],skills=fighter_skills,prof=dict(armor='All armor and shields',weapons='Simple and martial weapons',tools="Smith's tools (Student of War)"),atk=fighter_atk,
       feat=fighter_feat_common+[("Combat Superiority","4 special d8 dice, refill on a rest. Save DC 13.",4)],gear=fighter_gear,casting=None,
       extra=('MANEUVERS (spend one die on a hit)',[("Trip Attack","Add the die to damage. Large or smaller targets make a Strength save or fall down."),("Precision Attack","Add the die to an attack roll."),("Riposte","Reaction when an enemy misses you in melee: hit back, add the die to damage.")])),
     dict(key='rogue',name='ROGUE',sub='Thief',icon='dagger',hd='3d8',hp=24,ac=14,ab=dict(STR=9,DEX=16,CON=15,INT=13,WIS=11,CHA=14),saves=['DEX','INT'],skills={'Acrobatics':1,'Investigation':1,'Perception':1,'Stealth':2},
       prof=dict(armor='Light armor',weapons='Simple weapons, hand crossbow, longsword, rapier, shortsword',tools="Thieves' tools (expertise: +7)"),
       atk=[('Rapier','+5','1d8+3 piercing','finesse'),('Shortbow','+5','1d6+3 piercing','80/320 ft'),('Dagger','+5','1d4+3 piercing','finesse, throw 20/60 ft'),('Sneak Attack','','+2d6','once per turn, with advantage or an ally next to the target')],
       feat=[("Expertise","Double your bonus for Stealth and thieves' tools.",0),("Cunning Action","Bonus action: Dash, Disengage or Hide.",0),("Fast Hands","Bonus action: use an object or pick a lock.",0),("Second-Story Work","Climb at full speed.",0),("Thieves' Cant","A secret rogue language.",0)],
       gear=['Leather armor','Rapier','Shortbow, 20 arrows','2 daggers',"Thieves' tools","Burglar's pack"],casting=None,extra=None),
     dict(key='ranger',name='RANGER',sub='Beast Master (bird)',icon='bow',hd='3d10',hp=28,ac=15,ab=dict(STR=13,DEX=16,CON=14,INT=9,WIS=15,CHA=11),saves=['STR','DEX'],skills={'Perception':1,'Stealth':1,'Survival':1},
       prof=dict(armor='Light and medium armor, shields',weapons='Simple and martial weapons',tools='(none from class)'),
       atk=[('Longbow','+7','1d8+3 piercing','150/600 ft (Archery +2)'),('Shortsword','+5','1d6+3 piercing','finesse, light'),('Bird: Shred','+4','1d4+5 slashing','bonus action to command')],
       feat=[("Fighting Style: Archery","+2 to attack rolls with ranged weapons.",0),("Favored Enemy","______________ (pick a kind of creature): advantage to track it.",0),("Natural Explorer","______________ (pick a terrain): travel bonuses.",0),("Primeval Awareness","Spend a spell slot to sense creature types nearby.",0)],
       gear=['Studded leather','Longbow, 20 arrows','Shortsword',"Explorer's pack"],
       casting=dict(dc=12,atk='+4',slots=3,cantrips=[],spells=[("Hunter's Mark","1st","Bonus action: mark a target; your weapon hits do +1d6 to it."),("Cure Wounds","1st","Touch: heal 1d8+2."),("Speak with Animals","1st","Talk to animals for 10 minutes.")]),
       extra=('YOUR BIRD (Beast of the Sky)',[("Stats","AC 15, 16 HP, flies 60 ft, Shred +4 to hit, 1d4+5."),("Commands","It moves and acts on your turn but only dodges unless you order it. Bonus action: Attack, Help or Dash. Or give up one of your own attacks."),("Name","____________________")])),
     dict(key='art',name='ARTIFICER',sub='Armorer',icon='gear',hd='3d8',hp=24,ac='16',ab=dict(STR=9,DEX=14,CON=15,INT=16,WIS=13,CHA=11),saves=['CON','INT'],skills={'Arcana':1,'Investigation':1,'Perception':1},
       prof=dict(armor='Light, medium and heavy armor, shields',weapons='Simple weapons',tools="Thieves' tools, tinker's tools (+5), smith's tools"),
       atk=[('Thunder gauntlets','+5','1d8+3 thunder','enemy hit has disadvantage vs others'),('Fire Bolt','+5','1d10 fire','cantrip, 120 ft')],
       feat=[("Arcane Armor","Your armor becomes magic armor (smith's tools in hand).",0),("Defensive Field","Bonus action: gain 3 temporary HP.",2),("Magical Tinkering","Touch a tiny object: a light, a sound or a message.",3),("Infuse Item","2 items at once. Known: Enhanced Defense (+1 armor), Enhanced Weapon, ________, ________.",0)],
       gear=['Scale mail (Arcane Armor)',"Smith's tools","Tinker's tools","Thieves' tools","Dungeoneer's pack"],
       casting=dict(dc=13,atk='+5',slots=3,cantrips=[("Fire Bolt","Ranged attack, 1d10 fire."),("Mending","Fix a break or tear.")],spells=[("Magic Missile","1st","Always ready: 3 darts, 1d4+1 each, never miss."),("Thunderwave","1st","Always ready: 15-ft blast, Con save DC 13 or 2d8 and pushed 10 ft."),("Cure Wounds","1st","Touch: heal 1d8+3."),("Faerie Fire","1st","20-ft cube, Dex save DC 13 or glowing (advantage to hit)."),("Detect Magic","1st","Sense magic within 30 ft."),("Longstrider","1st","Friend's speed +10 for an hour.")]),extra=None),
    ]

CSS='''@page{size:Letter;margin:0.3in}
*{box-sizing:border-box}
html,body{margin:0;background:#fff;color:#000}
body{font:9.4pt/1.22 system-ui,Arial,sans-serif}
.page{height:10.4in;width:7.9in;page-break-after:always;break-after:page;display:flex;flex-direction:column;gap:5px}
.page:last-child{page-break-after:auto;break-after:auto}
h1,h2,h3{margin:0}
.band{display:flex;align-items:center;gap:10px;border:3px solid #000;border-radius:10px;padding:5px 9px}
.band .t h1{font:800 24pt/1 Georgia,serif;letter-spacing:.02em}
.band .t .s{font:600 10pt system-ui}
.band .f{flex:1;display:grid;grid-template-columns:1fr 1fr;gap:3px 10px;font-size:9pt}
.band .f span{border-bottom:1.3px solid #000;min-height:17px;display:block}
.portrait{width:1.3in;height:1.05in;border:2.5px dashed #000;border-radius:8px;font:600 8pt system-ui;text-align:center;padding-top:36px;color:#444}
.nums{display:grid;grid-template-columns:repeat(6,1fr);gap:5px}
.num{border:2.8px solid #000;border-radius:9px;text-align:center;padding:2px 2px 3px;display:flex;flex-direction:column;align-items:center;justify-content:center}
.num b{font:800 20pt/1 Georgia,serif}
.num small{font:700 7.5pt system-ui;letter-spacing:.08em}
.num .sv{position:relative;display:inline-block;line-height:0}
.num .sv b{position:absolute;left:0;right:0;top:50%;transform:translateY(-50%);font-size:15pt;text-align:center}
.hpbox{grid-column:span 2;display:grid;grid-template-columns:auto 1fr;gap:6px;align-items:center;text-align:left}
.hpbox .big{font:800 24pt/1 Georgia,serif}
.cols{display:grid;grid-template-columns:4.45in 1fr;gap:6px;flex:1;min-height:0}
.ab2{display:grid;grid-template-columns:1fr 1fr;gap:6px;align-content:start}
.abwrap{display:flex;flex-direction:column;gap:6px}
.fill{flex:1;min-height:30px;background-image:repeating-linear-gradient(to bottom,transparent 0,transparent 19px,#000 19px,#000 20px)}
.rem{font-size:8.6pt}
.rem div{margin:2px 0}
.col{display:flex;flex-direction:column;gap:5px}
.ab{border:2.8px solid #000;border-radius:9px;padding:2px 7px 3px}
.ab .h{display:flex;align-items:center;gap:7px;border-bottom:1.5px solid #000;padding-bottom:2px;margin-bottom:2px}
.ab .sc{font:800 17pt/1 Georgia,serif;border:2.5px solid #000;border-radius:50%;width:34px;height:34px;display:flex;align-items:center;justify-content:center}
.ab .nm{flex:1;font:800 8.5pt system-ui;letter-spacing:.07em}
.ab .nm small{display:block;font:500 7pt system-ui;letter-spacing:0;color:#333}
.ab .md{font:800 15pt Georgia,serif;text-align:center;min-width:30px}
.ab .md i{display:block;font:600 6.5pt system-ui;font-style:normal;letter-spacing:.08em}
.row{display:flex;align-items:center;gap:5px;font-size:8.8pt;padding:0}
.dot{display:inline-block;width:10px;height:10px;border:2px solid #000;border-radius:50%}
.dot.f{background:#000}
.dot.e{background:#000;box-shadow:0 0 0 2px #fff,0 0 0 4px #000}
.row .b{margin-left:auto;font-weight:800;min-width:22px;text-align:right}
.row.sv{border-bottom:1px dotted #000;padding-bottom:2px;margin-bottom:1px;font-weight:700}
.box{border:2.8px solid #000;border-radius:9px;padding:4px 8px 5px}
.box h2{font:800 9pt system-ui;letter-spacing:.1em;text-transform:uppercase;border-bottom:1.5px solid #000;margin-bottom:3px;padding-bottom:1px}
table.at{width:100%;border-collapse:collapse;font-size:8.8pt}
table.at th{font:700 7pt system-ui;letter-spacing:.08em;text-align:left;border-bottom:1.5px solid #000;padding:1px 4px 1px 2px}
table.at td{padding:2px 4px 2px 2px;border-bottom:1px dotted #777;vertical-align:top}
.ck{display:inline-block;width:12px;height:12px;border:2px solid #000;border-radius:3px;margin-right:2px;vertical-align:-2px}
.feat{margin:3px 0;font-size:8.8pt}
.feat b{font-size:9.2pt}
.lines div{border-bottom:1.2px solid #000;height:17px}
.filled{font:500 9.3pt/1.3 system-ui;padding:2px 0 3px;border-bottom:1.2px solid #000}
.lines.tall div{height:20px}
.pbox{flex:1;display:flex;flex-direction:column}
.pbox .lines{flex:1}
.pbox .lines div{height:19px}
.tiny{font:500 7.5pt system-ui;color:#444;margin:1px 0 2px}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:6px}
.pg2{display:grid;grid-template-columns:1fr 1fr;gap:6px;flex:1;min-height:0;grid-template-rows:auto auto 1fr}
.grp{border:2.8px solid #000;border-radius:9px;overflow:hidden;margin-bottom:0}
.gh{display:flex;gap:6px;align-items:baseline;padding:2px 7px;border-bottom:2px solid #000;border-left:14px solid #333;font-size:8pt}
.gh b{font:800 9.5pt system-ui;letter-spacing:.1em}
.gh span{font:500 7.6pt system-ui;color:#222}
.grp.action .gh{border-left-color:#c0392b}.grp.bonus .gh{border-left-color:#5b4bb0}.grp.react .gh{border-left-color:#c27d10}.grp.free .gh{border-left-color:#1f8a63}.grp.always .gh{border-left-color:#666}
.grp .bd{padding:2px 7px 3px}
.it{font-size:8.5pt;margin:2px 0;line-height:1.2}
.it b{font-size:8.8pt}
.it.none{color:#555;font-style:italic}
.expl{font-size:7.9pt}
.expl table{width:100%;border-collapse:collapse}
.expl td{padding:1px 4px;border-bottom:1px dotted #777;vertical-align:top}
.expl td:first-child{width:84px;font:800 8pt system-ui;letter-spacing:.05em}
.foot{font:italic 8.5pt system-ui;text-align:center;border-top:1.5px solid #000;padding-top:2px;margin-top:auto}
.sp .sr{display:flex;gap:6px;align-items:flex-start;margin:2px 0;font-size:8.8pt;border-bottom:1px dotted #777;padding-bottom:2px}
.sp .sr b{min-width:96px}
.ref td,.ref th{font-size:10pt}
.ref .box{margin:4px 0}
.refp{display:flex;flex-direction:column;gap:4px;font-size:9.6pt}
.refp .box{padding:3px 8px 4px;margin:0}
.refp .ref td,.refp .ref th{font-size:9.6pt}
.refp h1{font:800 24pt Georgia,serif;border-bottom:4px solid #000}
'''


def U(n): return ''.join('<span class="ck"></span>' for _ in range(n))
TURN={
 'barb':dict(act=[("Reckless Attack","(add to an attack) Attack with advantage. Enemies get advantage on you until your next turn.",0)],
   bonus=[("Rage","Half damage from weapons and +2 to your hits. Eagle spirit: while raging, Dash as a bonus action.",3)],react=[],free=[],
   always=[("Danger Sense","Advantage on Dex saves against things you can see.",0),("Unarmored Defense","AC = 10 + Dex + Con if you wear no armor.",0),("Eagle spirit","While raging, enemies have disadvantage on opportunity attacks against you.",0)]),
 'champ':dict(act=[],bonus=[("Second Wind","Heal 1d10+3.",1)],react=[],free=[("Action Surge","Take one extra action this turn.",1)],
   always=[("Defense","+1 AC while wearing armor.",0),("Improved Critical","Your attacks are critical hits on a 19 or 20.",0)]),
 'bm':dict(act=[("Special dice (d8)","Spend one on a hit to use a maneuver. Refill on a rest.",4),("Trip Attack","(on a hit) Add the die to damage. A Large or smaller target makes a Strength save (DC 13) or falls down.",0),("Precision Attack","Add the die to an attack roll.",0)],
   bonus=[("Second Wind","Heal 1d10+3.",1)],react=[("Riposte","When an enemy misses you in melee, hit back and add a die to damage.",0)],free=[("Action Surge","Take one extra action this turn.",1)],
   always=[("Defense","+1 AC while wearing armor.",0),("Student of War","Good with smith's tools.",0)]),
 'rogue':dict(act=[("Sneak Attack","(add to a hit, once per turn) +2d6 damage if you have advantage or an ally is next to the target. On a critical hit, the 2d6 counts too.",0)],
   bonus=[("Cunning Action","Dash, Disengage (walk away safely) or Hide.",0),("Fast Hands","A Sleight of Hand check, or use thieves' tools to pick a lock or disarm a trap.",0)],react=[],free=[],
   always=[("Expertise","Stealth and thieves' tools count double.",0),("Second-Story Work","Climb at full speed.",0),("Thieves' Cant","A secret rogue language.",0)]),
 'ranger':dict(act=[("Spell slots","Each spell below uses one.",3),("Cure Wounds","Touch a friend: heal 1d8+2.",0),("Speak with Animals","Talk to animals for 10 minutes.",0),("Primeval Awareness","Sense creature types nearby.",0)],
   bonus=[("Hunter's Mark","(uses a slot) Mark a target. Your weapon hits do +1d6 to it.",0),("Command your bird","It attacks (+4, 1d4+5), helps or dashes. Otherwise it dodges.",0)],react=[],free=[],
   always=[("Archery","+2 to attack rolls with ranged weapons.",0),("Favored Enemy","____________ (pick a kind of creature)",0),("Natural Explorer","____________ (pick a terrain)",0)]),
 'art':dict(act=[("Spell slots","Each spell below uses one.",3),("Magic Missile","3 darts, 1d4+1 each. They never miss.",0),("Thunderwave","Blast around you: Con save DC 13 or take 2d8 and get pushed 10 ft.",0),("Cure Wounds","Touch a friend: heal 1d8+3.",0),("Faerie Fire","Dex save DC 13 or glow: attacks against them have advantage.",0),("Detect Magic / Longstrider","Sense magic nearby, or a friend runs faster.",0),("Magical Tinkering","Touch a tiny object: it gets a light, sound or message.",3),("Arcane Armor","Turn your armor magic (smith's tools in hand).",0)],
   bonus=[("Defensive Field","Gain 3 temporary HP.",2)],react=[],free=[],
   always=[("Enhanced Defense","+1 armor (infused item).",0),("Infuse Item","2 items at once. Known: Enhanced Defense, Enhanced Weapon, ______, ______.",0)]),
}
TURN['judy']=dict(act=[],bonus=[("Second Wind","Heal 1d10+2.",1)],react=[],free=[("Action Surge","Take one extra action this turn.",1)],
   always=[("Dueling","+2 damage with a one-handed melee weapon and no other weapon (a shield is fine).",0),("Darkvision","See in the dark up to 60 ft.",0),("Keen Senses","You are good at Perception.",0),("Fey Ancestry","Advantage on saves against being charmed. Magic cannot put you to sleep.",0),("Trance","Rest 4 hours instead of sleeping 8.",0)])
TURN['dormir']=dict(act=[("Spell slots (1st level)","Each spell below uses one.",3),("Cantrips (free)","Light, Guidance, Sacred Flame (DC 12, 1d8), Word of Radiance (DC 12, 1d6, 5 ft).",0),("Guiding Bolt","Attack +4, 4d6 radiant. Next attack on it has advantage.",0),("Cure Wounds","Touch: heal 1d8+2.",0),("Burning Hands","15-ft cone, Dex DC 12, 3d6 fire (half on save).",0),("Faerie Fire","20-ft cube, Dex DC 12 or glow: attacks on them have advantage.",0),("Inflict Wounds","Melee attack +4, 3d10 necrotic.",0),("Radiance of the Dawn","30-ft burst, Con DC 12, 2d10+2 radiant (half on save).",1)],
   bonus=[],react=[("Warding Flare","When an enemy within 30 ft attacks you, it has disadvantage on that attack.",2)],free=[],
   always=[("Darkvision","See in the dark up to 60 ft.",0),("Dwarven Resilience","Advantage on poison saves. Resist poison damage.",0),("Stonecunning","Double History bonus on stonework.",0)])
GRP=[('action','ACTION','1 per turn. Weapon attacks and spells go here.'),('bonus','BONUS ACTION','1 per turn, only if a power says so.'),('react','REACTION','1 per round, on someone else\'s turn.'),('free','FREE','No action needed.'),('always','ALWAYS ON','No action. It just works.')]
def turn_html(c):
    d=TURN[c['key']]; out=''
    for k,title,sub in GRP:
        items=d.get({'action':'act'}.get(k,k),[])
        body=''
        if k=='action':
            atk=''.join(f'<tr><td><b>{E(n)}</b></td><td><b>{b}</b></td><td>{E(dm)}</td><td>{E(nt)}</td></tr>' for n,b,dm,nt in c['atk'])
            body+=f'<table class="at"><tr><th>WEAPON ATTACK</th><th>HIT</th><th>DAMAGE</th><th>NOTES</th></tr>{atk}</table>'
        for n,tx,u in items:
            body+=f'<div class="it"><b>{E(n)}</b> {U(u)} {E(tx)}</div>'
        if k=='bonus' and not items: body+='<div class="it none">None yet.</div>'
        if k in('react','free') and not items:
            body+='<div class="it none">None yet.</div>' if k=='free' else '<div class="it none">Opportunity attack (everyone): when an enemy walks out of your reach, make one melee attack.</div>'
        elif k=='react':
            body+='<div class="it"><b>Opportunity attack</b> (everyone) When an enemy walks out of your reach, make one melee attack.</div>'
        out+=f'<div class="grp {k}"><div class="gh"><b>{title}</b><span>{sub}</span></div><div class="bd">{body}</div></div>'
    return out
EXPL='''<div class="box expl"><h2>What can I do on my turn?</h2><table>
<tr><td>MOVE</td><td>Up to your speed (30 ft), before, after or between things you do.</td></tr>
<tr><td>ACTION</td><td>Do <b>one</b>: attack, cast a spell, use a power, Dash (move again), Dodge (you are harder to hit), Help a friend (they roll with advantage), Hide, or Shove or Grab (instead of an attack).</td></tr>
<tr><td>BONUS ACTION</td><td>One extra thing, only if a power says "bonus action."</td></tr>
<tr><td>REACTION</td><td>On <i>someone else's</i> turn, when something triggers it. One per round.</td></tr>
<tr><td>FREE</td><td>Talk, and use or grab an object (draw a weapon, open a door).</td></tr>
<tr><td>ATTACK ROLL</td><td>d20 + HIT. Reach the enemy's armor class (AC) to hit. Then roll damage.</td></tr>
<tr><td>CRITICAL HIT</td><td>A natural 20 (some heroes: 19 or 20). Every damage die counts as its highest number. Then roll the dice again and add them. Bonus once.</td></tr>
<tr><td>SKILL CHECK</td><td>Say "I want to try to..." Roll d20 + the skill bonus. Beat the DM's number.</td></tr>
<tr><td>SAVING THROW</td><td>Something happens <i>to</i> you (a spell, a trap). Roll d20 + your saving throw bonus. Reach the DM's number to resist.</td></tr>
<tr><td>ADVANTAGE</td><td>Roll two d20, keep the higher. Disadvantage: keep the lower.</td></tr>
<tr><td>HEALING POTION</td><td>Bonus action: roll the dice. Whole action: take the highest number.</td></tr></table></div>'''

def ab_card(c,k):
    s=c['ab'][k]; m=mod(s); prof=k in c['saves']
    rows=f'<div class="row sv"><span class="dot {"f" if prof else ""}"></span> Saving throw <span class="b">{sg(m+(PB if prof else 0))}</span></div>'
    for n,a in SKILLS:
        if a!=k: continue
        p=c['skills'].get(n,0)
        dot='e' if p==2 else ('f' if p==1 else '')
        rows+=f'<div class="row"><span class="dot {dot}"></span> {n} <span class="b">{sg(m+PB*p)}</span></div>'
    return f'<div class="ab"><div class="h"><div class="sc">{s}</div><div class="nm">{NAMES[k]}<small>{HINT[k]}</small></div><div class="md">{sg(m)}<i>BONUS</i></div></div>{rows}</div>'

def page1(c):
    ab=c['ab']; dex=mod(ab['DEX']); per=mod(ab['WIS'])+PB*c['skills'].get('Perception',0)
    top=f'''<div class="band">{icon(c['icon'],62)}<div class="t"><h1>{c['name']}</h1><div class="s">Level {c.get('level',3)} &middot; {E(c['sub'])} &middot; {E(c.get('race','Human'))}</div></div>
<div class="f"><div>Hero name <span>{E(c.get('hero',''))}</span></div><div>Player <span>{E(c.get('player',''))}</span></div><div>Background <span>{E(c.get('bg',''))}</span></div><div>Languages: {c.get('langs','Common + <span style="display:inline-block;width:70px"></span>')}</div></div><div class="portrait">Draw your hero</div></div>'''
    nums=f'''<div class="nums">
<div class="num"><span class="sv">{SHIELD}<b style="font-size:15pt">{c['ac']}</b></span><small>ARMOR CLASS</small></div>
<div class="num"><b>{sg(dex)}</b><small>GO FIRST</small><small style="font-weight:500">(initiative)</small></div>
<div class="num"><b>{c.get('speed',30)}</b><small>SPEED (ft)</small></div>
<div class="num"><b>{sg(PB)}</b><small>GOOD-AT BONUS</small><small style="font-weight:500">(proficiency)</small></div>
<div class="num"><b>{10+per}</b><small>NOTICE</small><small style="font-weight:500">(passive Perception)</small></div>
<div class="num"><b>{c['hd']}</b><small>HIT DICE</small><small style="font-weight:500">(rest to heal)</small></div>
</div>
<div class="nums" style="grid-template-columns:2fr 1fr 1fr">
<div class="num hpbox" style="grid-column:auto"><span class="sv">{HEART}<b style="font-size:13pt;top:46%">{c['hp'] if c['hp'] else '__'}</b></span><div><small>HIT POINTS (max)</small><br>Now: <span style="display:inline-block;width:60px;border-bottom:1.5px solid #000"></span> &nbsp;Temp: <span style="display:inline-block;width:40px;border-bottom:1.5px solid #000"></span></div></div>
<div class="num" style="align-items:flex-start;padding:4px 8px"><small>ASLEEP SAVES (at 0 HP)</small><div>Wake <span class="ck"></span><span class="ck"></span><span class="ck"></span></div><div>Fail <span class="ck"></span><span class="ck"></span><span class="ck"></span></div></div>
<div class="num" style="align-items:flex-start;padding:4px 8px"><small>INSPIRATION</small><div style="margin-top:2px"><span class="ck" style="width:20px;height:20px"></span> clever idea? </div></div>
</div>'''
    colA=ab_card(c,'STR')+ab_card(c,'DEX')+ab_card(c,'INT')
    colB=ab_card(c,'CON')+ab_card(c,'WIS')+ab_card(c,'CHA')
    colC=turn_html(c)+'<div class="box" style="flex:1;display:flex;flex-direction:column;min-height:48px"><h2>Notes and loot</h2><div class="fill"></div></div>'
    left=f'<div class="abwrap"><div class="ab2"><div class="col">{colA}</div><div class="col">{colB}</div></div>{EXPL}</div>'
    return f'<div class="page">{top}{nums}<div class="cols">{left}<div class="col" style="gap:4px">{colC}</div></div></div>'

def blanklines(n): return '<div class="lines">'+''.join('<div></div>' for _ in range(n))+'</div>'
def page2(c):
    gear=''.join(f'<div class="feat"><span class="ck"></span>{E(g)}</div>' for g in c['gear'])+''.join('<div class="feat"><span class="ck"></span><span style="display:inline-block;width:80%;border-bottom:1px solid #000"></span></div>' for _ in range(3))
    prof=c['prof']
    profbox=f'''<div class="box"><h2>Proficiencies</h2><div class="feat"><b>Armor:</b> {E(prof['armor'])}</div><div class="feat"><b>Weapons:</b> {E(prof['weapons'])}</div><div class="feat"><b>Tools:</b> {E(prof['tools'])}</div><div class="feat"><b>Saving throws:</b> {', '.join(c['saves'])}</div>{c.get('prof_tail','<div class="feat"><b>Languages:</b> Common, ____________</div><div class="feat"><b>Background skills:</b> ____________ and ____________ (+2 each)</div>')}</div>'''
    left=f'''<div class="box"><h2>Gear</h2>{gear}<div class="feat">{c.get('coins','Gold: ________ &nbsp; Silver: ______ &nbsp; Copper: ______')}</div></div>{profbox}'''
    # right: spells or tricks
    right=''
    cs=c['casting']
    if cs:
        slots=''.join('<span class="ck"></span>' for _ in range(cs['slots']))
        rows=''
        for n,d in cs['cantrips']: rows+=f'<div class="sr"><b>{E(n)}</b><span>Cantrip (free). {E(d)}</span></div>'
        for n,l,d in cs['spells']: rows+=f'<div class="sr"><b>{E(n)}</b><span>{E(d)}</span></div>'
        right+=f'<div class="box sp"><h2>Spells</h2><div class="feat">Spell save DC <b>{cs["dc"]}</b> &nbsp; Spell attack <b>{cs["atk"]}</b> &nbsp; 1st-level slots {slots}</div>{rows}</div>'
    if c.get('extra'):
        t,items=c['extra']
        right+=f'<div class="box sp"><h2>{E(t)}</h2>'+''.join(f'<div class="sr"><b>{E(n)}</b><span>{E(d)}</span></div>' for n,d in items)+'</div>'
    right+='<div class="box" style="flex:1;display:flex;flex-direction:column;min-height:70px"><h2>Clever ideas to try</h2><div class="tiny">Tricks, plans and "what if I..." ideas for my hero.</div><div class="fill"></div></div>'
    def pers(title,hint,n):
        txt=c.get('pers',{}).get(title)
        body=(f'<div class="filled">{E(txt)}</div>'+blanklines(max(1,n-2))) if txt else blanklines(n)
        return f'<div class="box pbox"><h2>{title}</h2><div class="tiny">{hint}</div>{body}</div>'
    personality=f'''<div class="grid2" style="grid-column:1/3">
{pers('Personality traits','How does my hero act and talk?',3)}
{pers('Ideals','What does my hero believe in?',3)}
{pers('Bonds','Who or what does my hero care about?',3)}
{pers('Flaws','What gets my hero into trouble?',3)}
</div>'''
    story=f'''<div class="grid2" style="grid-column:1/3"><div class="box pbox"><h2>My hero's story</h2><div class="tiny">Where from? What do they want?</div>{('<div class="filled">'+E(c['story'])+'</div>'+blanklines(4)) if c.get('story') else blanklines(6)}</div>
<div class="box pbox"><h2>Notes, loot and cool moments</h2><div class="tiny">People met, loot found, clever things my hero did, ideas to try next.</div>{blanklines(6)}</div></div>'''
    return f'''<div class="page"><div class="band" style="padding:3px 9px">{icon(c['icon'],40)}<div class="t"><h1 style="font-size:16pt">{c['name']} &middot; {E(c['sub'])}</h1></div><div class="f" style="grid-template-columns:1fr"><div>Hero name <span></span></div></div></div>
<div class="pg2"><div class="col">{left}</div><div class="col">{right}</div>{personality}{story}</div>
<div class="foot">Stuck? Say: "I want to try to..." and tell the DM what you imagine. Your DM keeps your full rules.</div></div>'''


def creativepage():
    box=lambda h,b: f'<div class="box"><h2>{h}</h2>{b}</div>'
    return f'''<div class="page refp"><h1>CREATIVE MOVES</h1>
<div class="box"><b>Your sheet lists what your hero is good at. You can try other things too.</b> Say what you want to do. The DM will say yes, or give you a number to beat.</div>
<div class="grid2" style="align-items:start">
{box('Shove','Instead of one attack, try to push a creature or knock it down. Roll <b>Strength (Athletics)</b>. The creature rolls Strength (Athletics) or Dexterity (Acrobatics), whichever it likes. The higher roll wins. If you win, it falls down or slides 5 feet away from you. It cannot be more than one size bigger than you. A tie means nothing happens.')}
{box('Grab','Instead of one attack, grab a creature with a free hand. Roll the same contest. If you win, it is grabbed and cannot run away. You can let go any time. If you move, you can drag it with you.')}
{box('Help','Give a friend a better chance. They roll two d20 and keep the higher on their next try. Or help a friend attack something that is next to you.')}
{box('Ready','Make a plan for later. Say: "If this happens, I will do that." When it happens, use your reaction.')}
{box('Hide, then strike','Hide, then attack from hiding. If they cannot see you, you attack with advantage.')}
{box('Use the room','Look around. Mirrors, ropes, crates, honey, a loose floorboard. Tell the DM what you see and what you want to try.')}
{box('Talk, scare, trick','Not every fight needs a fight. Some creatures will talk. Some can be scared, fooled or bribed with a snack.')}
{box('Team up','Two heroes, one plan. One distracts. One acts.')}
</div>
{box('How the DM decides','Easy ideas just work. Harder ideas get a number to beat. A really good plan gets advantage. If you fail, something funny or annoying happens. You are never in trouble for trying.')}
{box('A clever idea earns inspiration','Tick the inspiration box on your sheet. Later, roll one d20 with advantage whenever you like.')}
{box('Ideas to try','Shove a crab off a dock. Fix a creature\'s broken claw. Turn a crank to flip gravity. Offer a snack. Shine a mirror. Hide and wait for the right moment.')}
</div>'''

def refpages():
    how='''<div class="page refp"><h1>HOW TO PLAY</h1>
<div class="box"><h2>On your turn</h2><table class="at ref">
<tr><td><b>MOVE</b></td><td>Up to your speed (usually 30 feet). Move before, after or between things you do.</td></tr>
<tr><td><b>ACTION</b></td><td>Do <b>one</b> thing: attack, cast a spell, use a power, Dash (move again), Dodge (you are harder to hit), Help a friend (they roll with advantage), Hide, or Shove or Grab (see Creative Moves).</td></tr>
<tr><td><b>BONUS ACTION</b></td><td>One extra thing, but only if a power says "bonus action." Do it before or after your action.</td></tr>
<tr><td><b>REACTION</b></td><td>Happens on <i>someone else's</i> turn, when something triggers it. You get one per round. Everyone can make an <b>opportunity attack</b>: when an enemy walks out of your reach, hit them once.</td></tr>
<tr><td><b>FREE</b></td><td>Talk, and use or grab an object: draw a weapon, open a door, pick something up. If it would take a long time, the DM will tell you.</td></tr></table></div>
<div class="box"><h2>Example turn</h2><ol style="margin:2px 0 2px 18px;padding:0"><li><b>Move:</b> walk 15 feet toward a crab.</li><li><b>Action:</b> attack with a longsword. Roll a d20 and add +5. You roll 11, so that is 16. The crab's armor class is 15, so you hit.</li><li><b>Damage:</b> roll 1d8 and add 3. You roll 6, so the crab takes 9 damage.</li><li><b>Bonus action:</b> if your hero has one, like Second Wind, use it now.</li><li><b>Reaction:</b> later, on the crab's turn, it scuttles away. You can use your reaction for an opportunity attack.</li></ol></div>
<div class="box"><h2>Our house rules</h2><ol style="margin:2px 0 2px 18px;padding:0"><li><b>Objects are free.</b> Drawing a weapon, opening a door or grabbing something does not use your action.</li><li><b>Critical hit</b> (a natural 20): every damage die counts as its highest number, then you roll the dice again and add them, plus your bonus once. Example: a longsword hits for 1d8+3. The first d8 counts as 8. You roll another d8 and get 5. Then add 3. Total: 8 + 5 + 3 = 16.</li><li><b>Healing potion.</b> Drink it as a <b>bonus action</b> and roll the healing dice. Or use your <b>whole action</b> and take the highest number. Example: a potion heals 2d4+2. Bonus action: roll 2d4 and add 2. Whole action: 4 + 4 + 2 = 10.</li></ol></div>
<div class="grid2"><div class="box"><h2>To hit</h2>Roll a <b>d20</b>. Add the number next to your weapon. Reach the monster's <b>armor class</b> or higher and you hit. Then roll damage.</div>
<div class="box"><h2>To try something tricky</h2>Say <b>"I want to try to..."</b>. The DM sets a number. Roll a <b>d20</b> and add your skill bonus.</div>
<div class="box"><h2>Advantage / disadvantage</h2>Advantage: roll two d20, use the <b>higher</b>. Disadvantage: roll two, use the <b>lower</b>.</div>
<div class="box"><h2>Saving throws</h2>Sometimes a spell or trap happens <i>to</i> you. Roll a d20 and add your saving throw number. Beat the DM's number to resist.</div></div>
<div class="box"><h2>Hit points and resting</h2>HP is how much you can take. At 0 HP you fall asleep, and nobody dies in this game. Roll an Asleep save each turn. A friend can wake you. A short rest (an hour) and a long rest (a night) bring back HP and powers.</div>
<div class="box"><h2>Reading your sheet</h2>Big shapes up top are the numbers you use most. Each ability card shows its <b>bonus</b> and the skills that use it. A filled dot means you are good at that skill, so the bonus already includes +2.</div>
<div class="box"><h2>Real game words</h2>Your DM and other players will use these. <b>Armor class (AC)</b> = how hard you are to hit. <b>Initiative</b> = who goes first. <b>Proficiency</b> = your good-at bonus. <b>Modifier</b> = a bonus from an ability. <b>Saving throw</b> = a roll to resist something.</div>
<div class="box"><h2>Three questions to ask yourself</h2><span style="font-size:14pt"><b>Can I talk to it? Can I trick it? Can I fight it?</b></span></div>
<div class="box"><h2>Your helpers</h2>Katara and Gabrielle can answer questions. Ask the DM anything. It is always fine to say "I don't know what I can do."</div></div>'''
    PLAIN={'Acrobatics':'I flip, balance and dodge.','Animal Handling':'I calm and understand animals.','Arcana':'I know how magic works.','Athletics':'I climb, jump, swim, push and lift.','Deception':'I fib, bluff and disguise the truth.','History':'I remember what happened long ago.','Insight':'I can tell how people feel and when they are lying.','Intimidation':'I scare people into doing things.','Investigation':'I find clues and work out how things fit.','Medicine':'I help hurt or sick friends.','Nature':'I know plants, animals and weather.','Perception':'I notice sounds, smells and small details.','Performance':'I sing, act, play and entertain.','Persuasion':'I talk people into things politely.','Religion':'I know legends, holy places and customs.','Sleight of Hand':'I pick pockets and do quick, tricky things with my hands.','Stealth':'I sneak and hide.','Survival':'I follow tracks and find my way.'}
    rows=''
    for k in ['STR','DEX','CON','INT','WIS','CHA']:
        sk=[n for n,a in SKILLS if a==k]
        body=''.join(f'<tr><td><b>{n}</b></td><td>{PLAIN[n]}</td></tr>' for n in sk) or f'<tr><td colspan="2"><i>No skills. It gives you more hit points and helps you resist poison and tiredness.</i></td></tr>'
        rows+=f'<div class="box"><h2>{NAMES[k]} ({k})</h2><table class="at ref">{body}</table></div>'
    skills=f'<div class="page refp"><h1>SKILLS IN PLAIN WORDS</h1><div class="grid2" style="align-items:start">{rows}</div><div class="tiny" style="font-size:9pt">Armor, weapon and tool skills work the same way. If your sheet says you are good at it, add +2.</div></div>'
    return how+creativepage()+skills


def lvlpage(title,body):
    return f'<div class="page refp"><h1>{title}</h1>{body}</div>'
JUDY_L3=lvlpage('LEVEL 3 CARD: JUDY',"""<div class="box"><h2>Level up in 4 steps</h2><ol style="margin:2px 0 2px 18px;padding:0"><li><b>Max HP:</b> roll 1d10 or take 6, then add 2. Write it here: ____ + 2 = new max HP ____.</li><li><b>Hit dice:</b> you now have 3d10.</li><li><b>Good-at bonus:</b> it stays +2.</li><li><b>Pick your path</b> below. It is the big choice at level 3. Ask the DM any question first.</li></ol></div>
<div class="grid2" style="grid-template-columns:1fr 1fr 1fr;align-items:start">
<div class="box"><h2>Champion</h2><div class="tiny">Simple and strong. Easiest.</div>Your attacks are critical hits on a 19 or 20, not just a 20. That is all you have to remember. (House rule: a crit means the damage dice count as their highest number, then you roll them again and add.)<div class="feat" style="margin-top:6px"><span class="ck"></span> This is my path</div></div>
<div class="box"><h2>Battle Master</h2><div class="tiny">Tricks and moves. Medium.</div>You get <b>4 special d8 dice</b> that refill on a rest. Spend one on a hit to do a trick: <b>Trip Attack</b> (knock a target down), <b>Precision Attack</b> (add the die to a miss), <b>Riposte</b> (hit back when someone misses you). Trick save DC 13.<div class="feat" style="margin-top:6px"><span class="ck"></span> This is my path</div></div>
<div class="box"><h2>Eldritch Knight</h2><div class="tiny">A little magic. Hardest.</div>You learn some wizard spells and cast them with Intelligence (+1): spell save DC 11, spell attack +3. You know 2 cantrips and 3 spells, with 2 first-level slots. A good first spell is <b>Shield</b> (reaction: +5 armor until your next turn). Your sword also cannot be taken from you.<div class="feat" style="margin-top:6px"><span class="ck"></span> This is my path</div></div>
</div>
<div class="box"><h2>What does not change</h2>Second Wind, Action Surge, Dueling, your longsword and longbow, your armor class (18), and your speed (30).</div>
<div class="box"><h2>My choice and my new numbers</h2><div class="feat">Path: ________________________ &nbsp; New max HP: ________ &nbsp; New things I can do: _________________________________</div><div class="lines tall"><div></div><div></div><div></div></div></div>""")
DORMIR_L3=lvlpage('LEVEL 3 CARD: DORMIR',"""<div class="box"><h2>Level up in 4 steps</h2><ol style="margin:2px 0 2px 18px;padding:0"><li><b>Max HP:</b> roll 1d8 or take 5, then add 2. Write it here: ____ + 2 = new max HP ____.</li><li><b>Hit dice:</b> you now have 3d8.</li><li><b>Spell slots:</b> you now have <b>4 first-level</b> and <b>2 second-level</b> slots.</li><li><b>Prepare your spells.</b> You can prepare your Wisdom bonus plus your level: 2 + 3 = 5 spells. Domain spells are extra and always ready.</li></ol></div>
<div class="grid2" style="align-items:start">
<div class="box"><h2>New domain spells (free, always ready)</h2><b>Flaming Sphere:</b> a rolling ball of fire. Move it with a bonus action. Enemies next to it make a Dex save (DC 12) or take 2d6 fire.<br><b>Scorching Ray:</b> three rays of fire. Each is a spell attack (+4) for 2d6 fire.</div>
<div class="box"><h2>Pick new second-level spells to prepare</h2><b>Spiritual Weapon:</b> a floating weapon that attacks for you (bonus action).<br><b>Lesser Restoration:</b> end poison, blindness, deafness or paralysis on a friend.<br><b>Aid:</b> three friends get +5 maximum HP for 8 hours.<br><b>Prayer of Healing:</b> a 10-minute rest-time heal for up to six friends.</div>
</div>
<div class="box"><h2>What does not change</h2>Radiance of the Dawn (once per rest), Warding Flare (2 uses), Darkvision, Dwarven Resilience, Stonecunning, your armor class (18), and your speed (25).</div>
<div class="box"><h2>My spells and new numbers</h2><div class="feat">New max HP: ________ &nbsp; Second-level spells I prepared: ________________ &nbsp; ________________</div><div class="lines tall"><div></div><div></div><div></div></div></div>""")

def players():
    judy=dict(key='judy',name='JUDY',sub='Fighter',icon='sword',hd='2d10',hp='',ac=18,level=2,race='Elf',hero='Judy the Christmas Elf',player='Katara',bg='Raised in the North Pole',langs='Common + 1 (______)',
      ab=dict(STR=16,DEX=15,CON=14,INT=13,WIS=10,CHA=10),saves=['STR','CON'],skills={'Athletics':1,'Perception':1},
      prof=dict(armor='All armor and shields',weapons='Simple and martial weapons',tools='None'),
      prof_tail='<div class="feat"><b>Languages:</b> Common + 1 more (______)</div><div class="feat"><b>Skills:</b> Athletics, and Perception from being an elf (Keen Senses).</div><div class="feat"><b>Fighting style:</b> Dueling</div>',
      atk=[('Longsword','+5','1d8+5 slashing','Dueling +2. Two hands: 1d10+3'),('Longbow','+4','1d8+2 piercing','150/600 ft')],
      gear=['Breastplate','Shield','Longsword','Longbow, ______ arrows','Book: "Art of the ____ Book"','Health potion x2','Rope of climbing','Cocoa thermos','Nog Wild'],coins='Gold: 135 &nbsp; Silver: ______ &nbsp; Copper: ______',casting=None,extra=None,pers={},story='')
    dorm=dict(key='dormir',name='DORMIR',sub='Light Cleric',icon='sun',hd='2d8',hp=18,ac=18,level=2,race='Mountain Dwarf',hero='Dormir Amberforge',player='Gabrielle',bg='',langs='Common, Dwarvish',speed=25,
      ab=dict(STR=16,DEX=14,CON=14,INT=10,WIS=15,CHA=10),saves=['WIS','CHA'],skills={'History':1,'Insight':1,'Medicine':1,'Persuasion':1,'Religion':1},
      prof=dict(armor='Light and medium armor, shields',weapons='Simple weapons, battleaxe, handaxe, light hammer, warhammer',tools="One set of artisan's tools: ______ (smith's tools, brewer's supplies or mason's tools)"),
      prof_tail='<div class="feat"><b>Languages:</b> Common, Dwarvish</div><div class="feat"><b>Skills:</b> History, Insight, Medicine, Persuasion, Religion.</div><div class="feat"><b>Channel Divinity:</b> once per rest (Radiance of the Dawn).</div>',
      atk=[('Battleaxe','+5','1d8+3 slashing','Two hands: 1d10+3'),('Light crossbow','+4','1d8+2 piercing','80/320 ft, loading')],
      gear=['Breastplate','Shield','Battleaxe','Light crossbow, ______ bolts','Starsilver (a piece of the Star)'],casting=dict(dc=12,atk='+4',slots=3,
        cantrips=[("Light","Make an object glow."),("Guidance","A friend adds 1d4 to one skill check."),("Sacred Flame","Dex save DC 12 or take 1d8 radiant."),("Word of Radiance","Enemies within 5 ft: Con save DC 12 or take 1d6 radiant.")],
        spells=[("Guiding Bolt","1st","Ranged attack +4, 4d6 radiant. The next attack on it has advantage."),("Cure Wounds","1st","Touch: heal 1d8+2."),("Burning Hands","1st","(Domain, always ready) 15-ft cone, Dex save DC 12, 3d6 fire."),("Faerie Fire","1st","(Domain, always ready) 20-ft cube, Dex save DC 12 or glowing."),("Inflict Wounds","1st","Melee attack +4, 3d10 necrotic.")]),extra=None,
      pers={'Personality traits':'Can be a little rough but tries to be well intentioned.','Ideals':'Protect at any cost.','Bonds':'Amberspire Mountain folk.','Flaws':"Sometimes I can't see the gray area. I expect others to be as clear and honest as I am."},
      story="I'm part of a mountain dwarf family from the Amberspire Mountains, where we were brought up to forge the brightest of metals. I'm looking for adventure to find the purest of metals to bring back home to forge.")
    return judy,dorm
HEAD='<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{t}</title><style>'+CSS+'</style></head><body>{b}</body></html>'
def main():
    body=refpages()+''.join(page1(c)+page2(c) for c in classes())
    open('props/session-3/starter-sheets.html','w').write(HEAD.replace('{t}','Starter Character Sheets').replace('{b}',body))
    judy,dorm=players()
    pb=page1(judy)+page2(judy)+JUDY_L3+page1(dorm)+page2(dorm)+DORMIR_L3
    open('props/session-3/player-sheets.html','w').write(HEAD.replace('{t}','Judy and Dormir Sheets').replace('{b}',pb))
if __name__=='__main__':
    main()
