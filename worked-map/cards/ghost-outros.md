# OUTROS, a ghost product entry

**Status:** ghost, as of 2026-07. Both halves of the evidence: it is named at line 439 (`<ProductCode>OUTROS</ProductCode>`, master block lines 437 to 442), and the search that found no wiring is `grep -c '<ProductCode>OUTROS'` over the file, which returns exactly 1: the master record itself. Zero document lines reference it.

## What it is
A catch-all product entry ("others") that exists in the master files and sells nothing in this period. A name with no wiring behind it.

## Why this shape
It should not have this shape, and that is the finding of the walk, stated without judgement: an invoicing export normally carries only referenced products, so an unreferenced entry is exactly the kind of thing a new reader will trip over and waste an hour on.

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
