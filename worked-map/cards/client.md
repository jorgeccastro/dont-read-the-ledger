# Client

**Status:** live, as of 2026-07, per `examples-source/redacted-2026-07.xml` line 32 (master record) and line 558 (used by an invoice)

## What it is
The fiscal entity the business sells to. A tax number with a name attached, not the human you email. Contacts change; the tax number does not.

## Why this shape
Every document must name a fiscally identified party, so the client exists once as a master record and every invoice and receipt points at it by internal id. The identity key is the tax number: line 32 (`<CustomerTaxID>528263056</CustomerTaxID>`).

## Where it lives
Master records at the top of the export, one block per client from line 29. Documents reference the internal id: line 558 (`<CustomerID>22</CustomerID>`) inside FT 26/46. July's file carries 14 client records, all referenced by at least one document (counted: every `CustomerID` value appears in both the master section and a document).

## Connected to
Named by: [invoice](invoice.md), [receipt](receipt.md). Billed through: [series](series-and-atcud.md), indirectly, via the documents.

## If you change this
**Hits:** future documents minted for this client, and nothing else.
**Does not hit:** documents already issued. The name and address on an issued invoice are frozen at issue time; correcting a client record does not rewrite history, and a reader who expects old invoices to show the new name is chasing the wrong neighbour. Operator-attributed note: the same real-world trader can hold tax registrations in more than one country; each tax number is its own client record, and merging them by name corrupts the ledger.

## Surfaces
Written by the operator at onboarding and on corrections; read by every document mint, by the accountant, and by an AI agent that must match "the client" to a record before touching anything.

## See
`examples-source/redacted-2026-07.xml` lines 29 to 49, the first client block.
