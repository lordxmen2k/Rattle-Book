#!/usr/bin/env python3
"""
The manuscript gate for the whole book.

  * thirty chapters, each passing its own checks;
  * every source in the ledger cited at least once, and nothing cited that is
    not in the ledger;
  * every listing in the manifest used at least once;
  * no dangling cross-reference: every \ref has a \label somewhere;
  * Appendix B holds the solutions for all thirty chapters;
  * the word budget, the counts the cover states, the credits and the hygiene
    rules.

Usage: python3 build/check_manuscript.py [--quiet]
Exit status is non-zero if any check fails.
"""
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import gate_lib

ROOT = gate_lib.ROOT
SRC = gate_lib.SRC
CH = gate_lib.CH

BANNED_BOOK = ["quantum mechanics", "one-person company", "auditable",
               "the bounded loop", "quantum-bound attestation",
               "verifiability gap", "this series", "companion volume",
               "previous book"]

CREDITS = ["Sujay Jayakar", "Ben Driscoll", "Rohan Yadav", "Anthropic"]

results = []


def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))
    print("[%s] %s%s" % ("ok" if ok else "FAIL", name,
                         ("  " + detail) if detail else ""))
    return bool(ok)


def main(quiet=False):
    rows = gate_lib.load_ledger()
    listings = gate_lib.load_listings()
    titles = gate_lib.ledger_titles(rows)

    files = sorted(CH.glob("ch*.tex"))
    names = [f.name for f in files]
    check("30 chapter files exist",
          len(files) == 30 and all(("ch%02d.tex" % i) in names for i in range(1, 31)),
          "%d found" % len(files))

    total = 0
    per_chapter = {}
    cited = set()
    shape_fail = []
    used_listings = set()
    for i in range(1, 31):
        res = gate_lib.check_chapter(i, rows, quiet=True, listings=listings)
        bad = [r[0] for r in res if not r[1]]
        if bad:
            shape_fail.append("ch%02d: %s" % (i, "; ".join(bad)))
        t = CH / ("ch%02d.tex" % i)
        if t.exists():
            txt = t.read_text(encoding="utf-8")
            w = gate_lib.word_count(txt)
            per_chapter[i] = w
            total += w
            for title, _d in gate_lib.cites(txt):
                nt = gate_lib.norm_title(title)
                for lt in titles:
                    if nt and nt in lt:
                        cited.add(lt)
            used_listings |= set(gate_lib.LISTING_RE.findall(txt))
    check("every chapter passes its own checks", not shape_fail,
          " | ".join(shape_fail[:4]))

    check("total prose words >= %d" % gate_lib.TOTAL_MIN,
          total >= gate_lib.TOTAL_MIN, "%d words" % total)
    print("      per chapter: " + " ".join("%d:%d" % (k, v)
                                            for k, v in sorted(per_chapter.items())))

    uncited = [t for t in titles if t not in cited]
    check("every ledger source is cited at least once", not uncited,
          "%d distinct cited; uncited: %s" % (len(cited), ", ".join(uncited[:6])))

    unused = [l["key"] for l in listings if l["key"] not in used_listings]
    check("every listing in the manifest is used at least once", not unused,
          ", ".join(unused[:6]))

    # cross references
    all_tex = list(SRC.glob("*.tex")) + files + list((SRC / "parts").glob("*.tex")) \
        + list((SRC / "appendices").glob("*.tex")) + list((SRC / "solutions").glob("*.tex"))
    labels = set()
    refs = []
    for f in all_tex:
        if f.name.startswith("_test"):
            continue
        t = f.read_text(encoding="utf-8", errors="ignore")
        labels |= set(re.findall(r"\\label\{([^}]*)\}", t))
        for r in re.findall(r"\\ref\{([^}]*)\}", t):
            if not r.startswith("#"):
                refs.append((f.name, r))
    dangling = sorted({"%s -> %s" % (n, r) for n, r in refs if r not in labels})
    check("no dangling cross-reference", not dangling, "; ".join(dangling[:6]))

    b = (SRC / "appendices" / "b.tex").read_text(encoding="utf-8")
    missing = [i for i in range(1, 31)
               if not re.search(r"\\putsolutions\{ch%02d\}\{" % i, b)]
    check("Appendix B inputs the solutions of all thirty chapters", not missing,
          "missing: " + ", ".join("ch%02d" % i for i in missing))

    bad = []
    for f in all_tex:
        if f.name.startswith("_test"):
            continue
        low = f.read_text(encoding="utf-8", errors="ignore").lower()
        for p in BANNED_BOOK:
            if p in low:
                bad.append("%s: %s" % (f.name, p))
    check("the book does not refer to another book of this author", not bad,
          "; ".join(bad[:4]))

    chars = []
    for f in all_tex:
        if f.name.startswith("_test"):
            continue
        t = f.read_text(encoding="utf-8", errors="ignore")
        for ch in t:
            if ord(ch) < 32 and ch not in "\n\t":
                chars.append("%s: U+%04X" % (f.name, ord(ch)))
                break
    check("no control characters in the source", not chars, "; ".join(chars[:4]))

    # the credits the owners asked for
    fm = (SRC / "frontmatter.tex").read_text(encoding="utf-8")
    absent = [c for c in CREDITS if c not in fm]
    check("the credits name the language's creators, Anthropic PBC and the repository",
          not absent, "missing: " + ", ".join(absent))

    # the DOI is the one assigned to this book
    ident = (SRC / "identity.tex").read_text(encoding="utf-8")
    check("the DOI is the assigned one",
          "10.5281/zenodo.25404420" in ident,
          "identity.tex")

    # the numbers the cover states
    cover = SRC / "cover_front.tex"
    if cover.exists():
        c = cover.read_text(encoding="utf-8")
        fails = []
        if ("%d SOURCES" % len(rows)) not in c:
            fails.append("cover does not state %d sources" % len(rows))
        if ("%d CHAPTERS" % 30) not in c:
            fails.append("cover does not state 30 chapters")
        if ("%d LISTINGS" % len(listings)) not in c:
            fails.append("cover does not state %d listings" % len(listings))
        check("the cover's counts match the repository", not fails, "; ".join(fails))
    else:
        print("[--] cover_front.tex not written yet: count check skipped")

    fails = [r for r in results if not r[1]]
    print("\n%d checks, %d failed" % (len(results), len(fails)))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
