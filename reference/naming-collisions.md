# Naming collisions in Portuguese invoicing records

Fatura is not always Fatura. In this territory the collisions are old, legally loaded, and they bite the new reader first. Write them in the catalog once; the detail lives here.

## Document types that sound alike and are not

- **Fatura (FT) is not Fatura-Recibo (FR).** An FT states a debt; the client owes. An FR states a debt and its payment in one document. A territory can have an FR series with zero documents in it: that is a ghost series, not a bug.
- **Recibo (RC) is not a sale.** It is the payment record that settles an invoice. A month can legitimately have more receipts than invoices, or fewer. Summing receipts to "revenue" is the classic wrong turn.
- **Nota de Crédito (NC) reverses, it does not delete.** The original invoice stays in the records forever. A reader who expects corrected invoices to disappear will think the export is wrong.
- **Anulado (status A) is not deleted either.** An annulled document remains in the export with its lines and totals, carrying status, date, user and reason. Absence of an annulled document would itself be an anomaly.

## Numbers that state one fact twice

- **The ATCUD tail and the document number tail are the same number.** Portaria 195/2020 defines the ATCUD as the series validation code plus the document's sequential, and the sequential is the digits after the slash in the document number. Two places, one fact. They are not two independent counters, and treating them as such produces phantom discrepancies.
- **A série (series) is not the series validation code.** The series is the business's numbering stream (FT 26/...). The validation code is the string the tax authority issued for that series, the head of the ATCUD. One is chosen by the business, the other is assigned.

## Values that look like data quality problems and are legitimate

- **"Desconhecido"** in fields like `AccountID` is a schema-sanctioned marker meaning unknown, not a hole somebody forgot to fill.
- **A zero-total receipt** can be a compensation: it settles an invoice against a credit note, netting to zero. The large debit and credit inside it are real and equal.

## Parties

- **The same trader with two tax numbers is two records.** Marketplace sellers with multi-country VAT registrations appear once per tax number. Deduplicating them by name corrupts the ledger; the tax number is the identity key, per country.
- **Cliente (customer record) is not the human you email.** The record is the fiscal entity; contacts change, the tax number does not.

## Periods

- **The closed month is an object, not a date range.** In Portugal the month's invoicing is communicated to the tax authority (monthly SAF-T submission or equivalent). After that, the month is a thing with a boundary; documents do not move in or out of it by editing.
