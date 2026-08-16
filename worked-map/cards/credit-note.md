# Credit note

**Status:** live, as of 2026-07, per `examples-source/redacted-2026-07.xml` line 1791 (`<OriginatingON>NC 26/2</OriginatingON>`)

## What it is
The document that reverses an invoice, in whole or in part. It does not delete anything: the original invoice stays in the records, and the credit note stands beside it as the counter-claim.

## Why this shape
Immutable invoices need a legal way to be wrong. The credit note is that way: a new document, its own series and ATCUD, pointing back at what it reverses. History stays complete; the balance moves.

## Where it lives
July issued no credit note (searched: no `<InvoiceType>NC</InvoiceType>` in this file, and the invoice count at line 532 is all FT). The noun is live anyway, proven by consumption: receipt RC 26/40 consumes `NC 26/2` at line 1791, a credit note issued in an earlier period and still doing work in this one. A reader who concludes "this business has no credit notes" from one month's file has misread the period boundary, not the ledger.

## Connected to
Reverses: [invoice](invoice.md). Consumed by: [receipt](receipt.md), in the compensation movement (see [settle](../movements/settle.md)). Minted by: its own [series](series-and-atcud.md).

## If you change this
**Hits:** the client's pending balance and the settlement math of any receipt that consumes it.
**Does not hit:** the original invoice's content. The reversal is a second document, not an edit of the first; the wrong neighbour is the FT a reader expects to find modified.

## Surfaces
Written by the ERP on reversal; read by the accountant, the export of the period it was issued in, and any receipt that settles against it.

## See
`examples-source/redacted-2026-07.xml` lines 1790 to 1793, the reference block inside RC 26/40.
