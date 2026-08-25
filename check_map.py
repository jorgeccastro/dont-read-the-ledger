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
  STATUS     every card states live, leftover or ghost, and puts a date
             immediately after "as of" on the Status line. "checked recently"
             and an unrelated date do not pass.
  GHOST      a ghost card carries a backticked search command with a
             non-option term found verbatim in the source. This ties the
             command to the territory; it does not run the command.
  ANCHORS    every "line N" cited by a card is inside the source, both
             ends of every "lines A to B" included. Every excerpt quoted
             on a card line that cites anchors must appear verbatim on
             one of the cited lines, each excerpt checked individually,
             so a true excerpt cannot shield a false one. An absence
             claim ("no `X` in this file") is checked the other way
             around. This is the important one: a card that reads
             convincingly about a line that does not say that is a
             photocopy of a wish. Here it fails mechanically.
  WATERFALL  every card fills Hits and Does not hit, non-empty. A map
             that cannot say what a change touches is a glossary.
  CAP        a card stays within 40 lines (a movement card 45). Past
             that it is a photocopy, not a door.
  EFFECTS    the change index exists, its links resolve, and it carries a
             backwards section with at least one linked bullet. Whether that
             bullet names a real outside-in consumer remains a reading check.
  LINKS      every relative link in the map lands on a file.
  LANGUAGE   no card, catalog or change index carries audit-register
             words or the few prescriptive forms a closed list can hold
             (should, recommend, finding, audit, defect, bug, todo,
             fixme, ought to, always, avoid, anomal-, "must be fixed").
             The list is deliberately narrow: in English, imperative
             prescription shares its words with honest description
             (never, must, wrong), so widening the list would block the
             map's own good prose. What the list cannot catch, reading
             catches; the gate only promises the register it names.
