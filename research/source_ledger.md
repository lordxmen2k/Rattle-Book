# Source ledger

One row per source cited in the book. The master file is
research/sources.tsv; this file and the printed Sources chapter at
the back of the book are generated from it by build/gen_sources.py,
so they cannot disagree.

The repository rows are files of snapshot/rattle/, held at commit
3237c1496bb7566637d2bacf51c67d8c984d4e56. The generator checks that
each named path exists in the snapshot. The other rows are pages that
were read on 18 December 2026, or registered works identified by DOI.

## Repository at commit 3237c149

| # | File | Title | What it supports |
|---|---|---|---|
| 1 | AGENTS.md | Working with this repository | Read the matching skill before you write, and build the compiler first. |
| 2 | README.md | The Rattle repository README | The goals, the demos, the security considerations and the open questions of the release. |
| 3 | antt/README.md | AnTT: the proof assistant | What AnTT is, its trusted base and how to read a proof file. |
| 4 | antt/docs/primer.md | AnTT: a primer for an agent that writes proofs | The long primer on AnTT: the commands, the language, the pitfalls. |
| 5 | rattle/README.md | Rattle: the language folder | How the compiler works, how it bootstraps, its limitations and the build instructions. |
| 6 | rattle/compiler/backend/README.md | The backend | The backend takes MIR to an executable. |
| 7 | rattle/compiler/backend/abi/ffi/README.md | Calling C and Rust | Foreign calls take their contract as an axiom. |
| 8 | rattle/compiler/backend/refinement/README.md | What the compiler proves | The theorem that carries contracts to the bytes of the executable. |
| 9 | rattle/compiler/proving/derivation/README.md | Derivations | The typing rules that prove a typed body; nothing here is trusted. |
| 10 | rattle/compiler/proving/proof-terms/README.md | Proof terms | How a derivation becomes goals and a proof; AnTT checks the proof. |
| 11 | rattle/compiler/proving/statements/README.md | Contracts: the statement language | A contract is one spec; the other clauses are sugar for it. |
| 12 | rattle/docs/BY_HAND.md | A proof by hand | Separation-logic proofs of code that follows a raw pointer. |
| 13 | rattle/docs/GUIDE.md | A guide to Rattle | The short guide: crates, contracts, proofs, the language and what is missing. |
| 14 | rattle/docs/MACROS.md | Contracts in macros | Provisional rules for contracts inside macros. |
| 15 | rattle/docs/REFERENCE.md | Rattle reference | The detailed rules and the edge cases the guide leaves out. |
| 16 | rattle/docs/THREAT_MODEL.md | Threat model | The trusted base, the known holes and the assumptions of the proof. |
| 17 | rattle/docs/THREAT_MODEL_DETAILS.md | Threat model: the details | The long form of the threat model, with the lists behind it. |
| 18 | rattle/examples/chunks/README.md | Parallel work on chunks | Parallel work on chunks of a slice and the postcondition for every chunk. |
| 19 | rattle/examples/exprc/README.md | A Verified Compiler in Rattle | The compiler from a small expression language to x86 executables and its theorem. |
| 20 | rattle/examples/ray_tracer/README.md | A Verified Ray Tracer | The rendering equation, the two implementations and the comparison with Embree. |
| 21 | rattle/examples/rounding/README.md | Correctly rounded f32 functions | Seventeen float functions proved nearest to the real value. |
| 22 | rattle/examples/zlib/README.md | A Verified zlib in Rattle | The three implementations, the shared specification and the measurements. |
| 23 | rattle/library/core/README.md | core: the library every crate gets | What core contains and how to read a contract from it. |
| 24 | rattle/library/std/README.md | std: the library for programs with an operating system | What std contains and what a program must list. |
| 25 | rattle/tests/dialect/README.md | The Rust dialect | What changes in the Rust dialect. |
| 26 | rattle/tests/first_programs/README.md | First programs | The 26 programs in the Rust dialect, and what their verdicts say. |
| 27 | rattle/tests/programs/README.md | The programs | The smaller verified programs and the variants that must not prove. |
| 28 | skills/antt/SKILL.md | AnTT, the AnTT skill | The AnTT skill: the other half of the model's instructions. |
| 29 | skills/rattle/SKILL.md | Writing and proving Rattle | The Rattle skill: the model's work loop, its rules and what it must not do. |

## Other records

