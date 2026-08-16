# OUTROS, a ghost product entry

**Status:** ghost, as of 2026-07. Both halves of the evidence: it is named at line 439 (`<ProductCode>OUTROS</ProductCode>`, master block lines 437 to 442), and the search that found no wiring is `grep -c '<ProductCode>OUTROS'` over the file, which returns exactly 1: the master record itself. Zero document lines reference it.

## What it is
A catch-all product entry ("others") that exists in the master files and sells nothing in this period. A name with no wiring behind it.

## Why this shape
The records do not show why this entry exists; they show that it is unreferenced. An invoicing export normally carries only referenced products, so an unreferenced master entry is the shape a new reader trips over and loses an hour to. The entry is real, the wiring is not, and the card says which is which.

## Where it lives
Lines 437 to 442, and nowhere else in the file.

## Connected to
Nominally a sibling of every entry on [internal product](internal-product.md). Actually connected to nothing in this period.

## If you change this
**Hits:** nothing that this file can show.
**Does not hit:** any document, any total, any balance. The wrong neighbour is the assumption itself: a reader who maps OUTROS as live, because master files "only carry what is used", implements a world with one more product than the ledger sells.

## Surfaces
None visible in this period. Whether the operator's screens still offer it at line entry is a question for the operator, and the card says so rather than guessing.

## See
`examples-source/redacted-2026-07.xml` lines 437 to 442.
