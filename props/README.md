# Props
- `standing/` holds props reused across sessions.
- `session-N/` holds props for a single session.
- `generators/` holds the PDF helper. See the `handout-pdf` skill.
- Art for this campaign (Clarence, Noelle, Santa, Santa's office, Dormir, Judy and more) lives in Joel's Drive, not in this repo.

## Session 3 print kit (`session-3/`)
- `Gate-and-Ledger.pdf`, `Wonder-Lead-Cards.pdf`: player handouts.
- `Starter-Character-Sheets.pdf` (Levi, print the one he picks plus the shared pages), `Judy-and-Dormir-Sheets.pdf`, `Blank-Character-Sheet.pdf` (Katara's pencil sheet, 3 pages, no rules text).
- `DM-Table-Card.pdf`: DM only (run order, house rules, five listings, creatures, initiative tracker).
- `Table-Props.pdf`: upgrade menu, home comfort rule, the parents' crate note (write their names in once Katara chooses them), tokens.
- `Listing-Kits.pdf`: OBSOLETE. Built for the old five listings (Skyglass Tower, Upside-Down House). Rebuild from the Crawl Guide before printing.
- `Crawl-Guide.pdf`: DM-only. The five reworked crawls, puzzle keys, Bryan and the wagon, timing.
- `Listing-Cards.pdf`: five real-estate flyers (hand out, photo boxes to fill).
- `Image-Prompts.txt`: ChatGPT prompts for every image in the session.
- Generators: `generators/make_starter_sheets.py`, `generators/make_table_props.py`. Run from the repo root with `python3 -I`, then render with `render_html_pdf.js ... --bg`.
