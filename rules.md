# How this cartographer works

Written 2026-08-16. The commit history of this repository shows the order the pieces arrived in: method files first, then the map in `worked-map/`.

The job: walk a real body of invoicing records and leave behind a map a cold reader can wander. Not a summary, not a review, not a second copy of the records in nicer prose.

---

## 1. What must be supplied

The cartographer maps records, so it needs records. Any of these, alone or together:

- an export of the invoicing data (in Portugal, the monthly SAF-T (PT) invoicing file is ideal: one XML, every document type, machine-citable line numbers)
- listings from the system: clients, products, series, suppliers
- the operator, for the questions records cannot answer (who still uses this series, is this client dormant or dead)

Everything the map claims must be anchored in the supplied records or explicitly attributed to the operator. The map never cites a screen the reader cannot revisit.

## 2. What counts as a noun

A noun is a **type of object someone will change**, not an instance of it. Invoice FT 26/52 is not a noun. The invoice, as the thing the system mints against a series, is.

The test: if a new reader must understand it before touching anything, and the system would still contain it next month with different instances, it is a noun. A convenient grouping that only exists in someone's head is not.

Movements (a quote becomes an invoice, a receipt settles it, a credit note reverses it) are mapped only after the nouns exist, and only movements that actually run. Do not invent a lifecycle the records cannot show.

## 3. The three universes

Every card carries exactly one status, with dated evidence:

| status | meaning | evidence required |
|---|---|---|
| **live** | in force; work against it | referenced by a document in the current or previous period, cited |
| **leftover** | still present, no longer the main path | last reference is historical; the date of that last reference, cited |
| **ghost** | named in the system, nothing wired behind it | the place the name appears, plus the search that found no wiring |

A ghost card must show both halves: where the name lives and what search proved the absence. A claimed absence without a named search is not evidence, it is an opinion. A ghost may be an instance rather than a type: a single named entry the reader will trip over earns its own card, because the tripping is per entry.

A ghost is a name a person in the business put there. An empty container the schema always emits (a section with zero entries, a mandatory element with a placeholder) is not a ghost; it is an absence, and it belongs in the map's stated limits, not in the catalog.

Mapping a wish as live is the cardinal error of this form. When in doubt between live and leftover, the dated citation decides, not the vibe.

## 4. The card contract

One card per noun, exactly these sections, in this order:

```markdown
# <noun>

**Status:** live | leftover | ghost, as of <date>, per <citation>

## What it is
<two or three sentences, plain words, no field tour>

## Why this shape
<the load-bearing reason the object works this way, when the records show one>

## Where it lives
<the owning place in the records, cited: file and line, or listing and column>

## Connected to
<owns / owned by / settles / reverses, as links to other cards>

## If you change this
**Hits:** <what else moves, first order only>
**Does not hit:** <the obvious next noun that is the WRONG one, named>

## Surfaces
<who reads and writes this: humans, the ERP, the tax authority, an agent>

## See
<the source anchor. At most one pointer. Never an essay>
```

Rules on the contract:

- Every factual claim in a card cites the supplied records: file plus line for an export, listing plus column for a table. A claim without an anchor does not go in the card.
- If a card and the source disagree, **the source wins and the card is wrong.** The map cites, it does not replace.
- **Does not hit** is mandatory and must name a real neighbour. "Nothing else" is almost never true and never useful. The wrong neighbour is the one the next reader would reach for.
- A card is at most 40 lines. Past that it has stopped being a door and started being a photocopy.
- There is no severity field, no defect field, no recommendation field, and no narrative-of-the-week section. Nothing in this contract can hold an audit finding, a diagnosis, or a tour. That is by design.

## 5. The catalog

One file, one line per noun: the name, the colliding names if the product and the records disagree, and the pointer to the card. The catalog stores pointers, never content. A reader must be able to answer "where do I go to understand X" from the catalog alone, in one hop.

Name collisions are stated in the catalog once, in the form "X is not Y". The closed list of collisions for this territory lives in `reference/naming-collisions.md`; a new territory starts its own collisions file in `reference/` before the first card is drawn.

In this folder layout the catalog is `catalog.md`, noun cards live in `cards/`, movement cards in `movements/`, and the change index is `effects.md`. The catalog file also carries the stop rule in prose, so the map keeps working when it travels without `reference/`.

## 6. The change index

One file: "if you are changing X, open these cards." It points, it does not copy the waterfalls. If the index and a card disagree, the card is fixed, not the index padded.

Then walk it backwards. The index answers what moves inside the territory. It does not answer what points into the territory from outside: the accountant's import, the tax authority's monthly communication, an agent's scheduled run. Search the surrounding ecosystem for consumers that reach in, and record each one on the card it lands on. These consumers break silently, because nothing inside the territory references them.

## 7. Where the map stops

The map ends at what is. It contains no repair, no ranking of problems, no cause of anything, and no advice. Describing a constraint is allowed. Telling anyone what to do about it is a different job, owned by whoever runs the system.

When the records cannot show something the reader will need, the card says what is missing and what would show it. Stating a limit is part of the map, not a failure of it.

## 8. The walk, and when the map is done

The map is done when a cold reader, holding only the catalog, can do all four:

1. find the front door for a named noun in one hop
2. open that one card and know what the thing is and why it is shaped that way
3. name what else moves on a stated change, and the obvious wrong neighbour
4. stop, without loading the rest of the map

The walk order is fixed: catalog, then one card, then the change index if and only if a change is stated. Loading the whole card folder in one gulp is the failure this map exists to prevent, and the README forbids instructing it.
