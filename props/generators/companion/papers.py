"""Every paper the players get to read in Session 3, in one place.
Used by the Storybook (readable paper pages) and the companion (owner letters).
Text is what the in-world author wrote, nothing more (handout-prop-split)."""

PAPERS = {
 # Bryan's slips (the printed slips are Bryan-Slips.pdf; the misspelling on LP-001 is deliberate)
 'slip-lantern': dict(kind='card', title="Bryan's slip", html='<p class="hd">LISTINGTON PROPERTIES &nbsp; LP-001</p><h3>The Lantern House</h3><p>1 Gull Stair, Harbor Cliffs</p><p>Owner: the harbor authority. Clear the squatters and it is yours.</p><p>Small complication: some birds.</p><p class="sig">Owner motivated. Terms friendly. A real gem. B.L.</p><p class="stamp">HARBOR AUTHROITY: APPROVED</p>'),
 'slip-teahouse': dict(kind='card', title="Bryan's slip", html='<p class="hd">LISTINGTON PROPERTIES &nbsp; LP-002</p><h3>The Cloud-Moored Teahouse</h3><p>Moored above Berth 12, Baldur\'s Gate harbor</p><p>Owner: a tea merchant, tired of the wind.</p><p>Small complication: a hungry pantry. And a dragon, a little one.</p><p class="sig">Owner motivated. Terms friendly. A real gem. B.L.</p>'),
 'slip-gnarl': dict(kind='card', title="Bryan's slip", html='<p class="hd">LISTINGTON PROPERTIES &nbsp; LP-003</p><h3>Old Gnarl Treehouse</h3><p>Old Gnarl, at the end of Mossy Row</p><p>Owner: a wizard who moved away years ago.</p><p>Small complication: wasps. A dryad has views.</p><p class="sig">Owner motivated. Terms friendly. A real gem. B.L.</p>'),
 'slip-thimble': dict(kind='card', title="Bryan's slip", html='<p class="hd">LISTINGTON PROPERTIES &nbsp; LP-004</p><h3>Thimble Cottage</h3><p>9 Thimble Lane, between the cobbler and the chandler</p><p>Owner: a retired seamstress, moved to the country.</p><p>Small complication: the pantry is full of tea things.</p><p class="sig">Owner motivated. Terms friendly. A real gem. B.L.</p>'),
 'slip-galleon': dict(kind='card', title="Bryan's slip", html='<p class="hd">LISTINGTON PROPERTIES &nbsp; LP-005</p><h3>The Stranded Galleon</h3><p>Capstan Point, at the end of the Cliff Road</p><p>Owner: a retired sea captain. Free if you clear the crew.</p><p>Small complication: the parrots talk.</p><p class="sig">Owner motivated. Terms friendly. A real gem. B.L.</p>'),

 # Lantern House
 'plate': dict(kind='plate', title='The brass plate', html='<p>KEPT BY THE<br>THORNWHISTLE FAMILY.</p><p>NOT FOR SALE.</p>'),
 'log': dict(kind='book', title="The keeper's log", html='<p><b>Day 212.</b> The lamp burned all night. Birds on the rail again. Mrs. T says they are looking for something.</p><p><b>Day 219.</b> A visitor came at dusk with wings that smelled of lamp oil. Very polite. Asked to see the lamp room floor. We said no.</p><p><b>Day 220.</b> They came back.</p><p class="torn">The next pages are torn out.</p>'),
 'thornwhistle': dict(kind='letter', title='A letter from the Thornwhistles', html='<p>To whoever lit our lamp again,</p><p>The gull knows the way home, so we gave her this and let her choose. If you are reading it, the light is burning and Sir Pinchley let you pass. He never let the man in the big hat pass.</p><p>We are not coming back. Forty steps are a lot of steps for old knees, and the moths know our name now. The house should belong to people who answer when something knocks.</p><p>So it is yours. Feed the crabs on Fridays. Mind the kettle, it is always almost boiling.</p><p class="sig">With our thanks,<br>the Thornwhistles</p>'),

 # Thimble Cottage
 'hall-table': dict(kind='note', title='The hall table', html='<p>A pile of letters, none of them opened. Every one says the same thing on the front:</p><p class="hand">Mrs. Meredith Thimble<br>9 Thimble Lane<br>Baldur\'s Gate</p><p>On the wall above, a calendar. Every day is crossed out in neat red ink up to a Tuesday. After that, nothing.</p>'),

 # Teahouse
 'gran-note': dict(kind='note', title='A note pinned in the kitchen', html='<p class="hand">Back at the full moon.<br>Mind the pot.<br><b>Do not sell!</b></p><p class="sig">Gran</p>'),
 'gobbet-sign': dict(kind='sign', title='A sign on the pantry wall', html='<h3>GOBBET\'S MEALS</h3><p>He becomes what he eats.</p><p>The little door wants a KEY.</p><p>Be kind to him.</p><p class="sig">Gran</p>'),

 # Galleon
 'quill-unfinished': dict(kind='letter', title="On the captain's desk", html='<p>Dear Hollis,</p><p>The tide has turned and I will not be long. Back by midsummer. Keep the Gull ready, and see that the parrots get</p><p class="torn">The letter stops here. The ink has a blot.</p>'),
 'quill-tern': dict(kind='letter', title='A letter from Captain Quill', html='<p>To the crew who cleared my ship,</p><p>If this tern found you, the Gull has people aboard again, and I am glad of it. I am alive. I am on a small island with a boat that leaks more than it floats, and I will be home when I can mend her. That may be a long while.</p><p>Until then the Gull is yours. Keep her ready and keep her dry. Give the parrots their crackers. They will tell you they have been fed already. They lie.</p><p class="sig">Captain Hollis Quill</p>'),

 # Bryan
 'receipt': dict(kind='book', title="Bryan's receipt book", html='<p>1. Gull Stair. Outer rooms: swept. Inner: two pieces, guarded. Need hands.</p><p>2. Berth 12. Outer rooms: swept. Inner: two pieces, hungry pantry. Need hands.</p><p>3. End of Mossy Row. Outer rooms: swept. Inner: two pieces, wasps. Need hands.</p><p>4. 9 Thimble Lane. Outer rooms: swept. Inner: two pieces, spoons. Need hands.</p><p>5. Capstan Point. Outer rooms: swept. Inner: two pieces, hold flooded. Need hands.</p><p class="hand">Report: leave in the brick on Wobble Lane. Pay in moth coin. Do not look up.</p>'),

 # Wrap-up
 'crate-note': dict(kind='note', title='The scrap on the crate', html='<p class="hand">You have been in the paper.<br>Here is what the Lyceum would say if the Lyceum could agree.</p><p class="hand">Eat something. Read everything. Write back.</p>'),
}


def as_handout(key):
    """The paper as a companion handout box."""
    p = PAPERS[key]
    return '<div class="read"><b>' + p['title'] + '</b>' + p['html'] + '</div>'
