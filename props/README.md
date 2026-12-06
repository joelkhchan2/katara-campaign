# Props
- `standing/` holds props reused across sessions:
  - `Table-Kit.pdf` (from `generators/make_table_kit.py`, then `render_html_pdf.js`): dice card x2, turn cards x4, fold-over initiative tents, HP and slot trackers for each PC. Print on card stock.
  - `Sheet-Judy.pdf`, `Sheet-Dormir.pdf`, `Sheet-Chibi.pdf`, `Sheet-Sylvana.pdf`, `Sheet-Blank.pdf` (from `generators/make_fillable_sheets.py`): typed, fillable level 3 sheets. Every box is an editable form field. Values marked (check) are guesses to confirm with the player.
- `session-N/` holds props for a single session.
- `generators/` holds the PDF helper. See the `handout-pdf` skill.
- Art for this campaign (Clarence, Noelle, Santa, Santa's office, Dormir, Judy and more) lives in Joel's Drive, not in this repo.

## Session 3 print kit (`session-3/`)
- `Gate-and-Ledger.pdf` (one color page, built by `generators/make_gate_ledger.py`), `Wonder-Lead-Cards.pdf`: player handouts.
- `Starter-Character-Sheets.pdf` (Levi, print the one he picks plus the shared pages), `Judy-and-Dormir-Sheets.pdf`, `Blank-Character-Sheet.pdf` (Katara's pencil sheet, 3 pages, no rules text).
- `DM-Table-Card.pdf`: DM only (run order, house rules, five listings, creatures, initiative tracker).
- `Table-Props.pdf`: upgrade menu, home comfort rule, the parents' crate note (write their names in once Katara chooses them), tokens.
- `Listing-Kits.pdf`: OBSOLETE. Built for the old five listings (Skyglass Tower, Upside-Down House). Rebuild from the Crawl Guide before printing.
- `Crawl-Guide.pdf`: DM-only. The five reworked crawls, puzzle keys, Bryan and the wagon, timing.
- `Listing-Cards.pdf`: five real-estate flyers (hand out, photo boxes to fill).
- `Image-Prompts.txt`: ChatGPT prompts for every image in the session.
- Generators: `generators/make_starter_sheets.py`, `generators/make_table_props.py`. Run from the repo root with `python3 -I`, then render with `render_html_pdf.js ... --bg`.


## Session 3 print set (added)
- `Puzzle-Deck.pdf` (9 pages): three Word Locks, three Hidden Objects scenes, item cards, Who's Fibbing, Gobbet snack cards.
- `Bryan-Slips.pdf`: five index-card slips with the real pictures.
- `Found-Papers.pdf`: keeper's log, brass plate, six marks, Gran's notes, captain's letter, seed packet, shell, anvil mark, moth coins, receipt book.
- `Listing-Cards.pdf` now uses the real exteriors. Source art is in `props/session-3/illustrations/`; `assets/print` and `assets/web` are generated JPEG copies.
- Generators: `make_puzzle_deck.py`, `make_companion.py` (content in `props/generators/companion/`).

## Session 3 Claude Artifacts (private, owner-only until shared)
Sources in `props/session-3/artifacts/`, built by `props/generators/make_artifacts.py` and `make_companion.py`.
- Companion: https://claude.ai/artifact/PDZMz1Wt7PuB9PTND3EvaC
- Hidden Objects: https://claude.ai/artifact/HwUEy1ByJpzjMPUzJJsi9o
- Word Locks: https://claude.ai/artifact/GWVyx1fSig1Vt8uXR4YGnT
- Who's Fibbing: https://claude.ai/artifact/8sEEf6ak41dkFt6bi2K5MT
- Gobbet's Pantry (DM tracker): https://claude.ai/artifact/TSMgVAMM9fQhFUjeSkHVVT
- Feed Gobbet (players, short mode): https://claude.ai/artifact/SMhV1RkwfjUe134YC7Zqd6
- Wonder Map viewer: https://claude.ai/artifact/WRiFnatufNcXitTdbrc6W2
- Wonder Map Reveal (ten fogged pieces, tap to reveal; Session 3 button shows the two Session 3 pieces): https://claude.ai/artifact/KGVRDfo6NX1SmmcaQ5tVt7 (built by `props/generators/make_map_reveal.py`)
- Listington Properties (player-facing listing flip-through): https://claude.ai/artifact/RneykbzPqTyBB5gzPfFU6q (built by `props/generators/make_listings_artifact.py`)
- Hidden Objects, player version: https://claude.ai/artifact/TAiAUgJajDsgyizfnjZnBu
- Word Locks, player version: https://claude.ai/artifact/7fBHUHP7mxPRHot6iCEqNM
(Built by `props/generators/make_player_artifacts.py`.)