"""

import pathlib
import re
import shlex
import sys

NOUN_SECTIONS = ["What it is", "Why this shape", "Where it lives", "Connected to",
                 "If you change this", "Surfaces", "See"]
NOUN_CAP, MOVE_CAP = 40, 45
ANCHOR = re.compile(r"lines? (\d+)", re.I)
RANGE = re.compile(r"lines (\d+) (?:to|and) (\d+)", re.I)
EXCERPT = re.compile(r"`([^`\n]{4,})`")
STATUS = re.compile(r"\*\*Status:\*\*\s*(live|leftover|ghost)\b", re.I)
# The date must follow "as of" on the Status line. Backticked spans are stripped
# first, because the source filename on that line can carry an unrelated date.
STATUS_LINE = re.compile(r"^.*\*\*Status:\*\*.*$", re.M)
STATUS_DATE = re.compile(r"\bas of\s+\d{4}-\d{2}(?:-\d{2})?\b", re.I)


def status_is_dated(text):
    line = STATUS_LINE.search(text)
    return bool(line and STATUS_DATE.search(re.sub(r"`[^`\n]*`", "", line.group(0))))


SEARCH_TOOL = r"(?:grep|rg|xmllint|awk|sed|python3?|count\w*)"
GHOST_SEARCH = re.compile(r"`[^`\n]*\b" + SEARCH_TOOL + r"\b[^`\n]*`", re.I)
SEARCH_TOOL_NAME = re.compile(SEARCH_TOOL, re.I)


def ghost_searches_source(text, src_lines):
    source = "\n".join(src_lines)
    for match in GHOST_SEARCH.finditer(text):
        try:
            words = shlex.split(match.group(0)[1:-1])
        except ValueError:
            continue
        for index, word in enumerate(words):
            if SEARCH_TOOL_NAME.fullmatch(pathlib.PurePath(word).name):
                terms = words[index + 1:]
                if any(term and not term.startswith("-") and term in source
                       for term in terms):
                    return True
                break
    return False
# Closed list. Words the shipped map legitimately needs (wrong neighbour,
# a descriptive must, a quoted "fix") are deliberately not on it.
LANGUAGE = re.compile(
    r"\bshould\b|\brecommend\w*\b|\bfindings?\b|\baudit\w*\b|\bdefects?\b"
    r"|\bbugs?\b|\btodo\b|\bfixme\b|\bmust be (fixed|corrected|cleaned)\b"
    r"|\bneeds? (fixing|to be fixed|cleanup)\b"
    r"|\bought to\b|\balways\b|\bavoid\b|\banomal\w*\b", re.I)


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


def backwards_walk(text):
    """The reverse-walk section of a change index, or None. Its heading names the
    direction; what has to be inside it is one bullet per outside-in consumer,
    each pointing at the card that records it."""
    m = re.search(r"^#{2,} [^\n]*\b(backwards|outside)\b[^\n]*$", text, re.I | re.M)
    if not m:
        return None
    rest = text[m.end():]
    nxt = re.search(r"^#{2,} ", rest, re.M)
    return rest[:nxt.start()] if nxt else rest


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
    else:
        if not status_is_dated(text):
            rep.fail("status", f"{name}: 'as of YYYY-MM' or 'as of YYYY-MM-DD' on the Status line",
                     "no date immediately after 'as of' on the Status line")
        if m.group(1).lower() == "ghost" and not ghost_searches_source(text, src_lines):
            rep.fail("ghost", f"{name}: a backticked search with a source term",
                     "no search command contains a non-option term found in the source")
    for m_lang in LANGUAGE.finditer(text):
        rep.fail("language", f"{name}: no audit or prescription words",
                 f"{m_lang.group(0)!r} at offset {m_lang.start()}")
    if "**Hits:**" not in text or "**Does not hit:**" not in text:
        rep.fail("waterfall", f"{name}: both Hits and Does not hit", "one or both missing")
    else:
        for label in ("Hits", "Does not hit"):
            body = re.search(r"\*\*" + label + r":\*\*\s*(\S.{5,})", text)
            if not body:
                rep.fail("waterfall", f"{name}: {label} carries a claim", "empty or too short")
    anchors = [int(a) for a in ANCHOR.findall(text)]
    anchors += [int(m2.group(2)) for m2 in RANGE.finditer(text)]
    if not anchors:
        rep.fail("anchors", f"{name}: at least one line anchor into the source", "none")
    for n in anchors:
        if not (1 <= n <= len(src_lines)):
            rep.fail("anchors", f"{name}: line {n} within 1..{len(src_lines)}", f"line {n}")
    # An excerpt claim binds a backticked span to the anchors stated on the
    # same card line, however much prose sits between: the excerpt must
    # appear verbatim on one of the lines that card line cites ("line N",
    # or any line of "lines A to B" / "A and B"). Every excerpt is checked
    # individually, so a true excerpt cannot shield a false one. An excerpt
    # on a card line with no anchor is not bound (its line numbers, if any,
    # were bounds-checked above).
    for card_line in text.splitlines():
        spans = [(m2.start(), m2.end(), int(m2.group(1)), int(m2.group(2)))
                 for m2 in RANGE.finditer(card_line)]
        for m2 in ANCHOR.finditer(card_line):
            if not any(s <= m2.start() < e for s, e, _, _ in spans):
                spans.append((m2.start(), m2.end(), int(m2.group(1)), int(m2.group(1))))
        if not spans:
            continue
        cited = sorted({n for _, _, a, b in spans
                        for n in range(min(a, b), max(a, b) + 1)
                        if 1 <= n <= len(src_lines)})
        for m2 in EXCERPT.finditer(card_line):
            excerpt = m2.group(1)
            if excerpt.startswith("grep") or re.search(r"\.(xml|md)\b", excerpt):
                continue
            if re.search(r"\bno\s+$", card_line[:m2.start()]):
                # An absence claim ("no `X` in this file") is checked the
                # other way around: the excerpt must not exist in the source.
                if any(excerpt in line for line in src_lines):
                    rep.fail("anchors", f"{name}: {excerpt!r} absent from the source as claimed",
                             "it is present")
                continue
            if not cited:
                continue  # out-of-bounds anchors already reported above
            if not any(excerpt in src_lines[n - 1] for n in cited):
                shown = ", ".join(str(n) for n in cited[:6])
                rep.fail("anchors", f"{name}: a cited line ({shown}) to contain {excerpt!r}",
                         "none of the cited lines contains it")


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
    for m_lang in LANGUAGE.finditer(cat_text):
        rep.fail("language", "catalog.md: no audit-register words",
                 f"{m_lang.group(0)!r} at offset {m_lang.start()}")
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
    else:
        eff_text = effects.read_text(encoding="utf-8")
        section = backwards_walk(eff_text)
        if section is None:
            rep.fail("effects", "a backwards walk section naming outside-in consumers",
                     "no heading for it")
        else:
            bullets = re.findall(r"^\s*[-*] (.+)$", section, re.M)
            named = [b for b in bullets if md_links(b)]
            if not named:
                rep.fail("effects", "each outside-in consumer named, on the card that records it",
                         f"{len(bullets)} bullet(s), none pointing at a card")
        for m_lang in LANGUAGE.finditer(eff_text):
            rep.fail("language", "effects.md: no audit-register words",
                     f"{m_lang.group(0)!r} at offset {m_lang.start()}")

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
    for fixture, expected_check, sections in [
            ("bad-anchor.md", "anchors", None),
            ("far-anchor.md", "anchors", None),
            ("range-overflow.md", "anchors", None),
            ("shielded-excerpt.md", "anchors", None),
            ("absent-claim.md", "anchors", None),
            ("no-wrong-neighbour.md", "waterfall", None),
            ("photocopy.md", "cap", None),
            ("ghost-no-search.md", "ghost", None),
            ("ghost-search-denied.md", "ghost", None),
            ("prescriptive.md", "language", None),
            ("legit-language.md", None, None),
            ("no-status.md", "status", None),
            ("undated-status.md", "status", None),
            ("status-edit-date.md", "status", None),
            ("ghost-grep-version.md", "ghost", None),
            ("wrong-sections.md", "sections", NOUN_SECTIONS)]:
        p = here / "tests" / "negative-cards" / fixture
        r = Report()
        check_card(p, p.read_text(encoding="utf-8"), src_lines, r, NOUN_CAP, sections)
        hit = [c for c, _, _ in r.fails]
        if expected_check is None:  # negative control: must pass untouched
            if not hit:
                print(f"ok  {fixture:22} passes (negative control for the gate)")
            else:
                print(f"FAIL {fixture:21} expected PASS, got {hit}")
                ok = False
        elif hit == [expected_check] * len(hit) and hit:
            print(f"ok  {fixture:22} blocked on [{expected_check}] and nothing else")
        else:
            print(f"FAIL {fixture:21} expected only [{expected_check}], got {hit or 'PASS'}")
            ok = False
    # Map-level checks, armed on a deliberately broken mini-map: an orphan
    # card, a catalog link to a missing file, a change index with no
    # backwards walk. Exactly those three checks must fire, and no others.
    r = main_check(here / "tests" / "broken-map",
                   here / "examples-source" / "redacted-2026-07.xml")
    hit = sorted({c for c, _, _ in r.fails})
    if hit == ["catalog", "effects", "links"]:
        print("ok  broken-map             blocked on [catalog] [effects] [links], nothing else")
    else:
        print(f"FAIL broken-map            expected [catalog, effects, links], got {hit or 'PASS'}")
        ok = False
    # A map that is in order everywhere except that its walk backwards is a
    # heading with nothing under it. It carries the words the old check
    # grepped for, so it is the fixture that proves the words are no longer
    # enough. Exactly one check may fire.
    r = main_check(here / "tests" / "denied-map",
                   here / "examples-source" / "redacted-2026-07.xml")
    hit = sorted({c for c, _, _ in r.fails})
    if hit == ["effects"]:
        print("ok  denied-map             blocked on [effects] and nothing else")
    else:
        print(f"FAIL denied-map            expected [effects], got {hit or 'PASS'}")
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
