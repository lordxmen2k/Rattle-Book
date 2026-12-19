#!/usr/bin/env python3
"""
Generate the typeset code listings from the pinned Rattle snapshot.

Every listing is a slice of a file of snapshot/rattle/ named in
research/listings.tsv. Nothing in a listing is typed by hand: the manifest
gives the file and the line numbers, this script reads those lines and writes
source/listings/<key>.tex, which the chapters include with
\rattlelisting{<key>}.

Characters the code font has no glyph for are mapped to the mathematical
symbols of the book, from a table that is checked here: the generator fails
on a character it does not know.

Usage: python3 build/gen_listings.py
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SNAP = ROOT / "snapshot" / "rattle"
TSV = ROOT / "research" / "listings.tsv"
OUT = ROOT / "source" / "listings"
INDEX = ROOT / "research" / "listings.json"

# Characters the mono font has no glyph for. The others are taken from the
# code font's own coverage, checked against build/mono_cmap.txt.
MAP = {
    "\u2113": r'\ensuremath{\symbol{"2113}}',          # script small l
    "\u2225": r'\ensuremath{\symbol{"2225}}',          # parallel
    "\u2a3e": r'\ensuremath{\symbol{"2A3E}}',          # semicolon, z notation
    "\U0001d4c1": r'\ensuremath{\symbol{"1D4C1}}',     # script small l
    "\U0001d4d0": r'\ensuremath{\symbol{"1D4D0}}',
    "\U0001d4d2": r'\ensuremath{\symbol{"1D4D2}}',
    "\U0001d4d5": r'\ensuremath{\symbol{"1D4D5}}',
    "\U0001d53c": r'\ensuremath{\symbol{"1D53C}}',     # double-struck E
    "\U0001d7d8": r'\ensuremath{\symbol{"1D7D8}}',     # double-struck 0
    "\U0001d7d9": r'\ensuremath{\symbol{"1D7D9}}',     # double-struck 1
    "\u2983": "{\\bracefont ⦃}",                  # left white curly bracket
    "\u2984": "{\\bracefont ⦄}",
}

ESCAPE = {
    "\\": r"\textbackslash{}",
    "{": r"\{",
    "}": r"\}",
    "_": r"\_",
    "&": r"\&",
    "%": r"\%",
    "#": r"\#",
    "$": r"\$",
    "^": r"\textasciicircum{}",
    "~": r"\textasciitilde{}",
    "<": r"\textless{}",
    ">": r"\textgreater{}",
    "|": r"\textbar{}",
}

FIELDS = ["key", "path", "first", "last", "note"]


def load_manifest():
    lines = [l for l in TSV.read_text(encoding="utf-8").splitlines()
             if l.strip() and not l.startswith("#")]
    header = lines[0].split("|")
    if header != FIELDS:
        sys.exit("research/listings.tsv: header is not " + "|".join(FIELDS))
    rows = []
    seen = set()
    for n, line in enumerate(lines[1:], start=2):
        parts = line.split("|")
        if len(parts) != len(FIELDS):
            sys.exit("listings.tsv:%d has %d fields, want %d" % (n, len(parts), len(FIELDS)))
        row = dict(zip(FIELDS, (p.strip() for p in parts)))
        if row["key"] in seen:
            sys.exit("listings.tsv: duplicate key " + row["key"])
        seen.add(row["key"])
        try:
            row["first"] = int(row["first"])
            row["last"] = int(row["last"])
        except ValueError:
            sys.exit("listings.tsv: %s: first and last must be numbers" % row["key"])
        rows.append(row)
    return rows


def mono_codepoints():
    p = ROOT / "build" / "mono_cmap.txt"
    return {int(x) for x in p.read_text().split()}


MD_LINK = re.compile(r"\[([^\]]*)\]\([^)]*\)")


def clean_markdown(lines):
    """Drop the marks of Markdown from prose that is quoted as a listing."""
    out = []
    for l in lines:
        if l.lstrip().startswith("```"):
            continue
        l = MD_LINK.sub(r"\1", l)
        l = l.replace("**", "").replace("`", "")
        out.append(l)
    return out


def wrap(line, width=72):
    """Break a long line at spaces, so that it fits the text block."""
    if len(line) <= width:
        return [line]
    out, cur = [], ""
    for word in line.split(" "):
        if cur and len(cur) + 1 + len(word) > width:
            out.append(cur)
            cur = word
        else:
            cur = word if not cur else cur + " " + word
    if cur:
        out.append(cur)
    return out


def tex_line(line, mono):
    out = []
    for ch in line:
        if ch == " ":
            out.append(r"\hspace{0.602em}")
        elif ch == "\t":
            out.append(r"\hspace{0.602em}" * 4)
        elif ch in ESCAPE:
            out.append(ESCAPE[ch])
        elif ord(ch) < 128:
            out.append(ch)
        elif ch in MAP:
            out.append(MAP[ch])
        elif ord(ch) in mono:
            out.append(ch)
        else:
            raise SystemExit("gen_listings: no glyph and no mapping for %r (U+%04X)"
                             % (ch, ord(ch)))
    return "".join(out)


def main():
    rows = load_manifest()
    mono = mono_codepoints()
    OUT.mkdir(parents=True, exist_ok=True)
    index = []
    for r in rows:
        src = SNAP / r["path"]
        if not src.exists():
            sys.exit("gen_listings: %s: no such file in the snapshot: %s" % (r["key"], r["path"]))
        text = src.read_text(encoding="utf-8")
        lines = text.splitlines()
        if r["first"] < 1 or r["last"] > len(lines) or r["last"] < r["first"]:
            sys.exit("gen_listings: %s: lines %d-%d outside the file (%d lines)"
                     % (r["key"], r["first"], r["last"], len(lines)))
        body = lines[r["first"] - 1:r["last"]]
        if r["path"].endswith(".md"):
            body = clean_markdown(body)
        width = max((len(l) for l in body), default=0)
        body = [w for l in body for w in wrap(l)]
        out = []
        out.append("%% Generated by build/gen_listings.py from snapshot/rattle/%s, lines %d-%d."
                   % (r["path"], r["first"], r["last"]))
        out.append("% Do not edit: edit research/listings.tsv and rerun the generator.")
        out.append(r"\par\addvspace{9pt}\needspace{5\baselineskip}%")
        out.append(r"\noindent{\sffamily\bfseries\fontsize{6.6}{8}\selectfont\color{inkdim}"
                   r"FROM THE RATTLE REPOSITORY}\enspace"
                   r"{\ttfamily\fontsize{6.8}{8}\selectfont\color{indigo}"
                   r"\detokenize{%s}}\hfill"
                   r"{\sffamily\fontsize{6.6}{8}\selectfont\color{inkdim}lines %d--%d}\par"
                   % (r["path"], r["first"], r["last"]))
        out.append(r"\vspace{1.5pt}%")
        out.append(r"\begingroup")
        out.append(r"\setlength{\parskip}{0pt}\setlength{\parindent}{0pt}%")
        out.append(r"\ttfamily\fontsize{7.6}{9.3}\selectfont\raggedright")
        for l in body:
            if l.strip() == "":
                out.append(r"\noindent\strut\par")
            else:
                out.append(r"\noindent " + tex_line(l, mono) + r"\par")
        out.append(r"\endgroup\par\addvspace{7pt}%")
        (OUT / (r["key"] + ".tex")).write_text("\n".join(out) + "\n", encoding="utf-8")
        index.append({"key": r["key"], "path": r["path"], "first": r["first"],
                      "last": r["last"], "note": r["note"], "width": width})
    INDEX.write_text(json.dumps(index, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("listings: %d generated; widest line %d chars"
          % (len(index), max((i["width"] for i in index), default=0)))


if __name__ == "__main__":
    main()
