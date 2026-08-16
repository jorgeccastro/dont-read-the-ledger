#!/usr/bin/env python3
"""Gate a map against the contract in rules.md.

Standard library only. Offline. Read-only over the map and its source.

    python3 check_map.py <map-dir> <source-file>
    python3 check_map.py --self-test

Exit code 0 on PASS, 1 on FAIL. Every failure prints what was expected
and what was found, never "looks wrong".

What it enforces, and why each one is here:

  CATALOG    every card is reachable from catalog.md and no card is an
             orphan. A card the catalog does not point at does not exist
             for the reader the map was built for.
  SECTIONS   every noun card carries the seven contract sections, in
             order. The contract has no section where a tour, an audit,
             a diagnosis or a photocopy could live; enforcing the shape
             is what keeps them out.
  STATUS     every card states live, leftover or ghost, with a date.
  GHOST      a ghost card names the search that proved the absence. A
             claimed absence without a re-runnable search is an opinion.
  ANCHORS    every "line N" cited by a card is inside the source, and
             every excerpt quoted next to a line number appears verbatim
             at that line. This is the important one: a card that reads
             convincingly about a line that does not say that is a
             photocopy of a wish. Here it fails mechanically.
  WATERFALL  every card fills Hits and Does not hit, non-empty. A map
             that cannot say what a change touches is a glossary.
  CAP        a card stays within 40 lines (a movement card 45). Past
             that it is a photocopy, not a door.
  EFFECTS    the change index exists, its links resolve, and it walks
             backwards (names outside-in consumers).
  LINKS      every relative link in the map lands on a file.
"""

import pathlib
import re
import sys

NOUN_SECTIONS = ["What it is", "Why this shape", "Where it lives", "Connected to",
                 "If you change this", "Surfaces", "See"]
NOUN_CAP, MOVE_CAP = 40, 45
ANCHOR = re.compile(r"lines? (\d+)")
FWD = re.compile(r"line (\d+)[^`\n]{0,8}`([^`\n]{4,})`")
BWD = re.compile(r"`([^`\n]{4,})`[^`\n]{0,8}line (\d+)")
STATUS = re.compile(r"\*\*Status:\*\*\s*(live|leftover|ghost)\b.*?(as of|,)\s", re.I)


class Report:
    def __init__(self):
        self.fails = []

    def fail(self, check, expected, found):
        self.fails.append((check, expected, found))


def read_source(path):
    data = pathlib.Path(path).read_bytes()
    try:
        return data.decode("utf-8").splitlines()
    except UnicodeDecodeError:
        return data.decode("cp1252").splitlines()


def md_links(text):
    return [m.group(1) for m in re.finditer(r"\]\(([^)#][^)]*)\)", text) if not m.group(1).startswith("http")]


def check_card(path, text, src_lines, rep, cap, sections):
    name = path.name
    lines = text.splitlines()
    if len(lines) > cap:
        rep.fail("cap", f"{name} within {cap} lines", f"{len(lines)} lines")
    if sections is not None:
        found = [m.group(1) for m in re.finditer(r"^## (.+?)\s*$", text, re.M)]
        if found != sections:
            rep.fail("sections", f"{name}: {' / '.join(sections)}", " / ".join(found) or "none")
    m = STATUS.search(text)
    if not m:
        rep.fail("status", f"{name}: a Status line with live|leftover|ghost and a date", "not parseable")
    elif m.group(1).lower() == "ghost":
        if not re.search(r"grep|search|counted|returns", text, re.I):
            rep.fail("ghost", f"{name}: a named, re-runnable search proving the absence", "no search named")
    if "**Hits:**" not in text or "**Does not hit:**" not in text:
        rep.fail("waterfall", f"{name}: both Hits and Does not hit", "one or both missing")
    else:
        for label in ("Hits", "Does not hit"):
            body = re.search(r"\*\*" + label + r":\*\*\s*(\S.{5,})", text)
            if not body:
                rep.fail("waterfall", f"{name}: {label} carries a claim", "empty or too short")
    anchors = [int(a) for a in ANCHOR.findall(text)]
    if not anchors:
        rep.fail("anchors", f"{name}: at least one line anchor into the source", "none")
    for n in anchors:
        if not (1 <= n <= len(src_lines)):
            rep.fail("anchors", f"{name}: line {n} within 1..{len(src_lines)}", f"line {n}")
    # An excerpt claim binds a backticked span to a line number in the same
    # breath, in either order: "line N ... `excerpt`" or "`excerpt` ... line N".
    # A line number with candidates where none matches is a broken anchor.
    # A line number with no adjacent excerpt is bounds-checked only.
    claims = {}
    for m2 in FWD.finditer(text):
        claims.setdefault(int(m2.group(1)), []).append(m2.group(2))
    for m2 in BWD.finditer(text):
        claims.setdefault(int(m2.group(2)), []).append(m2.group(1))
    for n, excerpts in claims.items():
        excerpts = [e for e in excerpts if not e.startswith("grep") and not re.search(r"\.(xml|md)\b", e)]
        if not excerpts or not (1 <= n <= len(src_lines)):
            continue
        if not any(e in src_lines[n - 1] for e in excerpts):
            rep.fail("anchors", f"{name}: source line {n} to contain one of {excerpts!r}",
                     f"line {n} is {src_lines[n - 1].strip()[:50]!r}")


