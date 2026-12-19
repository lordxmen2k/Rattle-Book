#!/usr/bin/env python3
"""
Generate the source ledger, the machine-readable index and the printed Sources
chapter from research/sources.tsv.

The TSV is the master. Three kinds of identifier are allowed:
  repo:<path>   a file of the pinned snapshot (snapshot/rattle/<path>);
  url:<url>     a page read on the date the book states;
  doi:<doi>     a registered work.
Every repository identifier is checked to exist in the snapshot, so the printed
Sources chapter cannot name a file the snapshot does not hold.

Usage: python3 build/gen_sources.py
"""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SNAP = ROOT / "snapshot" / "rattle"
TSV = ROOT / "research" / "sources.tsv"
LEDGER = ROOT / "research" / "source_ledger.md"
INDEX = ROOT / "research" / "sources.json"
PRINTED = ROOT / "source" / "sources_list.tex"

FIELDS = ["id", "authors", "year", "title", "where", "identifier", "note"]
COMMIT = "3237c1496bb7566637d2bacf51c67d8c984d4e56"


def esc(s):
    out = []
    for ch in s:
        if ch == "&":
            out.append(r"\&")
        elif ch == "%":
            out.append(r"\%")
        elif ch == "#":
            out.append(r"\#")
        elif ch == "_":
            out.append(r"\_")
        else:
            out.append(ch)
    return "".join(out)


def load():
    rows = []
    lines = [l for l in TSV.read_text(encoding="utf-8").splitlines() if l.strip()]
    header = lines[0].split("|")
    if header != FIELDS:
        sys.exit("sources.tsv: header is not " + "|".join(FIELDS))
    for n, line in enumerate(lines[1:], start=2):
        parts = line.split("|")
        if len(parts) != len(FIELDS):
            sys.exit("sources.tsv:%d has %d fields, want %d" % (n, len(parts), len(FIELDS)))
        rows.append(dict(zip(FIELDS, (p.strip() for p in parts))))
    return rows


def check(rows):
    bad = []
    seen_id, seen_ident = {}, {}
    for r in rows:
        for f in FIELDS:
            if not r[f]:
                bad.append("%s: empty %s" % (r["id"], f))
        if r["id"] in seen_id:
            bad.append("duplicate id %s" % r["id"])
        seen_id[r["id"]] = r
        ident = r["identifier"]
        if ident in seen_ident:
            bad.append("duplicate identifier %s" % ident)
        seen_ident[ident] = r
        if not r["year"].isdigit():
            bad.append("%s: year is not a number" % r["id"])
        kind, _, rest = ident.partition(":")
        if kind == "repo":
            if not (SNAP / rest).exists():
                bad.append("%s: no such file in the snapshot: %s" % (r["id"], rest))
        elif kind == "url":
            if not rest.startswith("http"):
                bad.append("%s: url does not start with http" % r["id"])
        elif kind == "doi":
            if not rest.startswith("10."):
                bad.append("%s: doi does not start with 10." % r["id"])
        else:
            bad.append("%s: identifier must be repo:, url: or doi:" % r["id"])
    if bad:
        sys.exit("the ledger has problems: " + "; ".join(bad))
    return rows


def repo_link(path):
    return "https://github.com/anthropics/rattle/blob/%s/%s" % (COMMIT, path)


