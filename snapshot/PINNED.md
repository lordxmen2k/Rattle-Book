# The pinned snapshot

Every code listing in this book is taken from the Rattle repository at one
commit. This folder holds the files the book quotes from, so the book can be
built and checked without the network.

| | |
|---|---|
| Repository | https://github.com/anthropics/rattle |
| Commit | 3237c1496bb7566637d2bacf51c67d8c984d4e56 |
| Commit date | 17 December 2026 |
| Licence | Apache License 2.0 |
| Copyright | Copyright 2026 Anthropic PBC |
| Snapshot taken | 18 December 2026 |

Rattle and AnTT were created at Anthropic by Sujay Jayakar, Ben Driscoll and
Rohan Yadav. The repository carries one commit, "Initial release", and states
that it is a research preview, not maintained, not accepting contributions,
and not security audited.

## What is in this folder

The snapshot keeps the documents and examples the book reads and quotes:

- README.md, AGENTS.md, LICENSE and NOTICE from the repository root;
- skills/rattle/ and skills/antt/, the two Agent Skills;
- rattle/README.md and rattle/docs/ (the guide, the reference, the by-hand
  guide, the macro guide and both threat-model documents);
- rattle/tests/first_programs/ (26 programs in the Rust dialect);
- rattle/tests/programs/ (the smaller verified programs, with their specs/
  and proofs/);
- rattle/tests/dialect/README.md and rattle/tests/outside/;
- rattle/examples/ (chunks, exprc, ray_tracer, rounding, zlib);
- rattle/library/core/README.md and rattle/library/std/README.md;
- selected README.md files under rattle/compiler/ (the program logic, the
  proof terms, the backend refinement theorem and the FFI rule);
- antt/README.md and antt/docs/primer.md.

The snapshot leaves out the compiler's source, the standard library's source,
the proof term libraries, the AnTT libraries, the x86 model and the tooling:
they are not quoted in the book. The commit hash named above addresses all of
them.

To refetch the snapshot: sh tools/fetch_snapshot.sh
