# Part VII --- Alone, and After

Part account, as printed on the part page: four chapters. The same loop without
a model; a playbook for taking a project to the end in slices; the trusted base
walked end to end; and what the repository says is still missing. The last
chapter says how to check a pinned book against a repository that has moved.

| Chapter | Title | Words written | Listings | Snapshot box |
|---|---|---|---|---|
| 27 | Alone | 2,423 | 1 | yes |
| 28 | A Playbook for One Project | 2,422 | 1 | no |
| 29 | The Trusted Base, End to End | 3,624 | 1 | yes (budget 2,700--3,900) |
| 30 | What Is Still Missing, and Checking a Pinned Book | 3,198 | 1 | yes (budget 2,800--4,000) |

---

## Chapter 27 --- Alone

**Budget:** 2,400--3,600. **Written:** 2,423. **Listings:** core-ideas.
**Snapshot box:** yes. **Cited:** Rattle, core README.

**What it does**

- Runs the same loop without a model: the work, the pauses, and the two places a
  person is slower and more careful.
- Reads the library every crate gets: the big ideas of `core` and the notation its
  contracts use.
- Reads a contract in the library and the boundary the library admits.
- Ends with a routine for a person at a desk, and the sentence that alone is not
  unaided.

**Exercises.** Four: the two places a person is slower and why that is good; what
a contract in `core` is allowed to assume; one boundary the library admits; the
next step of the routine when a goal refuses.

---

## Chapter 28 --- A Playbook for One Project

**Budget:** 2,400--3,600. **Written:** 2,422. **Listings:** skill-loop.
**Snapshot box:** no. **Cited:** the guide; the Rattle skill.

**What it does**

- Starts where a project should start: the claim before the code, written as one
  sentence and tested by reading it back.
- Gives the shape of a slice and the order of work inside it, from the contract
  to the proof file.
- Covers the two collisions: when the proof fights the code, and when a goal
  refuses --- a short list of five questions.
- Ends on finishing: what "done" means for one crate, and what to leave in the
  repository.

**Exercises.** Four: write the claim for one small program; order the steps of a
slice; the first of the five questions to ask a refusing goal; what to do when the
proof and the code disagree.

---

## Chapter 29 --- The Trusted Base, End to End

**Budget:** 2,700--3,900. **Written:** 3,624. **Listings:** refinement-theorem.
**Snapshot box:** yes. **Cited:** Rattle, THREAT_MODEL_DETAILS; Rattle,
THREAT_MODEL; AnTT, README; Rattle, refinement README; Rattle, README.

**What it does**

- Defines a trusted base and walks the rows of the table: the kernel, the
  elaborator, the hash, the caches, the machine.
- Reads the proof assistant's own base --- the fast kernel and the slow kernel
  verified through Aeneas --- and the statement that carries a proof to bytes.
- Reads the refinement theorem itself, with its limits, and the front end, the
  contract reader and the bootstrap as further trust.
- Covers caches, hashes and the commonest weakness; how the base has been
  attacked; and the holes that remain.

**Exercises.** Four: which row a bug would hurt most and why; what the refinement
statement says about the compiled bytes; why a cache is a trust; one hole the
authors list and what a reader should conclude.

---

## Chapter 30 --- What Is Still Missing, and Checking a Pinned Book

**Budget:** 2,800--4,000. **Written:** 3,198. **Listings:** guide-missing.
**Snapshot box:** yes. **Cited:** Rattle, guide; Rattle, README.

**What it does**

- Reads the list the guide keeps of what is missing, and the open questions the
  repository leaves in the open.
- Gathers the limits of the whole book in one place: what a verdict covers, what
  it takes on trust, and what no proof here says.
- Explains how the book itself is pinned --- the commit, the snapshot, the line
  ranges --- and gives a procedure for checking a pinned book against a repository
  that has moved.
- Ends on what the book does not claim about the repository, who made it, and
  what a reader should take away.

**Exercises.** Four: which missing item blocks a project you have in mind; the
first thing to check when a repository has moved; what the pinned commit lets you
re-derive; the one sentence to keep from the book.
