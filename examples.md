# A worked map, of this folder's own territory

The territory: the invoicing records of the Portuguese micro-business this cartographer was built in. One person, one ERP (TOConline), monthly filings to the tax authority. The supplied records: a real July 2026 production export, pseudonymized and shipped in this repo as `examples-source/redacted-2026-07.xml` (party names, tax numbers, addresses and free text replaced; structure, numbers, dates and line positions untouched, so every anchor below can be checked against the file).

This is one worked map, kept smaller than `rules.md` on purpose. It shows the catalog, two finished cards, and the shape of the rest. It does not show every card, because a map example that eats the tree would be arguing against itself.

## The catalog

| noun | also answers to | card | status |
|---|---|---|---|
| Client | customer record, "the fiscal entity, not the person you email" | below | live |
| Series and its ATCUD | série; "the two tails are one number" | below | live |
| Invoice | FT; is not Fatura-Recibo | stub | live |
| Receipt | RC; "a payment, not a sale" | below | live |
| Credit note | NC; "reverses, does not delete" | stub | live |
| Internal product | the thing a line sells; is not the client's own code for it | stub | live |
| The closed month | the communicated period; "an object, not a date range" | stub | live |

Stub means the noun is inventoried and its card is not yet drawn. A stub in the catalog is honest; a card invented without its evidence would not be.

## Card: Receipt

**Status:** live, as of 2026-07, per `examples-source/redacted-2026-07.xml` line 1708 (`<PaymentRefNo>RC 26/39</PaymentRefNo>`)

### What it is
The record that settles one or more invoices. It says money moved, or that two documents cancelled each other. It is not a sale; the sale is the invoice it points at.

### Why this shape
Portuguese filings track the debt and its settlement as separate documents, so a month's revenue and a month's cash are different questions with different answers. The records keep both askable.

### Where it lives
The Payments section of the export, one block per receipt: line 1708 onward for the first of July's 17 receipts. Type code at line 1712 (`<PaymentType>RG</PaymentType>`).

### Connected to
Settles: Invoice. Can consume: Credit note (see the compensation case below). Minted against: Series and its ATCUD. Names: Client.

### If you change this
**Hits:** the invoice's pending balance; the month's cash picture; nothing about the sale itself.
**Does not hit:** the invoice document. Settling, annulling or reissuing a receipt never edits the FT it points at; a reader who goes looking for a changed invoice after a receipt operation is chasing the wrong neighbour.

### Surfaces
Written by the ERP when the operator settles; read by the accountant, by the monthly export, and by an AI agent that issues receipts in batch. The tax authority reads it inside the monthly file.

### See
`examples-source/redacted-2026-07.xml`, Payments section starting line 1705.

## Card: Series and its ATCUD

**Status:** live, as of 2026-07, per `examples-source/redacted-2026-07.xml` lines 536 and 537

### What it is
The numbering stream a document type mints from (FT 26/46, FT 26/47, ...), plus the validation code the tax authority issued for that stream. Every document carries both.

### Why this shape
The state wants document numbering to be tamper-evident without trusting the issuer. So the file states the sequential twice: once in the document number, once as the tail of the ATCUD, whose head is the state-issued code. Line 536 reads `<InvoiceNo>FT 26/46</InvoiceNo>` and line 537 reads `<ATCUD>T6SZ44LS-46</ATCUD>`: two places, one fact, checkable by a machine that knows nothing about the business.

### Where it lives
On every document: lines 536 and 537 for the first invoice, through line 1631 (`<InvoiceNo>FT 26/64</InvoiceNo>`) for the last. The receipts run their own series in parallel, from line 1708.

### Connected to
Mints: Invoice, Receipt, Credit note. Constrained by: the tax authority's series register (outside the records; a card can only point at the fact that the code exists).

### If you change this
**Hits:** every future document in the stream, the ATCUD of each, and the continuity a reader checks a month against.
**Does not hit:** documents already issued. A series change never renumbers the past; if the past looks renumbered, you are looking at a different series, not a changed one. The wrong neighbour here is the validation code: it belongs to the state, and no edit on the business side touches it.

### Surfaces
Written once at series registration; read by every document mint, by the export, and by anyone reconciling numbering.

### See
`examples-source/redacted-2026-07.xml` lines 536 and 537.

## One movement, shown briefly: compensation

July contains a receipt whose gross total is zero: RC 26/40, line 1753, with a credit of 27115.41 against an invoice (line 1780) and a debit of the same amount against a credit note (line 1795), netting to `<GrossTotal>0.00</GrossTotal>` at line 1806. Nothing was paid; two documents cancelled. A reader who trusts headline totals would call lines 1705 and 1706 impossible; the movement card for settle-by-compensation is what spares the next reader that hour. The two amounts inside it are real, equal, and cited.

## What the rest of the map looks like

Each stub in the catalog becomes a card under the same contract. The change index then lists, for each noun, which cards a change opens. The walk stays the same regardless of map size: catalog, one card, stop.
