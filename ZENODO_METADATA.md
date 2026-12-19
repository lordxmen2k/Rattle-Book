# Zenodo metadata

Paste these fields into the Zenodo deposit for this book. The DOI reserved for
the deposit is 10.5281/zenodo.25404420.

**Title**

Rattle: A Beginner's Book of Proofs — How to write software that proves it does
what it says, alone or with an AI partner

**Authors**

Gerald Enrique Nelson Mc Kenzie

**Affiliation**

Tico Internet LLC

**Publication date**

2026 (First Edition); facts current as of December 2026.

**Resource type**

Book (PDF).

**Licence**

Apache License 2.0.

**DOI**

10.5281/zenodo.25404420

**Language**

English (British spelling).

**Description**

A beginner's book about the claim a proof makes. Rattle is a programming
language in which a function carries a contract, the compiler turns the contract
into proof obligations, and a proof checker called AnTT accepts the program only
if the contract has been proved for every input, not only for the inputs that
were tried. Anthropic PBC released it on 17 December 2026 as a research preview.
The book starts at the first line of the first program and ends with a project
taken to a verified build, alone or with an AI partner, and it assumes a reader
who has written small programs and has never written a proof.

It teaches how to read a specification, how a proof obligation is closed, what
the verdict does and does not say, and what the person is still for when a model
writes the code and the proofs. Part V works the repository's own programs end
to end: a vector and a queue, a counter whose lock is proved deadlock-free, the
first programs folder, a verified compiler, a verified zlib, a verified ray
tracer, parallel chunks and seventeen correctly rounded float functions. Part VI
is about the model as a partner: the two skills the repository ships, setting it
up, dividing the work, auditing a fake proof, and reviewing the only thing a
person can really review, the specification. Part VII is for working alone, a
playbook for one project, the trusted base end to end, and what is still
missing.

Thirty chapters in seven parts, with exercises in every chapter and solutions in
Appendix B. Every code listing is taken, unaltered, from the Rattle repository
at one commit (3237c1496bb7566637d2bacf51c67d8c984d4e56, 17 December 2026), and
each is printed with the path of the file and the line range it is a slice of;
Appendix C lists the files and their SHA-256. Each of the fifty-one sources is
cited in the text and printed with its identifier. Rattle and AnTT were created
at Anthropic by Sujay Jayakar, Ben Driscoll and Rohan Yadav; the Rattle
repository is Copyright 2026 Anthropic PBC and licensed under the Apache License,
Version 2.0. This book is an independent work: it is not written, reviewed or
endorsed by Anthropic, and it is an introduction to a research preview, not a
claim that a verified program is fit for any particular purpose. The book never
reports a run of its own.

**Keywords**

Ten generic: software verification; formal methods; proof assistants; program
specification; static analysis; programming languages; type systems; contracts;
AI-assisted programming; textbooks.

Ten specific to this book: Rattle (Anthropic); AnTT proof assistant; Rust
dialect; statement language; proof obligations; loop invariants; trusted base;
separation logic; verified zlib; reviewing a specification.

## The intake form, field by field

The book intake form asks for a title, a description, and keywords. The bold
marks below are in the description text as it is pasted; the description field
accepts Markdown. The important word is **proof**, and the important sentences
are bolded below.

### Title

Rattle: A Beginner's Book of Proofs — How to write software that proves it does
what it says, alone or with an AI partner

### Description

Rattle: A Beginner's Book of Proofs is a beginner's book about the claim a proof
makes, and about Rattle, the formally verified programming language that
Anthropic PBC released on 17 December 2026. It begins at the first line of the
first program and ends with a project taken to a verified build, alone or with an
AI partner: what a proof is and is not, the Rust dialect, contracts, the proof
record and the loop that closes it, a by-hand proof and the price of an axiom,
the repository's own programs — a vector, a queue, a counter with a proved lock,
a verified compiler, a verified zlib, a verified ray tracer — the two skills the
repository ships for a model, dividing the work between a person and a model,
auditing a fake proof, the review of a specification, the trusted base end to
end, and what the repository says is still missing.

The book's rule is **proof**: every code listing is taken, unaltered, from the
Rattle repository at one commit and printed with its path and line range;
**what a program prints or a verdict says is the repository's claim, named as
such — the book never reports a run of its own**; and every one of the fifty-one
sources is cited in the text and printed with its identifier. **Where the
repository does not say, the book says that it does not say.** Thirty chapters in
seven parts, exercises in every chapter, solutions in Appendix B. Apache License
2.0.

### Keywords — ten generic

1. software verification
2. formal methods
3. proof assistants
4. program specification
5. static analysis
6. programming languages
7. type systems
8. contracts
9. AI-assisted programming
10. textbooks

### Keywords — ten specific to this book

1. Rattle (Anthropic)
2. AnTT proof assistant
3. Rust dialect
4. statement language
5. proof obligations
6. loop invariants
7. trusted base
8. separation logic
9. verified zlib
10. reviewing a specification

**Related identifiers**

* Is supplement to code: https://github.com/lordxmen2k/Rattle-Book
* References: the 51 sources listed in the Sources chapter of the book and in
  `research/source_ledger.md` of the repository; the Rattle repository at
  commit 3237c1496bb7566637d2bacf51c67d8c984d4e56
  (https://github.com/anthropics/rattle), Copyright 2026 Anthropic PBC, Apache
  License 2.0.

**Notes**

The repository holds the book's LaTeX source, its covers, the snapshot of the
Rattle repository that it quotes, the source ledger, the listing manifest, the
gate and the generators; the build is reproducible from it with `./build.sh`.
The book is an independent work and is not written, reviewed or endorsed by
Anthropic.