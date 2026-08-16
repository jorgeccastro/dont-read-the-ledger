# The closed month

**Status:** live, as of 2026-07, per `examples-source/redacted-2026-07.xml` lines 17 and 18

## What it is
The period as an object: a boundary with contents, not a date filter. This file IS one closed month: `<StartDate>2026-07-01</StartDate>` (line 17) to `<EndDate>2026-07-31</EndDate>` (line 18), 19 invoices (line 532), a period total (line 534, `<TotalCredit>11965.65</TotalCredit>`), and 17 receipts (line 1704).

## Why this shape
The tax authority receives invoicing monthly, so the month is the unit of account with the state. Once communicated, its contents are a matter of record; documents do not move in or out of it by editing. Corrections happen as new documents in new months.

## Where it lives
The file's header bounds it (lines 17 and 18); every document inside carries the period number (line 547, `<Period>7</Period>`).

## Connected to
Contains: [invoice](invoice.md), [receipt](receipt.md). Crossed by: settlements. A month's receipts routinely settle other months' invoices: line 1731 settles FT 26/39 and line 2258 settles FT 26/44, both issued before this file's first invoice, FT 26/46. Cash and revenue live on different calendars, and this is where a new reader sees it in the raw.

## If you change this
**Hits:** nothing retroactively, which is the point. Closing a month hits only what follows: the next export, the next communication, the numbering continuity a reader checks across files.
**Does not hit:** prior months' documents, even the unpaid ones. An old invoice getting settled today changes today's month, not the month it was issued in. The wrong neighbour is the issuing month a reader goes back to "fix".

## Surfaces
Produced by the ERP's export; consumed by the tax authority and the accountant; read by anyone reconciling a year.

## See
`examples-source/redacted-2026-07.xml` lines 17 and 18, and line 532.
