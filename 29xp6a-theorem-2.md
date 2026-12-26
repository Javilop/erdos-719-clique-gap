# Erdős #719, submission 29xp6a — a standalone check of Theorem 2

**Result for review.** The finite reduction in [the main paper, lines 91–105](https://github.com/Javilop/erdos-719-clique-gap/blob/0321b93ba55e05f4db91f65a7ad8942827bb3873/paper.tex#L91-L105) follows unconditionally for arbitrary finite families of four-sets. The proof below derives a sufficient bound directly. It removes both bipartite matching arguments and all numerical input about small packing numbers.

**Scope.** The statement is an implication. If a family of gap at most \(g\) violates the covering inequality, there is a violating family of gap at most \(g\) with at most \(Q_g\) groups and at most \(5Q_g\) points. It does not assert that the finite test succeeds. All families in the proof may be arbitrary subfamilies. The proof does not require the compressed family to be all the tetrahedra of a triple system.

Theorem 1 of the main paper, the general claim for gap at most four, uses the packing-through-23 input at [lines 425–429](https://github.com/Javilop/erdos-719-clique-gap/blob/0321b93ba55e05f4db91f65a7ad8942827bb3873/paper.tex#L425-L429). That dependency remains separate. Neither that input nor either theorem from the later gap-six paper is used as a black box. The two short local observations taken from the latter are proved below. There is no appeal to a computer check.

## 1. Set-up and the cost of a path

Use the [definitions at lines 61–76](https://github.com/Javilop/erdos-719-clique-gap/blob/0321b93ba55e05f4db91f65a7ad8942827bb3873/paper.tex#L61-L76). Rows are distinct four-sets. They touch when they share a triple, called a face. A packing consists of mutually avoiding rows. Its maximum size is \(m\). A group is a clique of touching rows, \(q\) is the smallest number of groups in a partition, and \(\tau\) is the least number of faces covering every row by inclusion. In particular \(m\le q\).

Assume a counterexample exists for a fixed integer \(g\ge1\). Choose one of least \(m\) among those with \(d=q-m\le g\) and \(\tau>3m\). Fix a partition into \(q\) groups. A group with a common triple is a **star**. Choose one such triple as its anchor. All other groups are called **tops** here. Each lies on a five-set \(W\). In fact, for two rows \(H+x,H+y\) of the group, with \(|H|=3\), a row missing part of \(H\) must contain \(x,y\) and two points of \(H\) to touch both. Such a row rules out all \(H+z\) with \(z\) outside \(H\cup\{x,y\}\). A full top contains all five rows on \(W\).

A star costs one face. A nonfull top costs at most two, by pairing its at most four rows and buying a face for any singleton left. Any top costs at most three even if up to two faces have been requested in advance. Label its possible rows by the omitted point in \(W\) and its faces by the two omitted points. Each face covers the two row labels at the ends of the corresponding edge of \(K_5\). Extend any shorter or repeated list to two distinct edges. They cover at least three labels, and one more edge covers the remainder. These are precisely the facts needed from [lines 130–148](https://github.com/Javilop/erdos-719-clique-gap/blob/0321b93ba55e05f4db91f65a7ad8942827bb3873/paper.tex#L130-L148).

Thus \(\tau\le3q\), so \(d\ge1\). Put \(b=3d-1\). The maximum possible saving from \(3q\) is \(3q-\tau\le b\), since \(\tau\) is integral.

Let \(s\) be the number of stars. On the **tops alone** join two groups if they contain touching rows. Take a spanning forest whose components are paths, allowing isolates. Maximize its number \(\ell\) of edges, then minimize the number \(h\) of degree-two vertices. Denote the number of nonfull isolates by \(i\), and the set of full isolates by \(\mathcal U\), with \(u=|\mathcal U|\). Prescribe a shared face for each forest edge at both ends. In path order, each group after the first needs at most two new payments because the incoming face has already been bought. This reasoning also covers repetitions of a prescribed face. Adding the savings at stars and nonfull isolates gives
\[
  2s+\ell+i\le b. \tag{1}
\]
Compare [main paper, lines 150–161](https://github.com/Javilop/erdos-719-clique-gap/blob/0321b93ba55e05f4db91f65a7ad8942827bb3873/paper.tex#L150-L161) and [six/paper.tex, lines 100–111](https://github.com/Javilop/erdos-719-clique-gap/blob/0321b93ba55e05f4db91f65a7ad8942827bb3873/six/paper.tex#L100-L111).

## 2. A single exchange suffices

Let \(p\) count the distinct top vertices adjacent in the top graph to some \(W\in\mathcal U\). These symbols are local to this proof. In particular \(\mathcal U\) here includes just the full isolates in one fixed forest.

Each such neighbour \(v\) has forest degree two, since otherwise the edge \(vW\) could be added. If a forest neighbour \(v'\) of \(v\) also had degree two, remove \(vv'\) and add \(vW\). No cycle appears, since \(W\) was isolated. The degree of \(v\) stays two, that of \(v'\) drops to one, and that of \(W\) rises to one. This contradicts the tie-break on \(h\). Thus the two edges at each of the \(p\) vertices go to leaves. In particular no edge is counted twice among these \(2p\) edges. This is the first exchange of [six/paper.tex, lines 113–119](https://github.com/Javilop/erdos-719-clique-gap/blob/0321b93ba55e05f4db91f65a7ad8942827bb3873/six/paper.tex#L113-L119). Further exchanges are unnecessary.

There are \(2\ell-h\) nonisolated vertices by the degree sum. As \(p\le h\) and \(2p\le\ell\), (1) gives
\[
  2(s+p)\le b,\qquad
  q=s+2\ell-h+i+u\le 2b-3s-p+u. \tag{2}
\]
No two members of \(\mathcal U\) are adjacent. Their supports therefore intersect in at most two points, since every triple in a full support lies on a row there. In particular any triple of ground points is in at most one member of \(\mathcal U\).

Call a member of \(\mathcal U\) exceptional if it is adjacent to another top. Each such adjacency supplies a triple contained in the support of the other top. That support has only ten triples, each usable by at most one member of \(\mathcal U\). At most \(10p\) members are exceptional. All outside contacts of a nonexceptional member come from stars.

## 3. Why the remaining supports have many active faces

Use the [minimality test, lines 169–182](https://github.com/Javilop/erdos-719-clique-gap/blob/0321b93ba55e05f4db91f65a7ad8942827bb3873/paper.tex#L169-L182). If at most three faces cover the rows deleted, the surviving family has packing number \(m-1\), and one entire partition group has disappeared, then its clique count is at most \(q-1\). Its gap is at most \(d\), so minimality of \(m\) covers it with at most \(3(m-1)\) faces. Restoring the deleted rows costs at most three, a contradiction.

If \(s=0\), a nonexceptional member has no external contacts. Deleting its full group drops the packing number by exactly one, since a packing of the remaining rows extends by any one of its rows and the group is a clique. The test rules this out. Hence in this case \(u\le10p\).

Now suppose \(s>0\). Delete all rows containing a fixed star anchor. Next delete the rows containing an arbitrary face \(f\), and then those containing an arbitrary face \(f'\). Each batch is a clique and can drop the packing number by at most one. After the first batch the whole star has disappeared. If there is a first drop at any of the three steps, the test applies at that step. Therefore the surviving family still has packing number \(m\). In particular deleting only the rows containing \(f\) or \(f'\) leaves packing number \(m\), since the survivors then include the family just considered. This is the two-face observation in [six/paper.tex, lines 156–172](https://github.com/Javilop/erdos-719-clique-gap/blob/0321b93ba55e05f4db91f65a7ad8942827bb3873/six/paper.tex#L156-L172).

For a full top on \(W\), call a triple in \(W\) active when it occurs in a row outside this group. If one row \(E\) of the top has at most two active faces, prescribe all of them and cover the full top with three faces as in §1. Delete every row covered by these three faces. The first two deletions together leave packing number \(m\), and the last batch is a clique, so the final packing number is at least \(m-1\). Every survivor avoids \(E\), since all internal rows are gone and any external contact with \(E\) used a prescribed face. Thus any residual packing extends by \(E\), so its size is at most \(m-1\). The test again applies. We have proved that **each of the five rows has at least three active faces**.

This replaces the appeal to a particular changeable representative in [main paper, lines 412–423](https://github.com/Javilop/erdos-719-clique-gap/blob/0321b93ba55e05f4db91f65a7ad8942827bb3873/paper.tex#L412-L423) and [538–545](https://github.com/Javilop/erdos-719-clique-gap/blob/0321b93ba55e05f4db91f65a7ad8942827bb3873/paper.tex#L538-L545).


## 4. Counting supports by pairs

Form a simple graph \(L\) on the ground points by taking all pairs of all star anchors. Write \(a_x=\deg_L(x)\). Then
\[
 |E(L)|\le 3s,\qquad \sum_x a_x\le 6s.
\]
Let \(W\) be nonexceptional. Each active face comes from a row \(H+z\) with star anchor \(H\), so at least two of its three points belong to \(H\). Thus each active face contains an edge of \(L\). Every four points of \(W\) span at least two edges of \(L\), since a single edge lies in just two of the four possible triples.

Write \(k=|E(L[W])|\). For every \(x\in W\), deleting \(x\) leaves at least two edges, so \(\deg_{L[W]}(x)\le k-2\). At least three points of \(W\) have degree at least two in \(L[W]\). Otherwise put all such points in a set of two points and bound the degree sum by \(2(k-2)+3<2k\).

For each fixed ground point \(x\), count the nonexceptional \(W\) in which \(x\) has degree at least two. There are two independent bounds.

1. Choose two neighbours of \(x\) inside \(W\). The triple of these neighbours with \(x\) occurs in at most one \(W\). This gives at most \(\binom{a_x}{2}\) choices of \(W\).
2. In \(W\setminus\{x\}\) there are at least **two** distinct edges of \(L\). Each edge together with \(x\) determines a triple, again usable by at most one \(W\) for this fixed \(x\). This gives at most \(|E(L)|/2\le3s/2\) choices.

The number at \(x\) is at most the geometric mean of the two bounds, hence at most \(a_x\sqrt{3s}/2\). Summing over \(x\) and dividing by three bounds the number of nonexceptional \(W\) by \(\sqrt3\,s^{3/2}\). Counting exceptional ones as well, including the case \(s=0\) proved separately, gives
\[
 u\le10p+\sqrt3\,s^{3/2}. \tag{3}
\]
This slightly sharpens the second incidence count of [lines 553–578](https://github.com/Javilop/erdos-719-clique-gap/blob/0321b93ba55e05f4db91f65a7ad8942827bb3873/paper.tex#L553-L578) using the two edges that remain after deleting \(x\).

From (2) and (3),
\[
 \begin{aligned}
 q&\le 2b-3s+9p+\sqrt3\,s^{3/2}\\
  &\le \tfrac{13}{2}b-12s+\sqrt3\,s^{3/2},
       && 0\le s\le b/2.
 \end{aligned}
\]
The right-hand side is convex in \(s\), hence bounded above by the larger endpoint value. Thus
\[
 q\le\max\left\{\tfrac{13}{2}b,\,
                  \tfrac12 b+\sqrt{3/8}\,b^{3/2}\right\}. \tag{4}
\]
Both terms increase with \(b\). Since \(b\le b_g=3g-1\), the first term is at most \((7/2+5)b_g\) and the second is at most \(\tfrac72 b_g+\tfrac{\sqrt3}{2}b_g^{3/2}\). Taking the floor gives exactly the required inequality \(q\le Q_g\). For \(g=5\), (4) already gives \(q\le91\), sufficient for the stated \(119\). This auxiliary estimate is only intended to shorten verification. The separate [gap-six paper, lines 491–500](https://github.com/Javilop/erdos-719-clique-gap/blob/0321b93ba55e05f4db91f65a7ad8942827bb3873/six/paper.tex#L491-L500) states a sharper bound.

## 5. Compression by a minimal set of exterior points

This argument replaces [lines 595–617](https://github.com/Javilop/erdos-719-clique-gap/blob/0321b93ba55e05f4db91f65a7ad8942827bb3873/paper.tex#L595-L617). It applies to any partition into \(s\) stars and \(q-s\) tops and preserves **both** \(m\) and \(\tau\).

Let \(S\) be the union of the top supports and star anchors. Then
\[
 |S|\le 5(q-s)+3s.
\]
Every row with a point outside \(S\) has exactly one such point \(z\), and is \(H+z\) for a star anchor \(H\subseteq S\). Fix a maximum packing and let \(P\) consist of all its points outside \(S\). Since each star contains at most one packed row, \(|P|\le s\).

For exterior points \(E\), let \(\mathcal F_E\) consist of **all** original rows contained in \(S\cup E\). Choose \(E\supseteq P\) inclusion-minimal subject to \(\tau(\mathcal F_E)=\tau(\mathcal F)\). This is possible by finiteness. Since the packing is retained, \(m(\mathcal F_E)=m\).

We claim \(|E\setminus P|\le s\). For \(Y\subseteq E\setminus P\), let \(N(Y)\) be the set of star anchors \(H\) with \(H+y\in\mathcal F_E\) for some \(y\in Y\). If the claim fails, \(E\setminus P\) has more points than neighbouring anchors. Choose an inclusion-minimal nonempty \(Y\) with \(|N(Y)|<|Y|\), and choose \(z\in Y\).

Take a minimum face cover \(C\) of \(\mathcal F_{E\setminus\{z\}}\). Let \(A=N(Y)\cap C\) consist of the neighbouring anchors already bought. Let \(Y_0\) be the points of \(Y\setminus\{z\}\) all of whose neighbouring anchors belong to \(A\). Since \(Y_0\) is a proper subset of \(Y\),
\[
 |Y_0|\le |N(Y_0)|\le |A|.
\]
For each \(y\in Y\setminus(\{z\}\cup Y_0)\), there is a row \(H+y\) with \(H\notin C\). A face of \(C\) covering it must then contain \(y\). These faces are distinct for distinct \(y\), because a row \(H+y\) contains no other exterior point. We have identified at least
\[
 |Y|-1-|Y_0|\ \ge\ |N(Y)|-|A|
\]
distinct faces to delete. Delete one identified face per such \(y\) and add the anchors \(N(Y)\setminus A\). This cannot increase cost. Every affected row has its exterior point in \(Y\), hence its anchor in \(N(Y)\). All those anchors are now bought, so the cover also includes the rows at \(z\). The resulting cover of \(\mathcal F_E\) has size at most \(\tau(\mathcal F_{E\setminus\{z\}})\). This contradicts minimality of \(E\), because \(z\notin P\). The claim follows.

The retained family uses at most \(5(q-s)+3s+s+s=5q\) points. Restricting the partition and discarding empty groups cannot increase the optimal clique count \(q'\). Since \(m\) and \(\tau\) are unchanged, we still have \(q'-m\le d\le g\) and \(\tau>3m\). Combined with (4), this proves Theorem 2, including the asserted \(5Q_g\) bound. \(\square\)

## 6. Reading the original proof

The original two matching steps are also consistent with the conclusion. For checking them directly, the relevant invariant is that a matching and a vertex cover of the same size pair every cover vertex exactly once and use exactly one cover endpoint per matched edge. This follows by assigning at least one cover vertex to each of the disjoint matching edges and counting.

* In [lines 221–243](https://github.com/Javilop/erdos-719-clique-gap/blob/0321b93ba55e05f4db91f65a7ad8942827bb3873/paper.tex#L221-L243), a minimum cover cannot keep a lone copy of a duplicated vertex. Its twin would already force all their neighbours into the cover. In the **original paper's notation**, the cover has size \(|I|-u+2p\le b\). From \(q\le|I|+b+\ell-h\), \(\ell\le b\) and \(h\ge p\) it follows that \(q\le u+3b-3p\). This recovers [line 586](https://github.com/Javilop/erdos-719-clique-gap/blob/0321b93ba55e05f4db91f65a7ad8942827bb3873/paper.tex#L586) without either the transversal lemma or the packing cutoff.
* At [lines 601–614](https://github.com/Javilop/erdos-719-clique-gap/blob/0321b93ba55e05f4db91f65a7ad8942827bb3873/paper.tex#L601-L614), retain every row whose exterior point is matched, including rows on unmatched incidences at that point. All exterior cover vertices \(Z\) are then retained with their complete incidence lists. The matching replacements should be simultaneous for **all** packed rows whose exterior point is outside \(Z\), even those already retained. They have distinct anchors and acquire distinct matched points outside \(Z\). This ensures that no unchanged row contains a replacement point. A cover payment removed from \(H+z_H\) when \(H\) was not bought must contain \(z_H\), and these points differ with \(H\). The compression in §5 above bypasses both of these interpretation issues.

The argument above verifies a finite reduction only. It supplies neither the external packing-through-23 hypothesis nor a conclusion for any fixed gap without checking its finite cases.
