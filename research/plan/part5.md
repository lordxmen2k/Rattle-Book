# Part V --- The Examples

Part account, as printed on the part page: four chapters. The repository's own
programs worked end to end: Vec and Queue, a counter whose lock is proved
deadlock-free, the programs of the first folder, and the large demonstrations
--- a verified compiler, a verified zlib, a verified ray tracer. This is where
the book shows what proofs cost and what they buy.

| Chapter | Title | Words written | Listings | Snapshot box |
|---|---|---|---|---|
| 18 | A Vector and a Queue | 2,598 | 3 | yes |
| 19 | A Counter and a Lock | 2,689 | 2 | yes |
| 20 | The First Folder, and the Rust Dialect | 2,773 | 3 | yes |
| 21 | Five Demonstrations at Scale | 3,838 | 7 | yes (budget 2,900--4,100) |

---

## Chapter 18 --- A Vector and a Queue

**Budget:** 2,400--3,600. **Written:** 2,598. **Listings:** vec-pop,
guide-now, guide-invariants. **Snapshot box:** yes. **Cited:** Rattle, programs
README; Rattle, guide.

**What it does**

- Reads the vector's two named clauses for `pop` and says why a function needs two.
- Reads the invariant and the model that the application and its loop carry: a
  `Node` with a ghost model and a loop indexed by a counter.
- Shows the two names by which a proof refers to the old and the new value of a
  variable, and how an invariant is preserved round a loop.
- Ends on the queue: a program whose contract names only an exit status, and
  what such a program teaches about reading a specification.

**Exercises.** Four: why `pop` needs two clauses; what the loop invariant states about
the remaining children; the difference between the old and the new `i`;
a claim the queue's `main` does not make.

---

## Chapter 19 --- A Counter and a Lock

**Budget:** 2,400--3,600. **Written:** 2,689. **Listings:** counter-count,
counter-main. **Snapshot box:** yes. **Cited:** Rattle, programs README; Rattle,
std README.

**What it does**

- Reads the claim that no count is lost: a worker contract, a loop under a
  lock, and the mark that says how a counter may be used.
- Reads the lock with a level, and thread creation and join with contracts on
  the closure.
- Reads `main` and its box, the variant that must not prove, and the fair-run
  assumption a total claim needs.
- Ends with the boundary of the argument: what the standard library proves about
  locks and what it says is not proved.

**Exercises.** Four: what the worker's contract promises; why a lock carries a
level; what `join` takes from the thread; the assumption a total claim rests on.

---

## Chapter 20 --- The First Folder, and the Rust Dialect

**Budget:** 2,400--3,600. **Written:** 2,773. **Listings:** guide-dialect,
grades-grade, skill-rust-habits. **Snapshot box:** yes. **Cited:** Rattle, first
programs README; Rattle, dialect README.

**What it does**

- Treats the folder of ordinary programs as a test suite for the dialect, and
  reads the grades program as its middle-sized example.
- Reads the settings the dialect changes, and what it does with files and
  editions.
- Lists the Rust habits a programmer must drop, as the skill lists them, and
  explains each one.
- Ends with the table of what to copy and the warning that a contract can be
  too weak and still prove.

**Exercises.** Four: which habit breaks on first contact; what a setting changes
about a comparison; why the dialect is not Rust; how a contract that is too weak
still passes the kernel.

---

## Chapter 21 --- Five Demonstrations at Scale

**Budget:** 2,900--4,100. **Written:** 3,838. **Listings:** exprc-theorem,
zlib-claim, raytracer-layers, chunks-claim, rounding-claim, backend-steps,
refinement-limits. **Snapshot box:** yes. **Cited:** Rattle, exprc README;
Rattle, zlib README; XenoSpectrum; Rattle, raytracer README; Rattle, chunks
README; Rattle, rounding README; Rattle, backend README.

**What it does**

- Reads the compiler's theorem and the two implementations it relates, then the
  interpreter twins and the `total` mark.
- Reads zlib: the reference decoder, the two contracts, the three
  implementations and the specification tested against zlib but not proved equal
  to it.
- Reads the ray tracer's three layers, the rendering equation and the
  comparison with Embree as the repository's own measurement.
- Reads chunks, the correctly rounded float functions with their misses, and
  the backend's refinement statement --- and says what a verdict carries through
  to the bytes.

**Exercises.** Four: what the compiler demonstration proves and for which
implementation; the sentence of the zlib contract that carries the elimination
of a case; what a "correctly rounded" claim requires at a tie; the place where a
refinement theorem stops.
