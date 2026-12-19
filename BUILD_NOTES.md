# Build notes

## Sequence

`./build.sh` does, in order:

1. `build/gen_sources.py` --- regenerates `research/source_ledger.md`,
   `research/sources.json` and the printed **Sources** chapter from
   `research/sources.tsv`, and refuses to continue if an identifier is duplicated,
   a field is empty, or the year is not a number.
2. `build/gen_listings.py` --- regenerates `research/listings.json` and
   `source/listings/*.tex` from `research/listings.tsv`: one slice per key,
   cut from `snapshot/rattle/` by file and line range, with the heading that
   prints FROM THE RATTLE REPOSITORY, the path and the lines. Markdown slices are
   stripped of their marks and wrapped at 72 columns; source slices are printed
   as they stand.
3. `build/gen_snapshot.py` --- regenerates Appendix C from the snapshot:
   the counts (first programs, program crates, examples), the table of the 72
   listings with the SHA-256 of the file each is a slice of, and the index of
   the files.
4. `build/check_listings.py` --- re-reads the snapshot, applies the same two
   transforms to Markdown slices, and fails if any listing has drifted.
5. `build/check_manuscript.py` --- the gate (see README): the thirty chapters,
   the solutions, the citations, the listings, the cross-references, the word
   budget, the hygiene, the credits, the DOI, and the counts the cover states.
6. the word count of the chapters, prose only, written to
   `source/.wordcount`; then the two covers, two XeLaTeX passes each because
   the page anchors resolve on the second, with a 300 dpi PNG beside each PDF in
   `figures/` and an 80 dpi render in `preview/`.
7. XeLaTeX, XeLaTeX, `makeindex`, XeLaTeX, XeLaTeX --- the index needs the second
   pass and the contents need the third.
8. the page count (two cover pages less than the PDF) is written into
   `source/generated.tex` with the word count, the book rebuilt, and the loop
   repeated until the colophon's number stops moving. If it does not settle in
   six attempts the build fails rather than shipping a wrong count.
9. the PDF is copied to `output/`; the build prints the page count, the word
   count, the number of LaTeX errors and the number of missing characters.

## Fixed decisions

* **Palette** paper `#F8F6F1`, panel `#EFECE4`, ink `#1B1B1F`, indigo
  `#2B3E6B`, rust `#B0492A`, seal `#3F6B5E`, rule `#D8D3C6`. The covers
  use the same light palette, on the paper ground, so that the cover and the
  page are one object: no dark ground, no spine, no page edges, no watermark.
* **Type** Libertinus Serif for text, Libertinus Sans for headings and labels,
  Libertinus Serif Display for the chapter openers, part titles and the cover,
  Libertinus Math for mathematics, DejaVu Sans Mono for code. All families are
  in `fonts/`; nothing is fetched at build time. `build/mono_cmap.txt`
  records the glyph coverage that was checked for the code listings.
* **Page** 6 x 9 in, inner 0.80 in, outer 0.62 in, top 0.80 in, bottom 0.78 in.
* **Cover style** drawn at random from the pool of fourteen and recorded in
  `research/cover_draw.json`; the style drawn for this title was *ink and line
  art*. The plate is drawn in TikZ --- a claim box with an ensures clause, an
  arrow to a record of obligations with two ticked goals and one open, a lemma
  rail --- so the cover is vector, reproducible from the repository, and contains
  no raster art.
* **The snapshot is the evidence.** No listing is typed. A line range in
  `research/listings.tsv` is the only way code enters the book.
* **The book never reports a run.** The build cannot run Rattle and does not try;
  the claims about output are the repository's, named in the text.

## Traps met while building

* `\idx{term}` is silent: it writes to the index and prints nothing. Writing
  it where the term belongs ("the `\idx{invariant}` is ...") drops the word from
  the page. Every such place was repaired (`invariant\idx{invariant}`) and a
  check was added to `build/gate_lib.py`, *no index entry swallows its word*.
  The check has to strip labels and cross-references first: `\label{def:05-x}` is
  not printed text but contains the term. `\index{}` does not exist in this
  book; the macro is `\idx`.
* `amssymb` is not loaded: `\square` does not exist and `\qedhere` is not
  available.
* A TikZ arrow tip `-{Latex}` needs `\usetikzlibrary{arrows.meta}`.
* `\foreach` inside text mode breaks the paragraph; it belongs inside a
  `tikzpicture`.
* A `\par` inside a `textcolor` argument is an error: multi-paragraph colour
  blocks use `{\color{...} ...}` (the back cover met this).
* `build/check_listings.py` compared Markdown slices with the snapshot without
  applying the generator's two transforms, so it failed on every `.md` listing
  even when the listing was right. It now applies `clean_markdown` and `wrap`
  before comparing.
* A listing test document must be `book` class and must input `identity.tex`
  before `preamble.tex`, or the identity macros are undefined.
* The glossary's cross-references for chapters 1--9 were written `\ref{ch:N}`
  while the labels are `\label{ch:0N}`; the references were dangling until the
  manuscript gate found them.
* The colophon prints the page count and the word count from
  `source/generated.tex`, which the build rewrites; before the first settle
  loop it holds `0`, so the book is buildable before it is final.

## Files that are generated and must not be edited by hand

`research/source_ledger.md`, `research/sources.json` and
`source/sources_list.tex` (from `research/sources.tsv`);
`research/listings.json` and `source/listings/*.tex` (from
`research/listings.tsv` and the snapshot); `source/appendices/c.tex` (from the
snapshot); `source/generated.tex` (from the build); `source/.wordcount`;
`figures/cover_front.pdf` and `figures/cover_back.pdf` and their 300 dpi PNGs
(from the cover documents); `output/Rattle-A-Beginners-Book-of-Proofs.pdf` (from
the build).