def check_links(base, rep):
    for md in sorted(base.rglob("*.md")):
        for link in md_links(md.read_text(encoding="utf-8")):
            if not (md.parent / link).resolve().exists():
                rep.fail("links", f"{md.relative_to(base)}: {link} to resolve", "missing file")


def main_check(map_dir, source):
    rep = Report()
    base = pathlib.Path(map_dir)
    src_lines = read_source(source)

    catalog = base / "catalog.md"
    if not catalog.exists():
        rep.fail("catalog", "catalog.md at the map root", "missing")
        return rep
    cat_text = catalog.read_text(encoding="utf-8")
    linked = {str((catalog.parent / l).resolve()) for l in md_links(cat_text)}

    cards = sorted((base / "cards").glob("*.md")) if (base / "cards").exists() else []
    if not cards:
        rep.fail("catalog", "at least one card under cards/", "none")
    for card in cards:
        if str(card.resolve()) not in linked:
            rep.fail("catalog", f"{card.name} reachable from catalog.md", "orphan")
        check_card(card, card.read_text(encoding="utf-8"), src_lines, rep, NOUN_CAP, NOUN_SECTIONS)

    for move in sorted((base / "movements").glob("*.md")) if (base / "movements").exists() else []:
        text = move.read_text(encoding="utf-8")
        check_card(move, text, src_lines, rep, MOVE_CAP, None)
        for token in ("**Input:**", "**Movement:**", "**Output:**"):
            if token not in text:
                rep.fail("sections", f"{move.name}: {token} stated", "missing")

    effects = base / "effects.md"
    if not effects.exists():
        rep.fail("effects", "effects.md at the map root", "missing")
    elif not re.search(r"backwards|outside", effects.read_text(encoding="utf-8"), re.I):
        rep.fail("effects", "a backwards walk naming outside-in consumers", "not found")

    check_links(base, rep)
    return rep


def self_test():
    """Negatives: each breaks one rule, each must be blocked on its own named check.
    Positive control: the shipped map must pass."""
    here = pathlib.Path(__file__).parent
    rep = main_check(here / "worked-map", here / "examples-source" / "redacted-2026-07.xml")
    ok = True
    if rep.fails:
        print("self-test FAIL: positive control (shipped map) did not pass:")
        for c, e, f in rep.fails:
            print(f"  [{c}] expected {e} / found {f}")
        ok = False
    else:
        print("ok  positive control      shipped map passes")
    src_lines = read_source(here / "examples-source" / "redacted-2026-07.xml")
    for fixture, expected_check in [("bad-anchor.md", "anchors"),
                                    ("no-wrong-neighbour.md", "waterfall"),
                                    ("photocopy.md", "cap"),
                                    ("ghost-no-search.md", "ghost")]:
        p = here / "tests" / "negative-cards" / fixture
        r = Report()
        check_card(p, p.read_text(encoding="utf-8"), src_lines, r, NOUN_CAP, None)
        hit = [c for c, _, _ in r.fails]
        if expected_check in hit:
            print(f"ok  {fixture:22} blocked on [{expected_check}]")
        else:
            print(f"FAIL {fixture:21} expected [{expected_check}], got {hit or 'PASS'}")
            ok = False
    return 0 if ok else 1


def main(argv):
    if "--self-test" in argv:
        return self_test()
    if len(argv) != 3:
        print(__doc__.strip())
        return 2
    rep = main_check(argv[1], argv[2])
    if not rep.fails:
        print("PASS: catalog reaches every card, every anchor resolves, every card carries its waterfall")
        return 0
    for check, expected, found in rep.fails:
        print(f"FAIL [{check}]")
        print(f"  expected: {expected}")
        print(f"  found   : {found}")
    print(f"\nFAIL: {len(rep.fails)} problem(s)")
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
