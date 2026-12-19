# Part III --- Contracts

Part account, as printed on the part page: four chapters. A contract is a
promise written in a language that never runs: requires and ensures, in AnTT.
This part teaches the vocabulary a beginner needs to read one, the shape of a
specification, and the habit of turning a contract back into an English sentence
--- which is the skill the part on review depends on.

| Chapter | Title | Words written | Listings | Snapshot box |
|---|---|---|---|---|
| 10 | A Promise That Never Runs | 2,511 | 4 | yes |
| 11 | Reading a Specification | 2,699 | 1 | no |
| 12 | Clauses, Sugar, and the One Spec Beneath | 2,498 | 3 | yes |
| 13 | Saying It in English | 2,654 | 2 | no |

---

## Chapter 10 --- A Promise That Never Runs

**Budget:** 2,400--3,600. **Written:** 2,511. **Listings:** guide-contracts,
statements-spec (three slices). **Snapshot box:** yes. **Cited:** Rattle,
statements README.

**What it does**

- Reads the sentence beside a signature and says what makes it different from
  the code below it: it never runs.
- Introduces the clauses a reader meets first --- requires and ensures --- and
  explains why a contract is one specification rather than a list of clauses.
- Reads a mark, written out as a specification, and the limits on what a call
  may do and what it may change.
- Ends on what a clause cannot say, so the reader knows where the specification
  language stops.

**Exercises.** Four: turn a requires/ensures pair into an English sentence; why
a contract cannot call the function it describes; what the "only" clause limits;
a promise no contract of this shape can state.

---

## Chapter 11 --- Reading a Specification

**Budget:** 2,400--3,600. **Written:** 2,699. **Listings:** max-spec.
**Snapshot box:** no. **Cited:** Rattle, statements README; AnTT skill.

**What it does**

- Reads the specification of one function, the maximum of a slice, term by term
  and in the order a reader meets the terms.
- Gives the short form of AnTT a beginner needs, including the fact that
  definitions are shut until opened.
- Distinguishes the two kinds of natural number in the language of statements
  and shows how the contract's own definition is shaped.
- Ends on the vocabulary of lists in specifications, a recursive specification
  with its lemma, and the questions a reader of a contract should ask.

**Exercises.** Four: which definition is in scope and why; read the maximum
specification aloud; rewrite a recursive definition as a sentence; the question
to ask about a `List` in a contract.

---

## Chapter 12 --- Clauses, Sugar, and the One Spec Beneath

**Budget:** 2,400--3,600. **Written:** 2,498. **Listings:** statements-limit,
macros-contract, statements-limit. **Snapshot box:** yes. **Cited:** Rattle,
reference; Rattle, statements README; Rattle, skill; Rattle, MACROS.md.

**What it does**

- Shows that the many clauses a reader meets are sugar for one specification,
  and names the sugar a beginner meets in the guide and the reference.
- Reads a clause that carries a name, ghost parameters, and the clauses that
  talk about ending, panicking and cancellation.
- Reads a trait's clauses on the trait, and the clauses that talk about raw
  memory.
- Ends on contracts written by macros, which are provisional rules, and the
  reference's own list of limits.

**Exercises.** Four: expand one clause into the specification beneath it; what
a ghost parameter makes checkable; which clause a panic must satisfy; the
provisional status of a macro contract and what follows for a reader.

---

## Chapter 13 --- Saying It in English

**Budget:** 2,400--3,600. **Written:** 2,654. **Listings:** vec-at-mut,
vec-invariants. **Snapshot box:** no. **Cited:** Rattle, THREAT_MODEL.md;
Rattle, guide; Rattle, skill; anthropics/rattle, issue 24.

**What it does**

- Establishes the reviewer's job as reading a contract back as a sentence and
  asking whether the sentence is the one that was wanted.
- Gives the four parts of such a sentence --- the inputs, the conditions, the
  promise, the frame --- and uses them on a mutable accessor and on the marks.
- Reads an invariant aloud and the two clauses of a stack.
- Ends on the reasons a reading goes wrong and on the point of the exercise:
  the sentence is tested, not the code.

**Exercises.** Four: write the sentence for a mutable accessor; name the part
of a sentence that is missing; read an invariant aloud; which reading a
specification is too weak to rule out.
