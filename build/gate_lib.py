#!/usr/bin/env python3
"""
Shared checks for the manuscript of

    Rattle: A Beginner's Book of Proofs.

Used two ways:
  * build/check_chapter.py NN   -- one chapter, while it is being written;
  * build/check_manuscript.py   -- the whole book, before a build.

What a chapter must carry is what the preface promises: a lead paragraph, a
definition and an example, a listing taken from the pinned repository, one
takeaway box, one box with what to ask the model, one box for the reader alone,
at most one warning box, exercises whose solutions exist in Appendix B, index
entries, and citations whose titles are in the source ledger.
"""
import json
import pathlib
import re
import sys
import unicodedata

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "source"
CH = SRC / "chapters"
SOL = SRC / "solutions"
SNAP = ROOT / "snapshot" / "rattle"

NCHAPTERS = 30
TOTAL_MIN = 84000

# Per-chapter word budget. The writer aims at the middle.
WORDS = {i: (2400, 3600) for i in range(1, 31)}
WORDS.update({21: (2900, 4100), 25: (2700, 3900), 26: (2900, 4100),
              29: (2700, 3900), 30: (2800, 4000)})

# Chapters that must carry a "From the snapshot" box.
WANT_SNAPSHOT = {1, 3, 4, 9, 10, 12, 14, 17, 18, 19, 20, 21, 22, 25, 26, 29, 30}

BANNED = ["TO BE WRITTEN", "TODO", "TBD", "XXX", "PLACEHOLDER", "Lorem ipsum",
          " hmm", "HMM", "\\todo", "[TO BE", "as an AI", "language model",
          "ChatGPT"]

# Phrases that read as filler in a book of this kind.
FILLER = ["it is easy to see", "it is trivial", "obviously", "clearly,",
          "needless to say", "in this chapter we will", "let us now"]

LISTING_RE = re.compile(r"\\rattlelisting\{([a-z0-9-]+)\}")


def load_ledger():
    p = ROOT / "research" / "sources.json"
    if not p.exists():
        sys.exit("research/sources.json is missing; run build/gen_sources.py")
    return json.load(p.open(encoding="utf-8"))


def load_listings():
    p = ROOT / "research" / "listings.json"
    if not p.exists():
        sys.exit("research/listings.json is missing; run build/gen_listings.py")
    return json.load(p.open(encoding="utf-8"))


def norm_title(text):
    text = text.replace("\\&", "&").replace("\\%", "%").replace("\\_", "_")
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    text = re.sub(r"[^a-z0-9]+", " ", text.lower())
    return re.sub(r"\s+", " ", text).strip()


def ledger_titles(rows):
    return sorted({norm_title(r["title"]) for r in rows if norm_title(r["title"])})


def strip_tex(text):
    text = re.sub(r"(?<!\\)%.*", "", text)
    text = re.sub(r"\\begin\{[^}]*\}(\[[^\]]*\])?(\{[^{}]*\})?", " ", text)
    text = re.sub(r"\\end\{[^}]*\}", " ", text)
    text = re.sub(r"\\[a-zA-Z@]+\*?(\[[^\]]*\])?", " ", text)
    text = re.sub(r"[{}$&_^~\\]", " ", text)
    return text


def word_count(text):
    text = strip_tex(text)
    return len([w for w in text.split() if re.search(r"[A-Za-z0-9]", w)])


def cites(text):
    return re.findall(r"\\sref\{([^{}]*)\}\{([^{}]*)\}", text)


def environments(text):
    begins = re.findall(r"\\begin\{([^}]*)\}", text)
    ends = re.findall(r"\\end\{([^}]*)\}", text)
    return begins, ends


