# Four-set covers at small clique covering gap

**23 December 2026.** [Triple covers at clique gap six](six/paper.pdf) extends the bound from four to six and gives a smaller finite reduction at every gap. [Proof guide and verification scope](six/README.md) · [Lean arithmetic and public checks](https://github.com/Javilop/erdos-719-clique-gap/actions/workflows/six.yml). The original paper and code remain at their original paths.

## Original paper
Javi Lopez · 18 December 2026

[Article (PDF)](paper.pdf) · [LaTeX source](paper.tex) · [Checks and scope](checks/README.md) · [Public workflow](https://github.com/Javilop/erdos-719-clique-gap/actions/workflows/verify.yml)

### Two results

Take **any** finite family of distinct four-element sets. Two sets touch if they have a triple in common. A packing contains no touching pair of distinct sets. A cover is a set of triples meeting every four-set by inclusion.

Let $m$ be the maximum size of a packing, $q$ the least number of groups partitioning the family into pairwise touching sets, and $d=q-m$. In graph language $d$ is the difference between the vertex clique cover number and the independence number of the contact graph.

1. If $d\le 4$, the family can be covered by at most $3m$ triples. A packing of size $a$ and a partition into at most $a+4$ groups suffice as input witnesses.
2. For every integer $g\ge 1$, a failure with $d\le g$ would imply a failure with that gap bound on at most $5Q_g$ points. With $b=3g-1$, the explicit bound is

$$
Q_g=\left\lfloor \frac{7b}{2}+\max\left(5b,\frac{\sqrt{3}}{2}b^{3/2}\right)\right\rfloor .
$$

For example, the bound for $g=5$ is 595 points. The finite reduction preserves the upper bound on the gap. It does not certify the inequality at gap five.

For [Erdős Problem 719](https://www.erdosproblems.com/719), apply the first result to the family of **all** tetrahedra in a triple system. It gives the conjectured decomposition bound under the gap hypothesis. Section 2 also explains the use in higher ranks via links. The gap is unbounded in general, as the connected examples in Section 12 illustrate.

## The finite reduction on its own

[A self-contained reading of Theorem 2](29xp6a-theorem-2.md) separates the finite reduction from the bound through packing number 23 used in Theorem 1. It explains the single exchange, the support count and the compression of exterior points. It gives a bound for searching for a possible counterexample, leaving the search itself open. This additional note was prepared using OpenAI Codex.

## Verification

The proofs are written mathematics. The first uses the [earlier theorem through packing number 23](https://github.com/Javilop/erdos-719-twenty-three/tree/1cdd2979f1fab9fd198f8cba680d5607010e5f8e) and its finite checks. The second is independent of that result. The programs in this repository test local incidences, the graph arguments on small instances, compression and representative examples. They do not prove the general theorems or provide a Lean verification of them.

With Python 3.10 or later, from the repository root run

```sh
python3 -B checks/verify.py
```

The driver compares all three outputs with the [record](checks/counts.txt). GitHub Actions also checks the [file hashes](SHA256SUMS) and archives the transcript.

A [separate verification guide](VERIFICATION-GUIDE-29xp6a.md) checks Sections 3–12 line by line, maps the single use of the result through 23 and reviews the gap-six extension in `six/`.

## Credit and licences

Javi Lopez directed this work and used OpenAI Codex (GPT-6) extensively for research, proof development, testing, coding and writing. The paper gives the mathematical sources and attribution. See [notices](THIRD-PARTY-NOTICES.md).

The code is under [MIT](LICENSE). The article, source, documentation and check record are under [CC BY 4.0](LICENSE-DATA).
