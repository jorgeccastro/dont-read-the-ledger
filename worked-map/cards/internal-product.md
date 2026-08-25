# Internal product

**Status:** live, as of 2026-07, per `examples-source/redacted-2026-07.xml` line 311 (master record) and line 561 (used by an invoice line)

## What it is
The catalog entry an invoice line sells: a code, a description, a type. Every invoice line points at one; a receipt line does not, it points at the document being settled. It is the business's own name for the thing, not the client's name for it.

## Why this shape
Lines must be aggregable and taxable by kind, so free text alone is not allowed to carry a sale. The product record owns the description; the line at line 561 (`<ProductCode>Y0QCRGAUJU</ProductCode>`) points at the master block that starts the products section at line 311, and carries its tax treatment nearby (lines 572 and 573, `<TaxCode>NOR</TaxCode>`, `<TaxPercentage>23</TaxPercentage>`).

## Where it lives
Master records in the products section from line 311; usage inside each document's lines. July's file carries 22 product codes, 21 of them referenced by at least one line. The 22nd is [OUTROS, a ghost](ghost-outros.md).

## Connected to
Sold by: [invoice](invoice.md) lines. Ghost entry: [OUTROS](ghost-outros.md). Priced and taxed: on the line, not on the master record, which is why two sales of the same product can carry different prices.

## If you change this
**Hits:** future lines that select this product, and the tax treatment they inherit at selection time.
**Does not hit:** lines already issued, which froze their description, price and tax at mint. The wrong neighbour is the client's own code for the same thing: an external label that looks like a product code, arrives on client paperwork, and is matched by meaning rather than pasted in; a pasted external code quietly becomes a new internal product the business never chose.

## Surfaces
Written by the operator when the catalog grows; read at every line mint, by the export, and by an AI agent that must match or create a product before it can write a line.

## See
`examples-source/redacted-2026-07.xml` lines 311 to 316 for one complete product block.
