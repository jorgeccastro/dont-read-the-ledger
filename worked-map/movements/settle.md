# Settle

**Status:** live, as of 2026-07, per `examples-source/redacted-2026-07.xml` line 1730

**Input:** an unpaid [invoice](../cards/invoice.md), optionally a [credit note](../cards/credit-note.md).
**Movement:** the ERP mints a [receipt](../cards/receipt.md) that names what it settles.
**Output:** the invoice's pending balance moves; every document involved stays untouched.

## Steps, cited

1. A receipt block opens in the Payments section (line 1707; RC 26/39 named at line 1708).
2. Inside it, one `SourceDocumentID` block per settled document: lines 1730 to 1735 name `FT 26/39` and carry the settled amount at line 1735 (`<CreditAmount>429.00</CreditAmount>`).
3. The receipt's own totals sum its settlement lines; the section's control totals (lines 1705 and 1706) sum the receipts that are not annulled. RC 26/48, annulled with 195.56, stays in the file and is counted by neither: 39010.06 is the sixteen live receipts, not the seventeen.

## The variant a new reader will not expect: compensation

RC 26/40 (line 1753) settles nothing with money. It sets a credit of 27115.41 against an invoice (line 1780, naming `FT 26/36` at line 1776) and a debit of the same amount against a credit note (line 1795, naming `NC 26/2` at line 1791), netting to `<GrossTotal>0.00</GrossTotal>` at line 1806. Two documents cancelled; no cash moved. The section's control totals still count both legs, which is why lines 1705 and 1706 look impossible next to the month's revenue until this card is open.

## Consumes / produces

Consumes: invoice, credit note. Produces: a receipt, and nothing else. It never produces a modified invoice.

## If you change this

**Hits:** the pending balance of the named documents, and the month's cash picture.
**Does not hit:** any document already in the file, including the ones being settled. The wrong neighbour is the invoice: settlement points at it and leaves it byte-for-byte alone.
