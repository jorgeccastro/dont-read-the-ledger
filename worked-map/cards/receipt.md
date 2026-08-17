# Receipt

**Status:** live, as of 2026-07, per `examples-source/redacted-2026-07.xml` line 1708 (`<PaymentRefNo>RC 26/39</PaymentRefNo>`)

## What it is
The record that settles one or more invoices. It says money moved, or that two documents cancelled each other. It is not a sale; the sale is the invoice it points at.

## Why this shape
Portuguese filings track the debt and its settlement as separate documents, so a month's revenue and a month's cash are different questions with different answers. The records keep both askable.

## Where it lives
The Payments section of the export, one block per receipt: line 1707 onward for the first of July's 17 receipts. Type code at line 1712 (`<PaymentType>RG</PaymentType>`). Each receipt names what it settles in `SourceDocumentID` blocks (first at line 1730): line 1731 (`<OriginatingON>FT 26/39</OriginatingON>`).

## Connected to
Settles: [invoice](invoice.md), including invoices from earlier months (line 1731 settles FT 26/39, issued before this file's period). Can consume: [credit note](credit-note.md), in the compensation movement. Minted against: [series](series-and-atcud.md). Names: [client](client.md).

## If you change this
**Hits:** the invoice's pending balance; the month's cash picture; nothing about the sale itself.
**Does not hit:** the invoice document. Settling, annulling or reissuing a receipt never edits the FT it points at; a reader who goes looking for a changed invoice after a receipt operation is chasing the wrong neighbour.

## Surfaces
Written by the ERP when the operator settles; read by the accountant, by the monthly export, and by an AI agent that issues receipts in batch. The tax authority reads it inside the monthly file.

## See
`examples-source/redacted-2026-07.xml`, Payments section starting line 1703.
