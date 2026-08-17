# A worked map, walked

The territory: the invoicing records of the Portuguese micro-business this cartographer was built in. One person, one ERP (TOConline), monthly filings. The supplied records: a real July 2026 production export, pseudonymized and shipped as `examples-source/redacted-2026-07.xml`. Structure, numbers, dates and line positions are untouched, so every anchor in the map can be checked against the file.

The full map the cartographer left behind is in `worked-map/`: a catalog, seven noun cards, one ghost card, one movement, one change index. This file shows the catalog and one card, then walks the map the way a cold reader would and shows what each step of the walk feels like when it works. Paths named below are repository paths, for when the map and source are handed to a session; they are not part of the project load.

## The catalog, shown

The front door, copied from `worked-map/catalog.md`. Card paths carry the `worked-map/` prefix here so they resolve from the repository root; inside the catalog they are relative.

| noun | also answers to | is not | card |
|---|---|---|---|
| Client | customer record | the person you email; the same trader under another tax number | [cards/client.md](worked-map/cards/client.md) |
| Series and its ATCUD | série | two independent counters (the two tails are one number) | [cards/series-and-atcud.md](worked-map/cards/series-and-atcud.md) |
| Invoice | FT, annulled (status A) | Fatura-Recibo; something editable; annulled is not deleted | [cards/invoice.md](worked-map/cards/invoice.md) |
| Receipt | RC | a sale | [cards/receipt.md](worked-map/cards/receipt.md) |
| Credit note | NC | a deletion | [cards/credit-note.md](worked-map/cards/credit-note.md) |
| Internal product | catalog entry | the client's own code for the thing | [cards/internal-product.md](worked-map/cards/internal-product.md) |
| The closed month | the communicated period | a date filter | [cards/closed-month.md](worked-map/cards/closed-month.md) |
| OUTROS | a ghost product entry | a live product | [cards/ghost-outros.md](worked-map/cards/ghost-outros.md) |

## One card, shown

`worked-map/cards/invoice.md`, verbatim, as an instance of the contract in `rules.md` §4:

```markdown
# Invoice

**Status:** live, as of 2026-07, per `examples-source/redacted-2026-07.xml` line 536

## What it is
The document that states a debt: this client owes this amount for these lines. The month's 19 invoices run from line 536 (`FT 26/46`) to line 1631 (`FT 26/64`). It is a claim, not a payment; the payment is the receipt's job.

## Why this shape
An invoice is legally immutable once issued. There is no edit verb anywhere in this territory: a wrong invoice is annulled and a new one issued, or reversed by a credit note. The records show the annulment path in full at lines 538 to 544: status `A` (line 539), a dated status change (line 540), a reason (line 541), the user (line 542). The annulled document keeps its lines and totals and stays in the file forever.

## Where it lives
The SalesInvoices section: count at line 532 (`<NumberOfEntries>19</NumberOfEntries>`), period total at line 534, each document a block with its `Period` (line 547), date (line 548) and type (line 549, `<InvoiceType>FT</InvoiceType>`).

## Connected to
Minted by: [series](series-and-atcud.md). Names: [client](client.md). Carries lines of: [internal product](internal-product.md), first at line 561. Settled by: [receipt](receipt.md). Reversed by: [credit note](credit-note.md).

## If you change this
**Hits:** nothing, because "change" does not exist here. The real verbs are annul (which hits the month's live totals and the client's pending balance, and leaves the document in place) and reverse via credit note (which hits the balance and leaves the original untouched).
**Does not hit:** the document itself, ever. The wrong neighbour is the edit button a reader arrives expecting; the sooner the map says it does not exist, the fewer broken assumptions downstream.

## Surfaces
Written by the ERP at mint and annulment; read by the accountant, the export, the agent that issues in batch, and the tax authority through the monthly filing.

## See
`examples-source/redacted-2026-07.xml` lines 536 to 549, the first invoice's head.
```

## Walk one: "what is a receipt?"

Open `worked-map/catalog.md`. The row says: Receipt, also answers to RC, **is not a sale**, and points at its card, `worked-map/cards/receipt.md`. One hop.

Open that one card. It says what the thing is (the record that settles invoices), where it lives (Payments section, block at line 1707 onward), what it hits if you touch it (the pending balance, the cash picture) and the wrong neighbour (the invoice document, which settlement never edits). Stop. Two files read, and the reader knows enough to work.

## Walk two: a change, "I need to fix an issued invoice"

Catalog, then `worked-map/cards/invoice.md`. The card's first surprise is the load-bearing one: the edit verb does not exist in this territory. Then `worked-map/effects.md`, row "an issued invoice": open credit-note and settle, and nothing else. Three files, and the reader knows the legal paths (annul, or reverse) and the dead end they replace.

The change index also walks backwards: three consumers reach into these records from outside (the tax authority's monthly intake, the accountant's import, the operator's AI agent), and none of them is visible from inside the records. The index names them so a "safe" change gets checked against the readers it would break silently.

## Walk three: the ghost

The products section carries 22 codes. 21 are wired to document lines. One, `OUTROS`, exists only as a master record: named at line 439, referenced by nothing. The card at `worked-map/cards/ghost-outros.md` carries both halves of the evidence the method demands: where the name lives, and the search that found no wiring (`grep -c '<ProductCode>OUTROS'` returns exactly 1). A reader who maps it as live implements a world with one more product than the ledger sells. That is the exact failure the ghost universe exists to prevent, caught in a real file.

## What the walk teaches that the records alone do not

July's receipts settle invoices from earlier months (line 1731 settles FT 26/39; the month's own invoices start at FT 26/46). The Payments control totals look impossible next to the month's revenue until the compensation receipt is understood: RC 26/40 nets 27115.41 against 27115.41 to a gross of 0.00 (lines 1780, 1795, 1806), two documents cancelling with no cash. Each of these cost the map's author an hour once. With the map, they cost the next reader one card each.

## Honest notes on this example

- The map covers one month of one business. Universes were assigned on this file's evidence plus operator answers, both cited as such on the cards.
- The redaction that makes the source publishable replaces names, tax numbers, product and document identifiers, and free text; a collision or ghost living inside one of those is invisible in this copy.
- The catalog and cards are verified against the source mechanically by the gate in `check_map.py`: every excerpt quoted on a card line that cites line numbers is checked to appear verbatim on one of the cited lines, each excerpt on its own, and both ends of every cited range are bounds-checked. Absence claims are checked the other way around.