def check_chapter(num, rows, quiet=False, listings=None):
    """Return a list of (name, ok, detail) for one chapter."""
    res = []

    def chk(name, ok, detail=""):
        res.append((name, bool(ok), detail))
        if not quiet:
            print("[%s] ch%02d %s%s" % ("ok" if ok else "FAIL", num, name,
                                        ("  " + detail) if detail else ""))
        return bool(ok)

    f = CH / ("ch%02d.tex" % num)
    s = SOL / ("ch%02d.tex" % num)
    if not chk("file exists", f.exists()):
        return res
    txt = f.read_text(encoding="utf-8")

    chk("has \\chapter", bool(re.search(r"\\chapter\{[^{}]+\}", txt)))
    chk("has \\label{ch:%02d}" % num, ("\\label{ch:%02d}" % num) in txt)
    chk("has a lead paragraph", bool(re.search(r"\\chapterlead\{[^{}]{20,}\}", txt)))
    chk("has a definition", "\\begin{definition}" in txt)
    chk("has an example", "\\begin{example}" in txt)

    keys = LISTING_RE.findall(txt)
    chk("has a listing from the repository", len(keys) >= 1, "%d found" % len(keys))
    known = {l["key"] for l in (listings or [])}
    missing = [k for k in keys if k not in known]
    chk("every listing key is in the manifest", not missing, "; ".join(missing[:3]))

    n_take = txt.count("\\begin{takeaway}")
    chk("one takeaway box", n_take == 1, "%d found" % n_take)
    n_ai = txt.count("\\begin{withai}")
    chk("one with-the-model box", n_ai == 1, "%d found" % n_ai)
    n_alone = txt.count("\\begin{alonebox}")
    chk("one alone box", n_alone == 1, "%d found" % n_alone)
    n_snap = txt.count("\\begin{snapshotbox}")
    chk("has a snapshot box" if num in WANT_SNAPSHOT else "at most two snapshot boxes",
        n_snap >= 1 if num in WANT_SNAPSHOT else n_snap <= 2, "%d found" % n_snap)
    n_warn = txt.count("\\begin{warning}")
    chk("at most one warning box", n_warn <= 1, "%d found" % n_warn)

    exs = re.findall(r"\\label\{ex:%02d\.(\d+)\}" % num, txt)
    chk("4 to 6 exercises", 4 <= len(exs) <= 6, "%d found" % len(exs))
    chk("exercises numbered in order", exs == [str(i) for i in range(1, len(exs) + 1)],
        ",".join(exs))
    sols = []
    if s.exists():
        sols = re.findall(r"\\begin\{solution\}\{ex:%02d\.(\d+)\}" % num,
                          s.read_text(encoding="utf-8"))
    chk("a solution for every exercise in Appendix B", sols == exs,
        "solutions %s vs exercises %s" % (",".join(sols), ",".join(exs)))

    n_idx = len(re.findall(r"\\idx\{", txt))
    chk("at least 3 index entries", n_idx >= 3, "%d found" % n_idx)
    cs = cites(txt)
    titles = ledger_titles(rows)
    bad = []
    for t, _d in cs:
        nt = norm_title(t)
        if len(nt) < 6 or not any(nt in lt for lt in titles):
            bad.append(t[:50])
    chk("at least 1 citation", len(cs) >= 1, "%d found" % len(cs))
    chk("every cited title is in the ledger", not bad, "; ".join(bad[:3]))

    # An \idx{term} is silent: it prints nothing. Written where the term
    # itself is needed it swallows the word and leaves a hole in the sentence.
    swallow = []
    for mm in re.finditer(r"\\idx\{([^{}]*)\}", txt):
        arg = mm.group(1)
        if any(c in arg for c in "!@\\$"):
            continue
        pre = txt[max(0, mm.start() - 80):mm.start()]
        post = txt[mm.end():mm.end() + 40]

        def bare(z):
            z = re.sub(r"\\(label|ref|eqref|cite|sref)\{[^{}]*\}(\{[^{}]*\})?", " ", z)
            z = re.sub(r"\\begin\{[^{}]*\}(\[[^\]]*\])?", " ", z)
            return re.sub(r"\\end\{[^{}]*\}", " ", z)
        win = re.sub(r"[^a-z0-9]+", " ", (bare(pre[-70:]) + " " + bare(post[:45])).lower())
        flat = re.sub(r"[^a-z0-9]+", " ", arg.lower()).strip()
        if flat in win:
            continue
        first = flat.split()[0] if flat else ""
        if len(first) >= 6 and any(w[:6] == first[:6] for w in win.split()):
            continue
        before = pre.rstrip()
        last = re.sub(r"[^A-Za-z]", "", before.split()[-1]) if before.split() else ""
        hole = last.lower() in {"a", "an", "the", "is", "are", "of", "and", "or",
                                "be", "as", "called", "named", "becomes"}
        subject = bool(re.search(r"(\n\s*)+$", pre)) and re.match(r"\s*[a-z]", post)
        if hole or subject:
            swallow.append(arg)
    chk("no index entry swallows its word", not swallow, "; ".join(swallow[:3]))

    w = word_count(txt)
    lo, hi = WORDS[num]
    chk("word count in %d-%d" % (lo, hi), lo <= w <= hi, "%d words" % w)

    chk("no footnote", not re.search(r"\\footnote(?!size)", txt))
    chk("no \\cite", "\\cite" not in txt)
    chk("no displayed $$", "$$" not in txt)
    b, e = environments(txt)
    chk("environments balanced", sorted(b) == sorted(e),
        "begin %d end %d" % (len(b), len(e)))
    chk("dollar signs balanced", txt.replace("\\$", "").count("$") % 2 == 0)
    chk("braces balanced",
        txt.replace("\\{", "").replace("\\}", "").count("{")
        == txt.replace("\\{", "").replace("\\}", "").count("}"))
    low = txt.lower()
    hit = [p for p in BANNED if p.lower() in low]
    chk("no placeholder", not hit, "; ".join(hit[:3]))
    fill = [p for p in FILLER if p in low]
    chk("no filler phrases", not fill, "; ".join(fill[:3]))
    if s.exists():
        stxt = s.read_text(encoding="utf-8")
        sb, se = environments(stxt)
        chk("solution environments balanced", sorted(sb) == sorted(se))
        chk("no chapter command in the solutions",
            "\\chapter" not in stxt and "\\section" not in stxt)
    return res


if __name__ == "__main__":
    rows = load_ledger()
    listings = load_listings()
    if len(sys.argv) != 2:
        sys.exit("usage: python3 build/check_chapter.py NN")
    num = int(sys.argv[1])
    rs = check_chapter(num, rows, listings=listings)
    fails = [r for r in rs if not r[1]]
    print("\n%d checks, %d failed" % (len(rs), len(fails)))
    sys.exit(1 if fails else 0)
