# Series and its ATCUD

**Status:** live, as of 2026-07, per `examples-source/redacted-2026-07.xml` lines 536 and 537

## What it is
The numbering stream a document type mints from (FT 26/46, FT 26/47, ...), plus the validation code the tax authority issued for that stream. Every document carries both.

## Why this shape
The state wants document numbering to be tamper-evident without trusting the issuer. So the file states the sequential twice: once in the document number, once as the tail of the ATCUD, whose head is the state-issued code. Line 536 reads `<InvoiceNo>FT 26/46</InvoiceNo>` and line 537 reads `<ATCUD>T6SZ44LS-46</ATCUD>`: two places, one fact, checkable by a machine that knows nothing about the business.

## Where it lives
On every document: lines 536 and 537 for the first invoice, through line 1631 (`<InvoiceNo>FT 26/64</InvoiceNo>`) for the last. The receipts run their own series in parallel, from line 1708.

## Connected to
Mints: [invoice](invoice.md), [receipt](receipt.md), [credit note](credit-note.md). Constrained by: the tax authority's series register, which lives outside the records; a card can only point at the fact that the code exists.

## If you change this
**Hits:** every future document in the stream, the ATCUD of each, and the continuity a reader checks a month against.
**Does not hit:** documents already issued. A series change never renumbers the past; if the past looks renumbered, you are looking at a different series, not a changed one. The wrong neighbour here is the validation code: it belongs to the state, and no edit on the business side touches it.

## Surfaces
Written once at series registration; read by every document mint, by the export, and by anyone reconciling numbering.

## See
`examples-source/redacted-2026-07.xml` lines 536 and 537.
