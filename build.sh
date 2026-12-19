#!/bin/sh
# Build "Rattle: A Beginner's Book of Proofs" to
# output/Rattle-A-Beginners-Book-of-Proofs.pdf.
#
# Usage: ./build.sh            (gate, then build)
#        ./build.sh --no-gate  (build only, for drafts)
set +e
cd "$(dirname "$0")"
SRC=source
OUT=output
GATE=1
[ "$1" = "--no-gate" ] && GATE=0
mkdir -p "$OUT" figures preview source/listings

# 0. Everything generated is generated from the repository: the Sources
#    chapter from research/sources.tsv, the listings from the pinned snapshot
#    named in research/listings.tsv, Appendix C from the snapshot itself.
python3 build/gen_sources.py || exit 1
python3 build/gen_listings.py || exit 1
python3 build/gen_snapshot.py || exit 1

# 1. The gates. The book is not built while a chapter is missing, a listing
#    disagrees with the snapshot, or a source is uncited.
if [ "$GATE" = "1" ]; then
  python3 build/check_listings.py || exit 1
  python3 build/check_manuscript.py || exit 1
fi

# 2. Word count of the body: prose only, from the chapters themselves.
python3 - <<'PY'
import pathlib, re
src = pathlib.Path("source")
files = sorted((src / "chapters").glob("ch*.tex"))
words = 0
for f in files:
    t = f.read_text(encoding="utf-8")
    t = re.sub(r"(?<!\\)%.*", "", t)
    t = re.sub(r"\\begin\{[^}]*\}(\[[^\]]*\])?(\{[^{}]*\})?", " ", t)
    t = re.sub(r"\\[a-zA-Z@]+\*?(\[[^\]]*\])?", " ", t)
    t = re.sub(r"[{}$^_&~\\]", " ", t)
    t = re.sub(r"\s+", " ", t)
    words += len([w for w in t.split() if re.search(r"[A-Za-z0-9]", w)])
pathlib.Path("source/.wordcount").write_text(str(words), encoding="utf-8")
pathlib.Path("source/generated.tex").write_text(
    "\\newcommand{\\bookPages}{0}\n"
    "\\newcommand{\\bookWords}{0}\n", encoding="utf-8")
print("body word count:", words)
PY

# 3. Covers: two passes each (the page anchors resolve on the second), then a
#    300 dpi raster copy beside the PDF.
export SOURCE_DATE_EPOCH=1797984000
export FORCE_SOURCE_DATE=1
for name in cover_front cover_back; do
  ( cd "$SRC" && xelatex -interaction=nonstopmode -halt-on-error "$name.tex" >/dev/null \
    && xelatex -interaction=nonstopmode -halt-on-error "$name.tex" >/dev/null ) || {
    echo "FAILED: $name"; exit 1; }
  cp "$SRC/$name.pdf" "figures/$name.pdf"
  pdftoppm -png -r 300 -singlefile "figures/$name.pdf" "figures/$name"
  pdftoppm -png -r 80  -singlefile "figures/$name.pdf" "preview/$name"
done

# 4. Typeset.
cd "$SRC"
xelatex -file-line-error -interaction=nonstopmode main.tex >/dev/null || true
xelatex -file-line-error -interaction=nonstopmode main.tex >/dev/null
[ -f main.idx ] && makeindex -q main.idx 2>/dev/null
xelatex -file-line-error -interaction=nonstopmode main.tex >/dev/null
xelatex -file-line-error -interaction=nonstopmode main.tex >/dev/null

# 5. Page count: inject, rebuild, repeat until the colophon's number settles.
WORDS=$(cat .wordcount)
PAGES=""
for attempt in 1 2 3 4 5 6; do
  TOTAL=$(pdfinfo main.pdf | awk '/^Pages:/{print $2}')
  WANT=$((TOTAL - 2))
  [ "$PAGES" = "$WANT" ] && break
  PAGES=$WANT
  python3 - "$PAGES" "$WORDS" <<'PY'
import sys, pathlib
pages, words = sys.argv[1], int(sys.argv[2])
pathlib.Path("generated.tex").write_text(
    "\\newcommand{\\bookPages}{" + pages + "}\n"
    "\\newcommand{\\bookWords}{" + f"{words:,}" + "}\n", encoding="utf-8")
PY
  [ -f main.idx ] && makeindex -q main.idx 2>/dev/null
  xelatex -interaction=nonstopmode main.tex >/dev/null
  xelatex -interaction=nonstopmode main.tex >/dev/null
done
TOTAL=$(pdfinfo main.pdf | awk '/^Pages:/{print $2}')
FINAL=$((TOTAL - 2))
if [ "$FINAL" != "$PAGES" ]; then
  echo "ERROR: the page count did not settle (colophon says $PAGES, book has $FINAL)"
  exit 1
fi
cd ..
cp "$SRC/main.pdf" "$OUT/Rattle-A-Beginners-Book-of-Proofs.pdf"
echo "PAGES=$PAGES (of $TOTAL including covers)  WORDS=$WORDS"
echo "LaTeX errors: $(grep -c '^!' $SRC/main.log)   missing characters: $(grep -c 'Missing character' $SRC/main.log)"
pdfinfo "$OUT/Rattle-A-Beginners-Book-of-Proofs.pdf" | head -14
