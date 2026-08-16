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
Written by the ERP at mint and annulment; communicated to the tax authority (line 543, `<SourceBilling>P</SourceBilling>` marks the production billing source); read by the accountant, the export, and the agent that issues in batch.

## See
`examples-source/redacted-2026-07.xml` lines 536 to 549, the first invoice's head.
