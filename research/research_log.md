# Research and decision log

Chronological record of what was decided, and why. Newest last.

## The shape of the book

* **Owner's decision.** The deliverable is a finished book PDF, *Rattle: A
  Beginner's Book of Proofs*, subtitle *How to write software that proves it does
  what it says, alone or with an AI partner*, by Gerald Enrique Nelson Mc Kenzie,
  Tico Internet LLC. The DOI is 10.5281/zenodo.25404420, and the book, its
  listings and its checks live in one repository
  (github.com/lordxmen2k/Rattle-Book).
* **The subject.** Rattle, the verified language Anthropic PBC released on
  17 December 2026, its proof assistant AnTT, and the statements language between
  them, as the repository at github.com/anthropics/rattle describes them. The
  book is a beginner's book: it assumes a reader who has written small programs
  and has never written a proof.
* **Seven parts, thirty chapters.** I (1--4) why a proof, and the edge of the
  claim; II (5--9) the language before the proof; III (10--13) contracts; IV
  (14--17) closing the proof; V (18--21) the examples; VI (22--26) the AI
  partner; VII (27--30) alone, and after.
* **What the book is not allowed to do.** It cannot build Rattle in this
  environment, so it never reports a run of its own; what a program prints or a
  verdict says is the repository's claim, named as such. It does not argue that
  Rattle is good or that it is finished: the release calls itself a research
  preview, not maintained, not accepting contributions, not security audited,
  x86-64 Linux only, with no official binaries, and the book repeats that
  wherever the reader needs it.

## The snapshot

* The repository was read at one commit, `3237c1496bb7566637d2bacf51c67d8c984d4e56`
  (commit date 17 December 2026; snapshot taken 18 December 2026; Apache License
  2.0; Copyright 2026 Anthropic PBC). `snapshot/rattle/` holds the documents,
  examples, first programs, program tests, library READMEs and the two skills
  that the book quotes from; `snapshot/PINNED.md` records the commit, the
  date, the licence and what the snapshot leaves out.
* The snapshot leaves out the compiler's source, the standard library's source,
  the proof term libraries, the AnTT libraries, the x86 model and the tooling.
  They are not quoted in the book; the commit hash addresses all of them.
* The reason for a snapshot is the reason the book is checkable: a listing is a
  line range of a file at a commit, so `build/check_listings.py` can re-read
  the copy and fail if the two disagree.

## Sources

* 51 sources in `research/sources.tsv`: 29 repository documents and 22 other
  records (the announcement page, two Hacker News threads, six GitHub issues,
  eleven community projects, one write-up of parser bugs, one magazine
  article). The ledger, the machine-readable index, the printed
  **Sources** chapter and the index entries are generated from the TSV by
  `build/gen_sources.py`.
* A repository row resolves to a file and a commit; an other row resolves to a
  URL with a date. Both were read before being entered, and the book quotes no
  sentence from an other row --- it cites the page for what the page says.
* Nothing is cited from memory. The gate checks both directions: a cited title
  must be in the ledger, and every ledger row must be cited at least once. Two
  rows of the ledger (chunks, rounding) were uncited at the first pass of the
  whole manuscript and were given their citations in Chapter 21.

## Fixed decisions

* **House format.** The same house format as the previous book: XeLaTeX, 6 x 9
  in trim, fontspec and unicode-math, Libertinus Serif, Sans, Mono and Display
  with DejaVu Sans Mono for code, all in `fonts/` and nothing fetched at build
  time; the palette paper, panel, ink, indigo, rust, seal, rule; boxes for the
  snapshot, a warning, a takeaway, with the model, and alone.
* **Listings.** Every listing is generated from the snapshot by line range, with
  a heading that prints FROM THE RATTLE REPOSITORY, the path and the lines. There
  are 72 keys over 34 files in `research/listings.tsv`, and every key is used.
  `.md` slices are stripped of Markdown marks and wrapped at 72 columns.
* **British spelling.** With the spelling the repository itself uses for
  identifiers left as they are.
* **Facts as of December 2026.** Held in `source/identity.tex` as `\bookFacts`.
* **The DOI in one place.** `10.5281/zenodo.25404420` only in
  `source/identity.tex`.

## Writing

* The writing brief (`research/writing_brief.md`) and the seven part plans
  (`research/plan/part1.md` to `part7.md`) fixed the shape of a chapter before
  one was written: a title, a label, a lead paragraph, a definition, an example,
  at least one listing, a takeaway, a with-the-model box, an alone box, four to
  six exercises with solutions in Appendix B, three index entries and one
  citation.
* Each chapter was written with its solutions, then run through
  `python3 build/check_chapter.py NN` (31 checks) until it passed, and
  extended from the snapshot where it was short: the section on the loop's own
  rules in Chapter 15, the section on a real crate's rule set in Chapter 16, the
  questions a reviewer asks in Chapter 24, and sections read from the threat
  model, the guide and the skill in Chapters 25, 26 and 30.
* Every listing was compiled on its own before a single chapter used it, to catch
  a missing glyph or an overfull box in the mono font: 72 slices in one throwaway
  document, 74 pages, no error and no missing character.
* The book states what the repository says and labels it. It does not claim to
  have run the compiler, the prover or any example, and it does not.

## The covers

* The style was drawn at random from the pool of fourteen, with the seed derived
  from the title, the subtitle, the imprint, the edition and the DOI
  (`research/cover_draw.json`): `ink and line art`. The algorithm was
  checked against the previous book's draw, which it reproduces.
* The front cover is 6 x 9 in trim with 0.125 in bleed (i.e. 2:9 2:3 at 300 dpi),
  full bleed, paper ground, no spine and no page edges. The plate is drawn in
  TikZ: a claim box for a function with an ensures clause, an arrow to a record of
  obligations with two ticked goals and one open, the kernel line, a lemma rail,
  and the counts of the book (30 chapters, 51 sources, 72 listings).
* The back cover carries the tagline, the title, three blurb paragraphs, the
  seven parts, what is in the back, and the foot block with the ISBN-free imprint,
  the DOI and the repository.
* Both covers read `source/identity.tex` and compile in two XeLaTeX passes,
  because the page anchors resolve on the second. The covers are vector: no raster
  art, no generated image.
* The cover states the counts; the manuscript gate reads the covers and fails if
  the counts there are not the counts of the repository.

## Reconciliation of the counts

* 30 chapters, 7 parts, 30 solution files, 51 sources (29 repository, 22 other),
  72 listings over 34 files, 26 first programs, 58 program crates, 5 examples,
  84,437 words in the chapters. The numbers the cover states are held against the
  repository by the gate; the word count is written into the colophon by the page
  count loop of `build.sh`.

## Open, and deliberately left open

* Whether a proof is worth the review is a judgement the book does not make for
  the reader; Chapter 26 gives the questions and the checklist, and stops there.
* What is missing from the language is the repository's own list, read in
  Chapter 30 and not augmented with the author's wishes.
* The community's tools change weekly; the book names them as they stood in
  December 2026 and says so.
