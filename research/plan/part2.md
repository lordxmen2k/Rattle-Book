# Part II --- Before the Proof: the Language

Part account, as printed on the part page: five chapters. The surface of Rattle
is Rust-like, and a first program proved in the Rust dialect carries a verdict
that says only that it is safe. This part reads the language at the pace of that
program: what the verdict does and does not say, the arithmetic operators that
each demand a proof, ownership and linearity, the types and traits, and the four
folders of a crate. By the end you can read any file of the repository's 26
first programs and say what it guarantees.

| Chapter | Title | Words written | Listings | Snapshot box |
|---|---|---|---|---|
| 5 | A First Program in the Rust Dialect | 2,960 | 4 | no |
| 6 | What the Verdict Says | 2,814 | 3 | no |
| 7 | Operators That Ask for a Proof | 2,850 | 2 | no |
| 8 | Ownership, Linearity, and Use Once | 2,647 | 3 | no |
| 9 | Types, Traits, and the Folders of a Crate | 2,762 | 3 | yes |

---

## Chapter 5 --- A First Program in the Rust Dialect

**Budget:** 2,400--3,600. **Written:** 2,960. **Listings:** dialects-header,
freq-main, rpn-tokenize, hello-main. **Snapshot box:** no. **Cited:** First
programs, README; Rattle, guide; Rattle, reference; Rattle, std README; Rattle,
AGENTS.md.

**What it does**

- Shows one line that compiles in both Rust and Rattle and says why the
  compilers differ on it.
- Reads the dialect's own fine print: what the repository's dialect folder
  changes, and what it keeps, including the note on the borrow checker.
- Reads the first program the repository offers, a second to show the shape of a
  verdict, and a smallest program --- three programs, three sizes of claim.
- Ends with a checklist for reading a dialect program and where the dialect
  ends.

**Exercises.** Four: which line differs and why; what the verdict on `hello` says;
the smallest program with a contract; which of two programs the dialect would
reject before proving.

---

## Chapter 6 --- What the Verdict Says

**Budget:** 2,400--3,600. **Written:** 2,814. **Listings:** programs-claims,
programs-limits, programs-variants. **Snapshot box:** no. **Cited:** Rattle,
reference; Rattle, tests/programs/README.md; Rattle, ffi README.

**What it does**

- Reads the table of programs with its exits and its must-not-prove column, and
  explains why the second column is the one that teaches.
- States what main's contract claims and the claims the programs do not make.
- Reads the verdict on a program that panics, the axioms printed beside a
  verdict, and the mark whose clause is stronger.
- Ends on exit status and the quiet build: what a reader sees when nothing is
  wrong, and what to do when the output is empty.

**Exercises.** Four: why a must-not-prove row is a test of the prover; what an
axiom beside a verdict changes; the exit status of a refused claim; which
variant proves and why.

---

## Chapter 7 --- Operators That Ask for a Proof

**Budget:** 2,400--3,600. **Written:** 2,850. **Listings:** vec-at, vec-push.
**Snapshot box:** no. **Cited:** Rattle, guide; Rattle, derivation README;
Rattle, README; Rattle, reference.

**What it does**

- Reads the two ways the dialect treats an overflow: one that asks for a proof
  and one that asks to be told it is intended.
- Shows where the obligations come from --- the derivation rules, not the
  programmer's conscience --- and what the clause that moves a debt says.
- Reads an obligation the body must pay and shows the arithmetic proof that
  pays it.
- Ends on floating point and NaN: why a comparison is not the same question as
  an integer inequality, and how to read a goal about an operator.

**Exercises.** Four: the clause that turns an obligation into a precondition;
which of two additions asks for a proof; why NaN breaks a total order; the goal
a `+` on unconstrained inputs leaves.

---

## Chapter 8 --- Ownership, Linearity, and Use Once

**Budget:** 2,400--3,600. **Written:** 2,647. **Listings:** guide-linearity,
vec-model, score-trait. **Snapshot box:** no. **Cited:** Rattle, reference;
Rattle, guide; Rattle, core README.

**What it does**

- Reads "one owner, many readers" closely and names the three kinds of type the
  dialect distinguishes.
- Shows what a value owns, and reads a trait whose meaning exists only in
  ghost code --- the model of a container.
- Explains borrowing that changes a value, how a loan ends, and where the
  borrow checker's trust stops: raw pointers.
- Ends on consuming a value once and the allocation contract an owned buffer
  carries.

**Exercises.** Four: which of two functions moves a vector; what a model trait
adds to a type; where the borrow checker stops and a proof file begins; the
contract an allocation must satisfy.

---

## Chapter 9 --- Types, Traits, and the Folders of a Crate

**Budget:** 2,400--3,600. **Written:** 2,762. **Listings:** guide-crate-bazel,
std-ideas, guide-missing. **Snapshot box:** yes. **Cited:** Rattle, reference.

**What it does**

- Lays out the four folders of a crate and the one build rule that ties them
  together.
- Reads what the crate root may say, and how types, generics and traits are
  used when there is no monomorphization.
- Walks the standard library's shelves and the contracts of the second year
  that sit on traits.
- Ends with the guide's own list of what is missing, read as a map of the
  language's edge.

**Exercises.** Four: which folder the build rule reads first; what a crate root
may not contain; why generic code without monomorphization needs a ghost model;
one item from the missing list and what it blocks.
