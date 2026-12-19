# Part I --- Why a Proof

Part account, as printed on the part page: four chapters. A test is a question
that somebody thought to ask; a proof is an answer for every input. This part
shows the difference with a case in which tests agreed and the specification was
still too weak, says what a proof is and what it is not, gives Rattle in one
page, and states the edge of the claim so that the rest of the book is read with
the right expectations. No compiler is needed.

| Chapter | Title | Words written | Listings | Snapshot box |
|---|---|---|---|---|
| 1 | The Test That Passed | 2,874 | 1 | yes |
| 2 | What a Proof Is, and What It Is Not | 2,795 | 4 | no |
| 3 | Rattle in One Page | 2,698 | 4 | yes |
| 4 | The Edge of the Claim | 2,710 | 6 | yes |

---

## Chapter 1 --- The Test That Passed

**Budget:** 2,400--3,600 (gate). **Written:** 2,874. **Listings:**
threat-guarantee. **Snapshot box:** yes. **Cited:** First programs, README;
Rattle, README; anthropics/rattle, issue 24.

**What it does**

- Opens on a program that passed every test its author wrote, and on the input
  nobody wrote down; names the input and says what the program does with it.
- Separates "the test agreed" from "the promise holds for every input" and
  gives the reason the difference is one of kind, not degree.
- Reads the repository's own guarantee paragraph as the model of an honest
  claim, then sets the price: what a proof costs, in axioms and in review.
- Ends with the arrangement of the book: seven parts, and what each one asks
  of the reader.

**Exercises.** Four: the input the tests missed; a promise stated in English;
what a test can and cannot show; which of two claims the compiler would even
consider.

---

## Chapter 2 --- What a Proof Is, and What It Is Not

**Budget:** 2,400--3,600. **Written:** 2,795. **Listings:** max-code, max-spec,
max-proof-head, max-proof. **Snapshot box:** no. **Cited:** Rattle, README;
Rattle, refinement README; Rattle, THREAT_MODEL.md; AnTT, primer; AnTT skill.

**What it does**

- Reads the four files of the screenshot example --- the code, the contract, the
  head of the proof, the proof --- and says what each one is for.
- States what the proof is not: not a test, not a sample, not a statement about
  the compiler's own code, not a statement about the machine.
- Explains why the checker is small enough to read, and what "small" buys and
  does not buy.
- Ends on the shape of the claim the whole book is about: the code as written,
  against the contract as written, given the trusted base.

**Exercises.** Four: name the four files and what each states; which part of a
proof the kernel checks; a claim a proof does not make; what changes if the
contract changes.

---

## Chapter 3 --- Rattle in One Page

**Budget:** 2,400--3,600. **Written:** 2,698. **Listings:** readme-goals,
bootstrap-stages, getting-started, readme-demos. **Snapshot box:** yes.
**Cited:** Rattle, README; Rattle, rattle/README.md; Rattle, guide;
anthropics/rattle, issue 48; anthropics/rattle, issue 13.

**What it does**

- Lays out the release in one page: the three folders, the goals the authors set
  themselves, and what is in the box.
- Places AnTT in the crate: what it is, what it checks, and what it trusts.
- Describes the dialect that starts without proofs, the build, and the
  three-stage bootstrap with its price: four to six hours on twelve cores and
  32 GiB, no official binaries.
- Ends with what Rattle is not --- not maintained, not accepting contributions,
  not security audited, x86-64 Linux only --- and the two issues where those
  lines were asked about directly.

**Exercises.** Four: the three folders; the bootstrap's stages and floor; what
"not security audited" rules out; the sentence to write on a desk card.

---

## Chapter 4 --- The Edge of the Claim

**Budget:** 2,400--3,600. **Written:** 2,710. **Listings:** threat-trusted,
threat-machine, threat-foreign, threat-holes, threat-bugs. **Snapshot box:** yes.
**Cited:** mikamika06/rattleup; anthropics/rattle, issue 48; anthropics/rattle,
issue 13.

**What it does**

- Reads the threat model as a list of rows and asks of each one what a bug in
  it could do to the claim.
- Sets out the machine the proof believes in, the foreign call and the price of
  an axiom, and the holes the authors already list.
- Reports how the claim has been tested --- the generated programs, the false
  claims fed to the prover, the attacks on the kernel --- as the repository's
  report.
- Names the toolchain edge: x86-64 Linux only, the bootstrap wall, and the
  community's prebuilt binaries as the community's.

**Exercises.** Four: the trusted row that would worry you most; the difference
between an axiom and a hole; the macOS request and the answer; what the
community's binaries do and do not change about the claim.