| # | Source | Identifier | What it supports |
|---|---|---|---|
| 1 | Anthropic (2026). *LLMs are making formal software verification feasible at a much larger scale*. Anthropic research, 22 October 2026. | url:https://www.anthropic.com/research/formal-verification | The 123 library experiment, the bugs found, and the limitations. |
| 2 | EuanSmith2 (2026). *rattle-assure: reports what a project's proofs rest on*. GitHub, December 2026. | url:https://github.com/EuanSmith2/rattle-assure | A community tool that reports unproved functions, axioms and FFI. |
| 3 | Hacker News (2026). *Anthropic's Rattle Language*. news.ycombinator.com, 17-18 December 2026. | url:https://news.ycombinator.com/item?id=50953345 | The main discussion of the release. |
| 4 | Hacker News (2026). *Questions answered by the creators*. news.ycombinator.com, 17-18 December 2026. | url:https://news.ycombinator.com/item?id=50954454 | The creators on the design and on releasing early. |
| 5 | TheTradoor (2026). *rattle-contract-review: extracts contracts with Rattle's own parser and diffs them between commits*. GitHub, December 2026. | url:https://github.com/TheTradoor/rattle-contract-review | A community tool that diffs contracts across commits. |
| 6 | XenoSpectrum (2026). *Anthropic releases Rattle, a formally verified language*. xenospectrum.com, December 2026. | url:https://xenospectrum.com/en/anthropic-rattle-verified-zlib/ | A close reading of the zlib demonstration. |
| 7 | Zdgsd (2026). *rattle-doctor: can your machine run Anthropic's Rattle?*. GitHub, December 2026. | url:https://github.com/Zdgsd/rattle-doctor | A readiness check for the bootstrap. |
| 8 | anthropics/rattle issue 1 (2026). *Fable 5.2 Safeguards triggering on inspecting the repo*. GitHub, December 2026. | url:https://github.com/anthropics/rattle/issues/1 | Models refusing to audit the repository as a cyber task. |
| 9 | anthropics/rattle issue 13 (2026). *Will official rattlec binaries support reproducible builds? Just trying to set expectations*. GitHub, December 2026. | url:https://github.com/anthropics/rattle/issues/13 | The bootstrap wall and the request for prebuilt binaries. |
| 10 | anthropics/rattle issue 24 (2026). *Some problems with the language and its purpose, mainly around reviewing specs*. GitHub, December 2026. | url:https://github.com/anthropics/rattle/issues/24 | The review-of-specifications argument, with two worked experiments. |
| 11 | anthropics/rattle issue 44 (2026). *rattle.wiki, The unofficial community document website is under construction*. GitHub, December 2026. | url:https://github.com/anthropics/rattle/issues/44 | The unofficial community documentation effort. |
| 12 | anthropics/rattle issue 48 (2026). *Add first-class support for macOS and other Unix-like systems*. GitHub, December 2026. | url:https://github.com/anthropics/rattle/issues/48 | The request for macOS support and the answer that says use a Linux VM. |
| 13 | anthropics/rattle issue 5 (2026). *Did a model ever try to cheat a proof?*. GitHub, December 2026. | url:https://github.com/anthropics/rattle/issues/5 | The question of the model that weakens the contract. |
| 14 | dhruvildarji (2026). *rattle-audit: lists what a person still has to review in a proved program*. GitHub, December 2026. | url:https://github.com/dhruvildarji/rattle-audit | A community auditor for the review surface. |
| 15 | fkodom (2026). *rattlings: small rustlings-style exercises for reading and writing Rattle*. GitHub, December 2026. | url:https://github.com/fkodom/rattlings | Exercises not yet checked by the compiler. |
| 16 | lahavi (2026). *Awesome Rattle: a curated list of resources, guides, and tools*. GitHub, December 2026. | url:https://github.com/lahavi/awesome-rattle | The community index of the release's first days. |
| 17 | mikamika06 (2026). *rattleup: prebuilt binaries, an installer and a Docker image for Rattle*. GitHub, December 2026. | url:https://github.com/mikamika06/rattleup | Unofficial binaries built from the same commit. |
| 18 | mikamika06 (2026). *rattle-by-example: a guide site with annotated examples*. GitHub, December 2026. | url:https://github.com/mikamika06/rattle-by-example | A community guide site. |
| 19 | mikamika06 (2026). *rattle-playground: an unofficial online playground for Rattle*. GitHub, December 2026. | url:https://github.com/mikamika06/rattle-playground | An online playground whose compiler adapter is not yet attached. |
| 20 | modulovalue (2026). *Three bugs in Anthropic's verified Rattle parser*. modulovalue.com, December 2026. | url:https://modulovalue.com/blog/bugs-in-a-verified-parser/ | Valid programs the proved parser rejects, because the grammar of the surface language is trusted. |
| 21 | ohernandezdev (2026). *rattlekit: editor support and a linter for Rattle*. GitHub, December 2026. | url:https://github.com/ohernandezdev/rattlekit | Editor support that shows proof goals as diagnostics. |
| 22 | pete-builds (2026). *rattle-workshop: a tested container recipe for bootstrapping the compiler*. GitHub, December 2026. | url:https://github.com/pete-builds/rattle-workshop | A container route through the bootstrap. |

51 sources: 29 files of the pinned repository and 22 other records.
