# Clique gap: checking Sections 3–12, the cutoff at 23, and the gap-six extension

Repository `Javilop/erdos-719-clique-gap`. Reviewed commit `72cb7cf00a78b7f89879d1e5be9eb4014b78b440` (18 Dec, run 50296987959). Current head `02e35c74ce30fc94ecb046ef844bda98b115f626` (23 Dec, run 51237603910 of `six.yml`, green). Between the two, `02e35c7` adds the folder `six/`:
- `six/paper.tex`, "Triple covers at clique gap six" (598 lines);
- `six/checks/certify.py`, a finite checker;
- `six/formal/`, five Lean theorems of arithmetic.

`paper.tex` and `checks/` are **unchanged** since `72cb7cf`. EPAD row [29xp6a](https://erdosproblemaday.com/submission/29xp6a). The page was fetched on 25 Dec at 12:54 UTC; it shows no update after the review.

**The 19 December review (UNVERIFIED).** It reran the finite checks and recomputed Q₅ = 119. It lists as not checked:

> "The written proofs of both theorems (Sections 3–12). By its own text, Theorem 1 uses the author's bound through packing size 23 (erdos-719-twenty-three at 1cdd297, our xc4676). We rated that PARTIAL because twelve finite hypotheses sit outside Lean, so Theorem 1 is at best conditional on those."

This guide checks both theorems of `paper.tex` (line numbers refer to it) and the gap-six paper `six/paper.tex` (cited as "six L…").

**Summary of what we found:**
- **Theorem 2 (finite reduction, §§10–11): no false step, and it does not use the result through 23.**
  - It uses only §§3–5, the minimality test of §4, §8, §10 and §11. It never uses m ≥ 24, §9 or Lemmas 4–5.
  - Q₅ = 119 and 595 points are right.
  - One wording fix in §11 (L601–602, item I8 below). The narrow reading is false; the intended one is right.
- **Theorem 1 (gap at most 4, §§3–9): no false step. It is conditional on one external input.** That input is "ν ≤ 23 ⇒ τ ≤ 3ν" for every finite family of four-sets. It is the Lean theorem `through_twenty_three` of erdos-719-twenty-three at 1cdd297, with 12 finite hypotheses (EPAD xc4676, PARTIAL).
  - It is used once, at L427 ("so m ≥ 24").
  - The dependence is **tight** at gap 4: four inequalities of §9 need m ≥ 24 exactly.
  - At gap ≤ 3, m ≥ 18 suffices, so the same library's `through_nineteen` (3 finite hypotheses) would be enough.
- **Gap-six extension (`six/paper.tex`, not reviewed by EPAD): no false step.**
  - Its Theorem 1 (gap ≤ 6) no longer uses the result through 23. It uses instead [nine, Thm 1] (EPAD xhqdnr, PARTIAL) and [table, Lemmas 3, 4 and 6] (EPAD f2baa5, PARTIAL).
  - The x = 12 bounds at six L411–412 are the last two rows of [table, Lemma 4]. The text should say so.
  - We also show that six needs much less at x = 12 (g ≥ 19 and g ≥ 13), and that this follows from properties six proves itself. The check covers every cubic graph on 12 vertices (§5).
  - Its Theorem 2 (R₇ = 93 groups, 465 points) is unconditional.
- **Lean:** only the arithmetic of six (five theorems). We rebuilt it locally: 5 standard axiom reports, 5 altered statements rejected, fresh kernel replay.
- **No real error found.**

**What stays outside Lean:** all the combinatorics of both papers, plus the upstream inputs (xc4676 for the original Theorem 1; xhqdnr and f2baa5 for the gap-six Theorem 1).

## 1. The claims

**Setting (L61–77).**
- F is any finite family of distinct four-sets (rows). Two rows touch if they share a triple (face).
- X is the contact graph, m = α(X) the packing number, q = θ(X) the least number of pairwise-touching groups partitioning F, and d = q − m.
- τ is the least number of faces covering every row by inclusion.

**Theorem 1 (L76).** If d ≤ 4, then τ ≤ 3m.

**Theorem 2 (L91–99).** Fix g ≥ 1 and b = 3g − 1, and let Q_g = ⌊7b/2 + max(5b, (√3/2) b^{3/2})⌋. If some family with d ≤ g violates τ ≤ 3m, then some such family has q ≤ Q_g and at most 5Q_g points. Q₅ = 119.

**six, Theorem 1 (six L55–59).** For every family of four-sets, q − m ≤ 6 implies τ ≤ 3m.

**six, Theorem 2 (six L491–500).** The same reduction with R_g = ⌊max(14b/3, b/2 + √(3/8) b^{3/2})⌋ ≤ Q_g. R₅ = 65 (325 points), R₇ = 93 (465 points).

## 2. What Lean covers, and our rebuild

`paper.tex` has no Lean. `six/formal/` has five theorems, all `omega` arithmetic over ℕ:

| Lean theorem | six | Statement check |
|---|---|---|
| `chords` | L399–427, column 2 of the table | From 5 ≤ x ≤ g, 2g ≥ 3x (p = 10), the [table, Lemma 4] rows (2x, 2x − 2) and the x = 12 rows (24, 21), derives 9g ≥ 11x + 35, 8g ≥ 3x + 65 and 8g ≥ 5x + 39. **The hypotheses are exactly the bounds the text cites.** |
| `link_charge` | Lemma `mass` | From t ≥ 2p + 1, a ≥ 11, Lemma 6 of [table] (l ≥ 68, 64, 53), e ≥ 2t + 5 and the summed inequalities, derives l ≥ 68 (a ≤ 12), l + 2t ≥ 106 (a ≤ 13) and l + 3t ≥ 120. Matches the lemma. |
| `local_charge` | Lemma `charges` | The two local inequalities 2j + D ≥ 6 and 2D + A + 14j ≥ 24 from the case bounds k = 0, …, ≥4. Matches. |
| `ranges` | L257–293 | From the ledger (forest, s + p ≤ 8, u-bounds), the three alternatives q ≤ 36, 31, 29. Matches the table. |
| `impossible` | §7 | From the ledger, (topbill) and the summed link bounds, False for every n ≥ 12. Matches. |

The combinatorial steps that produce these hypotheses are written, and six §8 says so.

**Local rebuild (25 Dec).**
- Toolchain: Lean 4.36.0 (611c117) from a local cache, no Mathlib. `SHA256SUMS` all OK. No downloads.
- `six/formal/verify.py`: 5 axiom reports, all `[propext, Classical.choice, Quot.sound]`.
- 5 altered target statements rejected, each inside its own declaration.
- `leanchecker --fresh Audit`: passed.
- Trust grep: no `sorry`, `admit`, `axiom`, `native_decide`, `implemented_by`, `extern`, `unsafe` or `opaque`.

**The input through 23, statement match.** The paper cites [prev] without a theorem number (L426–428). The Lean theorem at 1cdd297 is

`through_twenty_three (i : Inputs23) (G : Family α) (sz : Uniform 4 G) (lim : Limited 23 G) : Paid 3 G`.

- `Touch A B` is |A∖B| ≤ 1 ∧ |B∖A| ≤ 1: sharing a triple, equal rows included, as at L63–66.
- `Limited 23 G`: every packed subfamily has at most 23 members.
- `Paid 3 G`: some packing M ⊆ G has a cover by triples (by inclusion) of size ≤ 3|M|.
- G is an arbitrary finite family on an arbitrary type, with no closure condition. That is what §4 needs, since minimality is applied to arbitrary residual subfamilies (L179–182).

So a minimum counterexample has m ≥ 24, as claimed. `Inputs23` bundles 12 finite hypotheses; that is the PARTIAL status of xc4676.

## 3. Theorems 1 and 2, Sections 3–12, step by step

| # | Lines | Step | Verdict |
|---|---|---|---|
| 1 | 131–148 | A group is a star or lies in a top. A nonfull group costs ≤ 2. Any two prescribed faces cost ≤ 3 | Right. `local.py`: two prescriptions in 1,980 cases, 0 failures. |
| 2 | 151–167 | Restricting a minimum partition stays minimum. A linear forest saves ≥ 1 per edge. A cycle with mixed faces saves ≥ s | Right (re-derived the count Σ payments − edges ≥ 1 per face forest) |
| 3 | 170–182 | Counterexample of least m with d ≤ g. Savings ≤ b = 3d − 1. The deletion test | Right |
| 4 | 184–192 | Blocking: some maximum packing avoids W. At least three neighbouring groups; with three, the contact triples have empty intersection | Right. *Terse (I1):* "therefore leaves some packing of size m" applies the deletion test of L181–182. |
| 5 | 194–206 | Maximum linear forest B. Isolated full groups I share ≤ 2 points pairwise. (1): \|I\| ≥ m − 5d + 2 + h | Right |
| 6 | 210–218 | Without the degree-two vertices only a matching is left, so it has a transversal. (2): h ≥ d | Right |
| 7 | 221–243 | Kőnig on I × (two copies of the h vertices): D, U, (3) u ≥ m − 8d + 3 + h + 2p, saving ≤ b − 2p on R | Right. *Terse (I2):* "both copies or neither" holds for a **minimum** cover (a lone copy is redundant). |
| 8 | 269–281 | Lemma 3 (≤ 5 five-sets) | Right. Brute force: maxima 3, 5, 4, 1 for \|A∩B\| = 0, 1, 2, 3. |
| 9 | 283–347 | Lemma 4 (≤ 5 members of I with neighbours in three groups) | Right. Brute force: true maximum 4 (three stars), 3 otherwise. *Terse (I3):* the case c = 0 is vacuous and the sub-totals for c = 2, 3 are not summed. Both totals are ≤ 5. |
| 10 | 350–410 | Lemma 5 (no saving of 4 ⇒ transversal) | Right. Exhaustive on 6 points (32,767 families), random on 7–8 points; 0 failures. *Terse (I4):* "every contact uses f" at L404–405 (each new K₄ edge lies on a 4-cycle with two edges carrying only f). |
| 11 | 412–423 | §8: every row of W has ≥ 3 active faces, so ≥ 8 active faces | Right (enumeration minimum 8) |
| 12 | 426–429 | **m ≥ 24 from [prev]** | External input; see §4 |
| 13 | 431–435 | d = h = 4: direct choice, u ≥ 10 | Right, given m ≥ 22 |
| 14 | 437–442 | u > 0, hence p ≥ 3; p = 3 contradicts Lemma 4 | Right, given m ≥ 24. *Terse (I7):* "24 − 8d + 9 + h" substitutes m = 24 (the bound is monotone in m), and "≥ 6" uses h ≥ 5 since h = 4 was handled at L431. |
| 15 | 444–450 | d ≤ 3 forces d = 3, p = 4, then a packing of size q − 2 > m | Right (no use of m) |
| 16 | 452–481 | d = 4, p = 4: u ≥ 8, §8, active-face budget, Lemma 3, so u ≤ 7 | Right, given m ≥ 24. *Terse (I5):* a star whose triple lies inside W supplies one face only. Lemma 3 still applies, choosing a pair of that triple different from the other star's pair. `local.py`: 5,640 / 1,080 / 120 configurations for t = 0, 1, 2, 0 violations. |
| 17 | 483–535 | d = 4, p = 5: R has ≤ 1 edge or nonfull group; four sub-cases give a packing of size q − 3 > m | Right. `fivegroups.py`: 46,676 and 93,136 avoiding pairs, 0 failures. *Terse (I6):* "cannot hit all of C" (L533) because both rows of D avoid the row of C chosen at L529. |
| 18 | 538–578 | Thm 2: ≤ 4p groups touched, ≤ 10t met by tops, three centres, Σ min(C(a_x, 2), 3s) | Right. All 1,024 pair graphs on 5 points: 693 satisfy the hypothesis and all have three centres. |
| 19 | 580–593 | q ≤ 3b + p + max(10p, √6 p^{3/2}) ≤ Q_g | Right (convexity at the endpoints, p ≤ b/2). Q₁ = 17, Q₄ = 93, Q₅ = 119, Q₁₂ = 301. |
| 20 | 595–617 | Compression by Kőnig on star–outside-point incidences: ν and τ preserved, q not increased, ≤ 5q points | Right under the intended reading. *Wording (I8):* "Retain all rows on S and those with a matched outside point" must mean **every** row H′ + z whose outside point z is matched. Keeping only the matching edges H + z_H is false: in `compress.py`, 391 of 3,000 random families lose packing number under that reading, and none under the intended one. |
| 21 | 620–645 | §12 examples: q = 3j + 1 + w, m = 2j + 1 + w | Right (8 instances recomputed exactly; not used in either proof) |

**Two presentation notes, neither of them an error.**
- The abstract and the statement of Theorem 1 say "We prove" without saying that Theorem 1 rests on [prev]. The dependence is disclosed only at L427, in §12 and in the README.
- The higher-rank paragraph of §2 (L120–128) is an informal remark, not a theorem.

## 4. The cutoff at 23

[prev] is used once (L427), and never computed in this repository. `checks/controls.py` hard-codes q = 24 + d, so the repository's checks test the arithmetic at the cutoff, not the cutoff itself.

**Least m that closes each step of §9 (`cutoff_map.py`, `thresholds.py`; worst case ℓ = b):**

| Use | Line | Inequality | Least m at d = 4 |
|---|---|---|---|
| Direct branch d = h = 4, \|I\| ≥ 8 | 434, 453 | m − 14 ≥ 8 | 22 |
| u > 0, h = 6 (\|I\| > b = 11) | 438–439 | m − 12 > 11 | **24** |
| u > 0, h = 5 (\|I\| > 2h = 10) | 439–441 | m − 13 > 10 | **24** |
| p = 3 against Lemma 4 (u ≥ 6) | 441–442 | m − 18 ≥ 6 | **24** |
| Four groups in D (u ≥ 8) | 453 | m − 21 + h ≥ 8 | **24** |

- **Gap 4 needs [prev] exactly through 23.** The bound stays the same if (3) uses min(ℓ, 2h) in place of b, so it is not an artefact of the estimate.
- **Smaller gaps need less.** The argument closes for m ≥ 5, 11, 18 at d = 1, 2, 3. So Theorem 1 at d ≤ 3 needs [prev] only through 17. The same library's `through_nineteen` (3 finite hypotheses instead of 12) covers that. We did not audit `through_nineteen` itself.
- **Where the cutoff is not used:** Lemmas 3–5, §8, the five-group branch, all of Theorem 2 (§§10–11) and §12.

## 5. The gap-six extension (`six/paper.tex`)

**Chain, each step re-derived:**

| # | six lines | Step | Verdict |
|---|---|---|---|
| 1 | 80–136 | Path forest on the tops; rotations; U, centres; (forest): s + p ≤ 8, q ≤ 34 − 3s − 3p + u | Right. *Terse:* s + p ≤ 8 uses ℓ ≥ 2p (each centre carries two forest edges to its own leaves), which is not stated. |
| 2 | 138–198 | How a full support is reached; two faces avoidable at once; active degree ≥ 3; Σ D(W) ≤ 6·C(s, 2) | Right |
| 3 | 200–268 | Lemma `charges`, the anchor bound, the 4r / 5r caps | Right. `certify.py` and our `fivepoint.py`: 26,624 labelled cases (264,704 with every j), minimum slack 0 in all three inequalities. |
| 4 | 270–293 | Table of maximal q per s: 36, 31, 31, 29, 29, 30, 31, 29, 29; contact forced at (0, 36) and (6, 31) | Right (`six_arith.py`, `certify.py`, Lean `ranges`) |
| 5 | 295–324 | Subfamily B of least packing number without the gap constraint; (topbill) M ≤ 5q + (n − 8)s, T ≤ 10q + (n − 10)s; saving of 3 at a contact | Right |
| 6 | 328–357 | Lemma `mass`: t ≥ 2p + 1 by the link reduction; p ≥ 10 by [nine, Thm 1]; a ≥ 11 | Right, given [nine] |
| 7 | 359–397 | "Scope of the earlier computation": G has no reduction; maximal-matching deletion property; g ≥ x; 2g ≥ 3x at p = 10 | Right. These are exactly the conclusions of [table, Lemma 3], re-derived in this setting (see below). |
| 8 | 393–397 | [table, Lemma 6] gives l ≥ 68 (a ≤ 12), l ≥ 64 or 53 (a = 13) | Right, given [table] |
| 9 | 399–430 | Large links: a matching of size 5 in Q, e ≥ 2t + 5; the per-point table; l + 3t ≥ 120 | Right. Arithmetic: l ≥ 57, 51, 46 at p = 10, 11, 12 from e ≥ 47, 51, 55; Lean `chords`, `link_charge`. *Citation:* the x = 12 bounds are the q = 12 rows of [table, Lemma 4] (see below). |
| 10 | 432–465 | §7: summing over links contradicts (topbill) for every n ≥ 12 | Right (`six_arith.py` for n = 12…39; Lean `impossible` for all n ≥ 12) |
| 11 | 486–550 | Theorem 2: R_g by convexity; compression (stated in the correct "every matched outside point" form) | Right. R₅ = 65, R₇ = 93. |

**Do the [table] lemmas transfer to every packing number? Yes.** We read [table] §§2–6 at b7072ef.
- [table, Lemma 3] is proved from two facts only: minimality (a reduction of size j costs 3j and lowers the packing number by j) and (eq:link), t ≥ 2p + 1 with p ≥ 10. six re-derives both for its subfamily B (six L342–354 and L367–391).
- [table, Lemma 4] is a pure graph statement: lower bounds on g for "graphs in Lemma 3", indexed by k = p − 9. It does not mention the packing number of the ambient family.
- [table, Lemma 6] uses Lemma 4, Lemma 5 (s = 13 ⇒ e ≥ 2t + 6, from minimum degree 5 and t ≥ 21), the cut bounds t ≤ 25e/55 and t ≤ 30e/66, and t ≥ 2p + 1. All of these are local to the link.

So the transfer claim at six L359–362 holds.

**Where the x = 12 bounds come from.** six L411–412 says "For x = 12 the corresponding bounds we use are g ≥ 24 when p = 10 and g ≥ 21 when p ≤ 12". These are the last two rows of the table in [table, Lemma 4]: "q = 12, k = 1: 24" and "q = 12, k ≤ 3: 21", with k = p − 9. six §8 also cites "[table, Lemma 4]" for the whole table. Suggested fix: write "Lemma 4 of [table] also gives, for x = 12, …".

**Margin at x = 12 (new check, `cubic12.py`).** The per-point table needs much less at x = 12:
- g ≥ 19 at p = 10 (9g ≥ 167);
- g ≥ 13 at p = 11 and p = 12 (8g ≥ 101 and 8g ≥ 99).

Both follow from properties six proves itself.
- **p = 11, 12.** G has no reduction and no isolated vertex, so its minimum degree is ≥ 2. With 12 edges on 12 vertices it would be 2-regular, and every cycle has a reduction.
- **p = 10.** The minimum degree is ≥ 3, so 18 edges would make G cubic. Cubic graphs can be reduction-free; the Petersen graph is one. So we also use the deletion property at k = 1 (six L374–391).
  - We generated all 85 connected cubic graphs on 12 vertices: 85 distinct invariant values, matching the known count (OEIS A002851).
  - 80 have a reduction. The other 5 each have a maximal matching I with a vertex cover of G∖I of size ≤ \|I\| + 2 and a reduction in G∖I, which the deletion property forbids.
  - A disconnected cubic graph on 12 vertices has a component on 4, 6 or 8 vertices. Every cubic graph there has a reduction (checked: 1, 2 and 5 classes).

So at x = 12 the cited rows of [table, Lemma 4] are not load-bearing. For 5 ≤ x ≤ 11 they are: with only g ≥ x and 2g ≥ 3x, the per-point inequalities fail for every x from 5 to 12 (`six_arith.py`).

**External inputs of six Theorem 1.**
- [nine, Thm 1]: erdos-719-link-covers at 6929656, EPAD xhqdnr, PARTIAL.
- [table, Lemmas 3, 4, 6]: erdos-719-fourteen-vertices at b7072ef, EPAD f2baa5, PARTIAL. Lemma 4 is a `geng` enumeration of 100,381,363 graphs with checked witnesses. We did not rerun it.

## 6. Independent checks run on 25 December 2026

Our own scripts (named in 6.2) are not part of this repository. Python runs with `-I`.

**6.1 The repository's own checks (02e35c7).** All read before running.
- `checks/verify.py`: PASS, matched `counts.txt`. Figures: 2,636 compression comparisons (1,008 strict), 108 example families with 5,814 rows, 95 gap-branch checks, Q₅ = 119 and 595 points, 7 altered inputs rejected.
- `six/checks/certify.py`: PASS. Figures: 26,624 local patterns, 21 anchor charges, ledger maxima [36, 31, 31, 29, 29, 30, 31, 29, 29], 30,200 gap splits, 6 altered inputs rejected.

**6.2 Our scripts (written from the text, not from the repository code).**

| Script | Claim | Result |
|---|---|---|
| `cutoff_map.py`, `mine/thresholds.py` | §9 branch arithmetic, least m per d | 5, 11, 18, 24 for d = 1, …, 4 (§4) |
| `lemma34.py`, `toptop.py`, `mine/lemma34.py` | Lemmas 3 and 4 by projection | Lemma 3 maxima 3, 5, 4, 1. Lemma 4: worst 4 with three stars, 3 otherwise. Two-top relaxation 2, 4, 4, 3 for c = 1, …, 4. |
| `mine/local.py` | §3 prescriptions, §8, §9 four groups | 1,980 cases, 0 failures; ≥ 8 active faces; 693 pair graphs with three centres; 6,840 configurations, 0 violations |
| `mine/fivegroups.py` | §9 five groups, both edge cases | 46,676 and 93,136 pairs, 0 failures |
| `smallfam.py`, `mine/lemma5.py` | Lemma 5 (α < θ ⇒ τ ≤ 3θ − 4), ν = 2, θ = 3 ⇒ τ ≤ 5 | Exhaustive on 6 points (32,767 families), 5,500 random on 7–8 points, 4,000 more; 0 failures |
| `mine/compress.py` | §11 compression | 3,000 families (1,478 strictly compressed): intended reading 0 failures, narrow reading 391; point bound always met |
| `mine/example12.py` | §12 examples | 8 instances, q and m as stated |
| `fivepoint.py`, `six_arith.py` | six Lemma `charges`, table, §7, R_g | 264,704 cases, minimum slack 0; maxima as stated; §7 for n = 12…39; R₅ = 65, R₇ = 93 |
| `cubic12.py` | six, margin at x = 12 | §5 above: all 85 connected cubic classes reached; 80 with a reduction, 5 excluded by the k = 1 deletion property |

**6.3 Teeth.** The repository's controls reject 7 + 6 altered inputs, and the Lean audit rejects 5 altered statements. Our own mutation is the narrow reading of §11, which fails 391 times. `cubic12.py` shows that dropping the deletion property lets 5 cubic graphs through at x = 12, p = 10. That is harmless for six only because the property is proved there.

## 7. Conclusion for the reviewer

**The two items left open on 19 December:**
- **The written proofs (§§3–12).** We found no false step.
  - Theorem 2 is complete as written and independent of [prev].
  - Theorem 1 is complete given m ≥ 24, which is exactly `through_twenty_three` of 1cdd297. Its statement matches the use, and it is used once.
- **The dependence on the cutoff at 23.** It is real and tight at gap 4. At gap ≤ 3, [prev] through 17 suffices.

**What needs attention:**
- **No real error found.**
- One wording fix that matters for correctness: §11, L601–602 (I8).
- Seven terse places (I1–I7), each closed by one sentence above.
- In six: one unstated step (ℓ ≥ 2p at six L134) and one citation to make explicit (six L411–412).

**Honest limits:**
- Theorem 1 of the original paper stays conditional on xc4676 (12 finite hypotheses outside Lean). Theorem 1 of six stays conditional on xhqdnr and f2baa5.
- Theorem 2 (both versions) is a written proof with no Lean. Formalising the compression of §11 is the natural next step: it is short, self-contained and needs no upstream input. Estimated effort: 8–12 h.

---

Prepared on 25 December 2026 with assistance from Anthropic's Claude.
