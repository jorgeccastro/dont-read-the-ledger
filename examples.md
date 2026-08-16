# A worked map, walked

The territory: the invoicing records of the Portuguese micro-business this cartographer was built in. One person, one ERP (TOConline), monthly filings. The supplied records: a real July 2026 production export, pseudonymized and shipped as `examples-source/redacted-2026-07.xml`. Structure, numbers, dates and line positions are untouched, so every anchor in the map can be checked against the file.

The full map the cartographer left behind is in `worked-map/`: a catalog, seven noun cards, one ghost card, one movement, one change index. This file does not repeat it. It walks it, the way a cold reader would, and shows what each step of the walk feels like when it works. Paths named below are repository paths, for when the map and source are handed to a session; they are not part of the project load.

## Walk one: "what is a receipt?"

Open `worked-map/catalog.md`. The row says: Receipt, also answers to RC, **is not a sale**, card at `cards/receipt.md`. One hop.

Open that one card. It says what the thing is (the record that settles invoices), where it lives (Payments section, block at line 1707 onward), what it hits if you touch it (the pending balance, the cash picture) and the wrong neighbour (the invoice document, which settlement never edits). Stop. Two files read, and the reader knows enough to work.

## Walk two: a change, "I need to fix an issued invoice"

Catalog, then `cards/invoice.md`. The card's first surprise is the load-bearing one: the edit verb does not exist in this territory. Then `worked-map/effects.md`, row "an issued invoice": open credit-note and settle, and nothing else. Three files, and the reader knows the legal paths (annul, or reverse) and the dead end they replace.

The change index also walks backwards: three consumers reach into these records from outside (the tax authority's monthly intake, the accountant's import, the operator's AI agent), and none of them is visible from inside the records. The index names them so a "safe" change gets checked against the readers it would break silently.

## Walk three: the ghost

The products section carries 22 codes. 21 are wired to document lines. One, `OUTROS`, exists only as a master record: named at line 439, referenced by nothing. The card at `worked-map/cards/ghost-outros.md` carries both halves of the evidence the method demands: where the name lives, and the search that found no wiring (`grep -c '<ProductCode>OUTROS'` returns exactly 1). A reader who maps it as live implements a world with one more product than the ledger sells. That is the exact failure the ghost universe exists to prevent, caught in a real file.

## What the walk teaches that the records alone do not

July's receipts settle invoices from earlier months (line 1731 settles FT 26/39; the month's own invoices start at FT 26/46). The Payments control totals look impossible next to the month's revenue until the compensation receipt is understood: RC 26/40 nets 27115.41 against 27115.41 to a gross of 0.00 (lines 1780, 1795, 1806), two documents cancelling with no cash. Each of these cost the map's author an hour once. With the map, they cost the next reader one card each.

## Honest notes on this example

- The map covers one month of one business. Universes were assigned on this file's evidence plus operator answers, both cited as such on the cards.
- The redaction that makes the source publishable replaces names, tax numbers, product and document identifiers, and free text; a collision or ghost living inside one of those is invisible in this copy.
- The catalog and cards are verified against the source mechanically by the gate in `check_map.py`: every excerpt quoted beside a line number is checked to appear at that line.