def main():
    rows = check(load())
    INDEX.write_text(json.dumps(rows, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    repo_rows = [r for r in rows if r["identifier"].startswith("repo:")]
    other_rows = [r for r in rows if not r["identifier"].startswith("repo:")]

    out = ["# Source ledger", "",
           "One row per source cited in the book. The master file is",
           "research/sources.tsv; this file and the printed Sources chapter at",
           "the back of the book are generated from it by build/gen_sources.py,",
           "so they cannot disagree.", "",
           "The repository rows are files of snapshot/rattle/, held at commit",
           "3237c1496bb7566637d2bacf51c67d8c984d4e56. The generator checks that",
           "each named path exists in the snapshot. The other rows are pages that",
           "were read on 18 December 2026, or registered works identified by DOI.",
           "", "## Repository at commit 3237c149", "",
           "| # | File | Title | What it supports |", "|---|---|---|---|"]
    for i, r in enumerate(sorted(repo_rows, key=lambda r: r["identifier"]), 1):
        out.append("| %d | %s | %s | %s |" % (i, r["identifier"][5:], r["title"], r["note"]))
    out.append("")
    out.append("## Other records")
    out.append("")
    out.append("| # | Source | Identifier | What it supports |")
    out.append("|---|---|---|---|")
    for i, r in enumerate(sorted(other_rows, key=lambda r: (r["year"], r["authors"])), 1):
        kind, _, rest = r["identifier"].partition(":")
        out.append("| %d | %s (%s). *%s*. %s. | %s:%s | %s |"
                   % (i, r["authors"], r["year"], r["title"], r["where"], kind, rest, r["note"]))
    out.append("")
    out.append("%d sources: %d files of the pinned repository and %d other records."
               % (len(rows), len(repo_rows), len(other_rows)))
    LEDGER.write_text("\n".join(out) + "\n", encoding="utf-8")

    tex = []
    tex.append("% Generated by build/gen_sources.py from research/sources.tsv.")
    tex.append("% Do not edit by hand: edit the TSV and rerun the generator.")
    tex.append(r"\chapter*{Sources}")
    tex.append(r"\addcontentsline{toc}{chapter}{Sources}")
    tex.append(r"\markboth{Sources}{}")
    tex.append(r"\label{sec:sources}")
    tex.append("")
    tex.append("Every source used in this book is listed below. The first list is the")
    tex.append("repository itself: the Rattle and AnTT files, held in this book's repository")
    tex.append("at commit \\texttt{3237c149} of \\texttt{github.com/anthropics/rattle}, which is")
    tex.append("the commit the book documents. Each file is named by its path, and the build")
    tex.append("checks that the path exists in the snapshot and that every code listing matches")
    tex.append("the file it names. The second list holds the other records: the research post")
    tex.append("that states the programme, the discussion in which the creators answered")
    tex.append("questions, the issues in which readers reported what they found, and the")
    tex.append("community tools that appeared in the release's first days. Each was read on")
    tex.append("18 December 2026, and a change in a page after that date is not a change in")
    tex.append("this book.")
    tex.append("")
    tex.append(r"\begingroup\small")
    tex.append(r"\section*{The repository at commit 3237c149}")
    tex.append(r"\addcontentsline{toc}{section}{The repository at commit 3237c149}")
    for r in sorted(repo_rows, key=lambda r: r["identifier"]):
        path = r["identifier"][5:]
        head = r"\noindent\textbf{%s}. " % esc(r["title"])
        who = r"%s, %s. " % (esc(r["authors"]), esc(r["year"]))
        link = r"\href{%s}{\texttt{%s}}. " % (repo_link(path), esc(path))
        note = r"{\itshape\color{inkdim}%s}" % esc(r["note"])
        tex.append(head + who + link + note + r"\par\addvspace{5pt}")
    tex.append("")
    tex.append(r"\section*{Other records}")
    tex.append(r"\addcontentsline{toc}{section}{Other records}")
    for r in sorted(other_rows, key=lambda r: (r["year"], r["authors"])):
        head = r"\noindent\textbf{%s}. " % esc(r["title"])
        who = r"%s, %s. " % (esc(r["authors"]), esc(r["where"]))
        kind, _, rest = r["identifier"].partition(":")
        if kind == "url":
            link = r"\href{%s}{\nolinkurl{%s}}. " % (rest, rest)
        else:
            link = r"\href{https://doi.org/%s}{doi:%s}. " % (rest, rest)
        note = r"{\itshape\color{inkdim}%s}" % esc(r["note"])
        tex.append(head + who + link + note + r"\par\addvspace{5pt}")
    tex.append(r"\endgroup")
    tex.append("")
    PRINTED.write_text("\n".join(tex) + "\n", encoding="utf-8")

    print("sources: %d (%d repository, %d other); ledger, index and printed list written"
          % (len(rows), len(repo_rows), len(other_rows)))


if __name__ == "__main__":
    main()
