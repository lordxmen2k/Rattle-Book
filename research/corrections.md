# Corrections, rejected claims and decisions

This file records what the book checked against the repository, what it refused
to say, and the mistakes that were found and fixed while it was written. A wrong
citation, or a sentence that attributes a run to the author, is worse than a
missing one: it cannot be caught by a reader who trusts the book.

## How a source resolves

Every ledger row in `research/sources.tsv` carries an identifier of one of two
kinds, and the kind matters.

* **Repository row** (`repo:PATH`): the source is a file of the Rattle
  repository at the pinned commit
  `3237c1496bb7566637d2bacf51c67d8c984d4e56` (commit date 17 December 2026;
  snapshot taken 18 December 2026). The snapshot in `snapshot/rattle/` holds
  the file, so the row can be checked without the network, and the line ranges
  in `research/listings.tsv` are line ranges of that copy.
* **Other row** (`url:...` or an issue, a thread, a page): the source is
  outside the repository --- the announcement page, two Hacker News threads, the
  GitHub issues, the community projects, the parser write-up and the
  XenoSpectrum article. These are cited for what their own pages say: their
  existence, their authors' claims, the dates given there. The book quotes no
  sentence from any of them.

There are 51 rows: 29 repository rows and 22 others. Every one is cited at least
once in the text, and the manuscript gate fails if a row is uncited or a cited
title is not in the ledger.

## Claims read from the snapshot, and where

| Claim the book makes | File it was read from |
|---|---|
| Rattle is a research preview: not maintained, not accepting contributions, not security audited, x86-64 Linux only, no official binaries | `README.md` (root); `rattle/README.md` |
| The bootstrap takes four to six hours on twelve cores and 32 GiB; `./bootstrap.sh build/rattle` about 45 minutes; the tests about 90 and 45 minutes; 100 GB of disk | `rattle/README.md` |
| The release has one commit, "Initial release", and three stages of bootstrap | `rattle/README.md`; `research/listings.tsv` (bootstrap-stages) |
| The first programs folder holds 26 programs, six of which panic | `rattle/tests/first_programs/README.md`; counted from the snapshot |
| There are 58 program crates and 5 examples in the snapshot | counted by `build/gen_snapshot.py`; printed in Appendix C |
| The trusted base, its rows, the known holes, and the attacks on the kernel, the elaborator and the prover | `rattle/docs/THREAT_MODEL.md`; `rattle/docs/THREAT_MODEL_DETAILS.md` |
| A by-hand proof is separation logic over a script of steps; the tool has four stated gaps | `rattle/docs/BY_HAND.md` |
| A foreign call's contract is an axiom, printed beside the verdict | `rattle/compiler/backend/abi/ffi/README.md` |
| The refinement statement and its limits | `rattle/compiler/backend/refinement/README.md` |
| zlib's specification is tested against zlib and not proved equal to it | `rattle/examples/zlib/README.md` |
| Seventeen correctly rounded float functions, with 31 misses listed | `rattle/examples/rounding/README.md` |
| The two skills share one honesty rule | `skills/rattle/SKILL.md`; `skills/antt/SKILL.md` |

Where the snapshot does not say a thing, the book says that it does not say. The
counts in prose --- 30 chapters, 7 parts, 51 sources, 72 listings, 84,437 words
--- are counted by the gate or by the build, not by hand.

## Claims the book refuses to make

* **That the author ran Rattle.** Rattle cannot be built here: this environment
  has no Bazel and no Rust toolchain, and four cores against the bootstrap's
  floor of twelve. Every sentence about output, verdicts, timings and prints is
  the repository's claim, with the document named. There is no sentence of the
  form "we ran", and the writing brief forbids one.
* **That the proof is a proof of the hardware, the operating system or the
  compiler's own front end.** The book takes the trusted base from the threat
  model, row by row, and says what a bug in each row could do.
* **That a community tool is part of the project.** `rattleup`,
  `rattle-workshop`, `rattle-doctor`, `rattlings`, the audit and
  review tools, the editor support, the playground and the guide sites are the
  work of named individuals, built from the same commit. They are described as
  unofficial every time.
* **That the dialect is Rust.** The repository's own folder is
  `rattle/tests/dialect/` and calls the surface language *the Rust dialect*; it
  is Rust-like and rejects or changes Rust habits. The book calls it the Rust
  dialect, and calls the language Rattle.
* **That the project offers binaries.** It does not, and the issue asking for
  reproducible official builds is cited as the request it is.

## Corrections made while writing

* **Credits.** The front matter now names Sujay Jayakar, Ben Driscoll and Rohan
  Yadav, with Anthropic PBC as the corporation that released the language, and
  says in the same paragraph that the code comes from the Rattle repository at the
  pinned commit. The gate checks for the three names and for Anthropic.
* **Two sources were in the ledger and cited nowhere.** *Parallel work on
  chunks* and *Correctly rounded f32 functions* had rows of their own and no
  citation in the text. Both are now cited in Chapter 21, where the
  demonstrations are read.
* **Chapters below the word floor.** Several chapters came in under the floor of
  2,400 words at their first pass of the gate and were extended from repository
  material --- a section read from the snapshot, not filler. Chapter 24 was
  furthest below, at 2,056 words, and gained the section on the questions a
  reviewer always asks.
* **Snapshot boxes.** The chapters the plan marks as needing a snapshot box did
  not all carry one at first (among them 25, 26 and 30). Each now names the
  repository path, the commit, and what the file states.
* **Cross-references to chapters 1--9 in the glossary.** These were written
  `\ref{ch:N}` for a single digit while the labels are `\label{ch:0N}`, so
  the references were dangling. The manuscript gate now checks for dangling
  references and passed after the fix.

## A defect the checks let through (fixed, then closed in the check)

`build/check_listings.py` compared each `.md` listing with the snapshot without
applying the two transforms that `build/gen_listings.py` applies when it
generates the listing: stripping Markdown marks, and wrapping at 72 columns. The
check therefore failed on every `.md` slice even though the generated listing
was correct, and a real difference would have been buried in those failures.
The check now applies `clean_markdown` and `wrap` before comparing, and reports
`listings: 72 slices match the snapshot`.

`\idx{term}` is silent: it writes to the index and prints nothing. A sentence of
the form "the invariant`\idx{invariant}` is ..." prints the word; one of the form
"the `\idx{invariant}` is ..." loses it. The gate now flags an entry preceded
by a function word when the term is not printed beside it, and the places where
the word had been swallowed were repaired beside it.

## Decisions about the book itself

* **The snapshot rather than the repository.** The code listings are slices of
  one commit, so that a reader with this repository can check every line without
  the network and without knowing which day they read it. If the upstream
  repository moves, the pinned commit is what the book describes, and Chapter 30
  says how to check the book against the repository as it stands.
* **The DOI lives in one file.** `10.5281/zenodo.25404420` appears in
  `source/identity.tex` and nowhere else in the source; the front matter, the
  back matter and both covers read it from there.
* **Facts current as of December 2026.** The date is `\bookFacts` in the same
  file, and the book states it where it states its facts.
