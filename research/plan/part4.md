# Part IV --- Closing the Proof

Part account, as printed on the part page: four chapters. A proof in Rattle is a
record with one field per goal. This part reads the proof of max line by line,
explains the loop that closes the rest --- holes, open goals, the default
tactic, lemmas, prove! --- and ends with two subjects a beginner should
recognise from a distance: the proof written by hand in separation logic, and
the price of an axiom.

| Chapter | Title | Words written | Listings | Snapshot box |
|---|---|---|---|---|
| 14 | A Proof Is a Record | 2,631 | 5 | yes |
| 15 | Holes, Goals, and the Loop | 2,585 | 3 | no |
| 16 | The Default Tactic, Lemmas, and prove! | 2,604 | 3 | no |
| 17 | By Hand, and the Price of an Axiom | 3,573 | 4 | yes |

---

## Chapter 14 --- A Proof Is a Record

**Budget:** 2,400--3,600. **Written:** 2,631. **Listings:** derivation-goals,
proofterms-writes, max-proof-head, max-proof, primer-five. **Snapshot box:** yes.
**Cited:** Rattle, derivation README; Rattle, proof-terms README; Rattle,
reference; AnTT, README.

**What it does**

- Follows the proof of `max` from the derivation to the list of goals, and reads the
  record with one field per goal.
- Says what each goal knows, and separates the derivation --- which is checked
  by the kernel --- from the answers written to the goals.
- Reads an open goal and the folders of a proofs directory.
- Ends on AnTT's part of the record: the rules, the goal state, and the few
  commands a reader already needs.

**Exercises.** Four: where a goal's assumptions come from; which file is checked
by what; read one goal aloud; what an open goal would look like in the record.

---

## Chapter 15 --- Holes, Goals, and the Loop

**Budget:** 2,400--3,600. **Written:** 2,585. **Listings:** skill-loop,
antt-skill-start, guide-goal. **Snapshot box:** no. **Cited:** the Rattle skill.

**What it does**

- Sets out the loop in six steps as the skill writes it, and the inner loop of
  the proof assistant as AnTT reports it.
- Shows what a goal looks like when it is printed, and what to do with one that
  does not close.
- Distinguishes the proof that is not finished from the proof that is wrong, and
  says when the loop does not end.
- Ends on what the loop is allowed to change: the tactics, the goal, and
  nothing else.

**Exercises.** Four: order the six steps; read a printed goal and name its
hypotheses; when a hole is honest; what a proof file may not change.

---

## Chapter 16 --- The Default Tactic, Lemmas, and prove!

**Budget:** 2,400--3,600. **Written:** 2,604. **Listings:** primer-five,
antt-worked, guide-default. **Snapshot box:** no. **Cited:** AnTT, primer.

**What it does**

- Gives six commands and one idea: the default tactic does what a mathematician
  would do next when there is only one next thing.
- Reads lemmas by clauses and by recursion, and the tactics a Rattle proof
  actually uses.
- Reads `prove!` and the shared fact it brings into scope, and the errors a beginner
  makes in a proof file.
- Ends on the rule set of a real crate, read as a warning that the default
  tactic has a limit and the limit is visible.

**Exercises.** Four: what the default tactic tries first; when a lemma is worth
stating; what `prove!` shares; the error an unopened definition causes and its message.

---

## Chapter 17 --- By Hand, and the Price of an Axiom

**Budget:** 2,400--3,600. **Written:** 3,573. **Listings:** byhand-main,
byhand-goal, ffi-verdict, ffi-axiom. **Snapshot box:** yes. **Cited:** Rattle,
BY_HAND; Rattle, ffi README; Rattle, THREAT_MODEL_DETAILS.

**What it does**

- Explains when the proof leaves the compiler: code that follows a raw pointer,
  and the separation-logic proof that has to be written by hand.
- Walks the step table a script uses and reads a goal in a script, then lists
  what the by-hand tool does not have yet.
- Reads a foreign call: its contract is an axiom, and the verdict prints the
  axioms beside the claim.
- Ends on writing an axiom as writing a claim: what the book's argument asks of
  anyone who signs one.

**Exercises.** Four: what a by-hand proof owns; the first and last step of the
script; why an FFI verdict carries an axiom; what a reader should do on seeing
an axiom in a verdict.
