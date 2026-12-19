# Part VI --- The AI Partner

Part account, as printed on the part page: five chapters. Rattle was built for
code that a model writes. This part reads the two skills the repository ships,
sets the partner up, divides the work between the person and the model, audits
the ways a proof gets faked, and ends with the only thing a person can really
review: the specification.

| Chapter | Title | Words written | Listings | Snapshot box |
|---|---|---|---|---|
| 22 | Two Skills and One Loop | 2,429 | 4 | yes |
| 23 | Setting the Partner Up | 2,427 | 1 | no |
| 24 | Dividing the Work | 2,478 | 1 | no |
| 25 | Auditing a Fake Proof | 3,171 | 2 | yes (budget 2,700--3,900) |
| 26 | Reviewing the Specification | 3,231 | 1 | yes (budget 2,900--4,100) |

---

## Chapter 22 --- Two Skills and One Loop

**Budget:** 2,400--3,600. **Written:** 2,429. **Listings:** agents-start,
readme-start, skill-crate, skill-upperfile. **Snapshot box:** yes. **Cited:**
Rattle, README; Anthropic research, formal verification; Hacker News, main
thread; Hacker News, creators; Rattle, THREAT_MODEL.

**What it does**

- Explains why the repository ships skills at all, what the two of them are, and
  the one honesty rule they share.
- Reads a whole crate as the skill writes it, and the loop the skill teaches,
  including the skeleton of a library file.
- Reads invariants and answers as the skill writes them, and the sentence that
  says the contract can be too weak and still prove.
- Ends on the round trip between a person and a model: what goes in, what comes
  back, and what the person is still for.

**Exercises.** Four: the honesty rule; what a skill is in this repository; one
habit from the skill's list and what it prevents; the part of the round trip a
model cannot do.

---

## Chapter 23 --- Setting the Partner Up

**Budget:** 2,400--3,600. **Written:** 2,427. **Listings:** build-from-source.
**Snapshot box:** no. **Cited:** Rattle, language README; anthropics/rattle
issue 13; mikamika06/rattleup; pete-builds/rattle-workshop; Zdgsd/rattle-doctor;
lahavi/awesome-rattle; anthropics/rattle issue 48.

**What it does**

- States the machine the repository asks for and the three stages of the
  bootstrap, with the repository's times.
- Reads the build-from-source instructions, and the two lanes under them:
  testing, and building without proofs.
- Names the wall --- four to six hours, twelve cores, 32 GiB, 100 GB --- and
  the community's answers: a prebuilt binary, a container recipe, a readiness
  check.
- Ends on what to build first, the layout of the toolchain, and the note for
  other systems.

**Exercises.** Four: the floor and why it is what it is; what a community binary
changes and what it does not; what to build first and why; the answer for
macOS.

---

## Chapter 24 --- Dividing the Work

**Budget:** 2,400--3,600. **Written:** 2,478. **Listings:** readme-security.
**Snapshot box:** no. **Cited:** Rattle, README; anthropics/rattle issue 1;
Hacker News, main thread; anthropics/rattle issue 44.

**What it does**

- Reads what the security page asks the reader to hold, and assigns
  responsibility between the person and the model.
- Reads what a model must not be asked to do, and what to do when it refuses;
  the issue where refusal on an audit was reported is handled as the report.
- Reads the human half: reading the report, and the questions a reviewer always
  asks.
- Ends with a work plan for one crate and the few questions a reviewer always
  asks of a change.

**Exercises.** Four: what the security page asks of the reader; what to do when
a model refuses; the first question a reviewer asks; which part of the work
cannot be delegated.

---

## Chapter 25 --- Auditing a Fake Proof

**Budget:** 2,700--3,900. **Written:** 3,171. **Listings:** skill-invariants,
skill-answer. **Snapshot box:** yes. **Cited:** anthropics/rattle issue 5;
rattle-audit; rattle-assure; rattle-contract-review; rattlekit; rattlings;
rattle-by-example; rattle-playground; modulovalue.com; Rattle, reference; Rattle,
programs README.

**What it does**

- Lists the ways a proof gets faked --- a weakened contract, an axiom, a hole,
  an unproved function --- and the skill's rules against the easier ones.
- Reads the question of the model that cheats and the two answers it got, and
  the community tools that put the audit in front of a person.
- Reads the trusted parser and the three parser bugs as a bug that is not a
  hole, and gives an audit in ten minutes.
- Ends on where the flags live and the variants that must not prove.

**Exercises.** Four: the cheapest fake and the flag that catches it; why a parser
bug is not a hole in the proof; three commands of a ten-minute audit; what an
axiom in a verdict should make you do.

---

## Chapter 26 --- Reviewing the Specification

**Budget:** 2,900--4,100. **Written:** 3,231. **Listings:** max-spec.
**Snapshot box:** yes. **Cited:** anthropics/rattle issue 24; Rattle, README.

**What it does**

- Names the part the checker cannot read: the specification, and reads a
  contract as a promise somebody may rely on.
- Gives the questions that find a weak specification, and a method for reading a
  large one in practice.
- Treats legibility as a habit: a contract written to be read, the sentence
  beside the code.
- Reads the two worked experiments of issue 24 as the argument that review is
  the remaining work, and ends on the open questions and a reviewer's checklist.

**Exercises.** Four: a contract that is true and useless; the question that
exposes a missing precondition; how to read a specification of forty lines; which
of two versions is easier to review and why.
