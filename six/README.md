# Triple covers at clique gap six

Javi Lopez · 23 December 2026

[Paper](paper.pdf) · [LaTeX](paper.tex) · [Arithmetic in Lean](formal/Basic.lean) · [Finite checks](checks/certify.py) · [Public workflow](https://github.com/Javilop/erdos-719-clique-gap/actions/workflows/six.yml)

A packing of four-element sets repeats no triple. Let $m$ be its maximum size and $q$ the minimum number of groups partitioning the family so that every two members of a group share a triple.

- **Theorem 1** gives a cover by at most $3m$ triples whenever $q-m\le 6$. For a triple system this proves the Erdős–Sauer decomposition bound when its family of all tetrahedra meets this condition. This is a partial result on [Erdős #719](https://www.erdosproblems.com/719).
- **Theorem 2** bounds the size of a smallest obstruction for any prescribed gap bound. For $g=7$ the reduction gives at most 93 groups and 465 points. This theorem has a written proof independent of the graph tables.

### What changes

The [earlier paper](../paper.pdf) reached gap four using a separate result through packing number 23. The new proof reaches six without the SAT calculations from that route. It first bounds the number of groups in a minimal violation with bounded gap. Inside this family it chooses a smallest-packing violation without requiring any particular gap. Only the original partition prices are carried over. The decisive numerical margin in Section 7 is one.

### Verification guide

The main argument is in writing. The external inputs for Theorem 1 are [the triple packing theorem through nine](https://github.com/Javilop/erdos-719-link-covers/blob/6929656f4423321bcf5b69bb7e81b2a28060f6a1/nine.pdf) and [the graph-link bounds in Lemmas 3, 4 and 6](https://github.com/Javilop/erdos-719-fourteen-vertices/blob/b7072efdcd9248149d115a23e9cab6c6e18857bc/paper.pdf). Section 6 explains why their local hypotheses apply without the original packing bound. The workflow below does not regenerate those earlier graph tables.

From `six/` run

```sh
python3 -B checks/certify.py
bash checks/build.sh
(cd formal && python3 -B verify.py)
```

The first command requires only Python 3.10 or later. It checks all 26,624 labelled selections of pairs and active graphs in the five-point argument, the anchor and link arithmetic, 30,200 numerical splits as examples of Theorem 2 and six negative controls. The second uses Tectonic or pdfLaTeX with Poppler to check text extraction and rebuild the article in a temporary directory.

The last requires Lean 4.36.0 including `leanchecker`. It compiles from source, checks five signatures and their axiom reports, rejects five altered target statements and replays the kernel in fresh mode. No Mathlib dependency is needed.

| Lean declaration | Scope |
|---|---|
| `chords` | Linear bounds at a point of the active pair graph in Section 6 |
| `link_charge` | The three link inequalities given the local estimates |
| `local_charge` | The two local inequalities of Lemma 1 from the stated cases |
| `ranges` | The three alternatives in Section 5 from the forest counts |
| `impossible` | The final contradiction from those counts and the link estimates |

The reductions to these numerical hypotheses and Theorem 2 are proved in the paper. Neither theorem is claimed as a complete Lean formalization.

Javi Lopez directed this work and used OpenAI Codex (GPT-6) extensively for research, proof development, testing, coding and writing. [Code licence](../LICENSE) · [Article and data licence](../LICENSE-DATA)
