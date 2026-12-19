#!/usr/bin/env python3
"""
Check every listing against the pinned snapshot.

A listing is a slice of a file of snapshot/rattle/. This script re-reads the
slice for every row of research/listings.tsv and checks that

  * the generated file source/listings/<key>.tex exists and is up to date
    (the byte-identical text of the slice appears in it: every source line is
    present, in order, in the generated file);
  * no generated listing is left over from a removed manifest row.

Usage: python3 build/check_listings.py
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SNAP = ROOT / "snapshot" / "rattle"
OUT = ROOT / "source" / "listings"
sys.path.insert(0, str(ROOT / "build"))
import gen_listings  # noqa: E402


def expected_escape(line, mono):
    return gen_listings.tex_line(line, mono)


def main():
    rows = gen_listings.load_manifest()
    mono = gen_listings.mono_codepoints()
    fails = []
    for r in rows:
        src = SNAP / r["path"]
        if not src.exists():
            fails.append("%s: no file %s" % (r["key"], r["path"]))
            continue
        lines = src.read_text(encoding="utf-8").splitlines()
        body = lines[r["first"] - 1:r["last"]]
        if r["path"].endswith(".md"):
            body = gen_listings.clean_markdown(body)
        body = [w for l in body for w in gen_listings.wrap(l)]
        gen = OUT / (r["key"] + ".tex")
        if not gen.exists():
            fails.append("%s: not generated" % r["key"])
            continue
        text = gen.read_text(encoding="utf-8")
        # every source line of the slice must appear in the generated file,
        # in order, as the generator wrote it.
        pos = 0
        for l in body:
            if l.strip() == "":
                continue
            want = r"\noindent " + expected_escape(l, mono) + r"\par"
            i = text.find(want, pos)
            if i < 0:
                fails.append("%s: line not found: %r" % (r["key"], l[:50]))
                break
            pos = i + len(want)
    extra = sorted(p.stem for p in OUT.glob("*.tex")
                   if p.stem not in {r["key"] for r in rows})
    if extra:
        fails.append("generated but not in the manifest: " + ", ".join(extra))
    if fails:
        print("listing check FAILED")
        for f in fails[:20]:
            print("  " + f)
        return 1
    print("listings: %d slices match the snapshot" % len(rows))
    return 0


if __name__ == "__main__":
    sys.exit(main())
