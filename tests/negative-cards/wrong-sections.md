# Wrong sections

**Status:** live, as of 2026-07, per line 17 (`<StartDate>2026-07-01</StartDate>`)

## What it is
A card with the right ingredients in the wrong order: the walk below trades places with the wiring, so a reader who navigates by section position lands on the wrong content.

## Why this shape
The contract fixes the section order so every card reads the same way.

## Connected to
Nothing; this is a fixture.

## Where it lives
Line 17 of the source, nominally.

## If you change this
**Hits:** the section order the contract fixes.
**Does not hit:** the section names, which are all present and all misplaced.

## Surfaces
The self-test only.

## See
`examples-source/redacted-2026-07.xml` line 17.
