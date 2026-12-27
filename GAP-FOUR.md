# The covering inequality at gap at most four

This is a standalone conditional proof of [Theorem 1](paper.tex#L61-L82). The [original argument](paper.tex#L425-L429) uses the following input exactly once. The proof below applies the same input after a different counting step.

A row is a four-set and a face is a triple. Two rows touch if they share a face. For any finite family $F$ of distinct rows let $m(F)$ be the largest size of a packing of mutually avoiding rows, $\tau(F)$ the fewest faces covering all rows by inclusion, and $q(F)$ the least number of pairwise-touching groups partitioning $F$. Put $d(F)=q(F)-m(F)\ge0$. There is no closure condition on $F$.

**Hypothesis.** The input from [the packing-through-23 paper](https://github.com/Javilop/erdos-719-twenty-three/blob/1cdd2979f1fab9fd198f8cba680d5607010e5f8e/paper.tex#L58-L66), restricted to four-sets, is
$$
 \boxed{\begin{gathered}
 (H_{23})\qquad\text{For every finite family }A\text{ of four-sets},\\
 m(A)\le23\ \Longrightarrow\ \tau(A)\le3m(A).
 \end{gathered}}
$$
The cited [Lean reduction](https://github.com/Javilop/erdos-719-twenty-three/blob/1cdd2979f1fab9fd198f8cba680d5607010e5f8e/formal/TwentyThree.lean#L87-L90) has explicit premises. In particular, the [graph](https://github.com/Javilop/erdos-719-twenty-three/blob/1cdd2979f1fab9fd198f8cba680d5607010e5f8e/graphs.txt) and [cut](https://github.com/Javilop/erdos-719-twenty-three/blob/1cdd2979f1fab9fd198f8cba680d5607010e5f8e/cuts.txt) checks belong to that earlier proof. No such input is proved here.

**Conclusion under $H_{23}$.** For every $F$ with $d(F)\le4$, one has $\tau(F)\le3m(F)$.

**Strategy.** We bound the packing number of a smallest violation before applying $H_{23}$. The [forest exchanges](six/paper.tex#L100-L136), [active faces](six/paper.tex#L138-L183) and [pair count](six/paper.tex#L185-L198) come from the later gap-six paper. We prove the required steps below. No numerical check from that paper is used. This route bypasses the [matching argument in the original §5](paper.tex#L209-L243).

## 1. A forest on the tops

Suppose there is a violation with $d\le4$. Choose one with $m$ least and fix a minimum partition into $q$ groups. Each selection of entire groups is minimum for its own union, since any improvement would decrease $q$.

A group with a common triple is a **star**. Choose one such triple as its anchor. Every other group lies in the four-subsets of a five-set and will be called a **top**. Indeed, take two rows $H+x,H+y$, where $+$ denotes adjunction. A row missing part of the triple $H$ needs $x,y$ and two points of $H$ to touch both. Its presence excludes any $H+z$ with $z$ outside these five points. A top has at least three rows and is **full** when it contains all five. Distinct tops have distinct supports by minimality of the partition.

A star costs one face. A nonfull top costs at most two, by pairing rows. Any top costs at most three even with two prescribed faces of its rows. Index its possible rows by the omitted point. A face corresponds to the pair of omitted points and covers the two row indices it contains. Extend the prescriptions to two distinct pairs if necessary. They cover at least three indices, leaving at most two for one further payment. Thus $d\ge1$ and the total saving from $3q$ is at most $b=3d-1\le11$.

Let $s$ count stars. Join two **tops** if some rows in them touch. Take a spanning linear forest, a disjoint union of paths allowing isolates. Maximize its edge count $\ell$, then minimize the number $h$ of vertices of degree two, then maximize the number $i$ of nonfull isolates. Each forest edge prescribes a shared face at its ends. Along a path, each successive top after the first has an incoming payment already made, so needs at most two new payments. This works even if prescriptions repeat. Hence
$$
 2s+\ell+i\le b. \tag{1}
$$

Let $U$ be the full tops isolated in at least one forest obtainable by the following swaps. If an isolated full top $W$ has neighbour $v$, then $v$ has forest degree two by maximality. Both forest neighbours of $v$ are leaves. Otherwise replacing an edge from $v$ to a degree-two neighbour by $vW$ preserves $\ell$ and reduces $h$. Both leaves are full since freeing a nonfull one would increase $i$. Replacing either incident edge by $vW$ is the allowed swap. It preserves all three optima and the set of degree-two vertices.

Call the neighbours of $U$ centres. Let $P$ consist of all centres, and write $u=|U|$, $p=|P|$. Every member of $P$ is a fixed degree-two vertex. No member of $U$ can have fixed degree two. Thus $U$ is independent. Two full supports sharing a triple would have touching rows, so these supports meet pairwise in at most two points. Each member of $P$ was initially between two leaves in $U$. Indeed reach a forest where it has a full isolated neighbour, stopping at the first such occasion. Neither incident edge has changed before then. The first swap changing one would have to be at this vertex, since its degree stays two, and would already require an isolated neighbour. Either original leaf can therefore be freed. These $2p$ leaves are distinct. In particular $h\ge p$ and $\ell\ge2p$.

There are $2\ell-h$ nonisolated vertices in the initial forest. In addition to the $2p$ leaves, $U$ contains all $q-s-(2\ell-h)-i$ original full isolates. Combining this with (1),
$$
 s+p\le5,\qquad
 m\le 5d-2-3s-h-2p+u\le18-3s-3p+u. \tag{2}
$$

We use $W$ for a full group and also for its five-point support. A face of $W\in U$ is active when present in a row outside its group. Let $j(W)$ count active faces supplied by other tops, with multiplicity across supplying tops. Only $P$ can supply them. Each member of $P$ has at most ten faces, each in at most one support of $U$. Hence
$$
 \sum_{W\in U} j(W)\le10p. \tag{3}
$$

## 2. What minimality forces

If at most three face purchases eliminate a whole group and leave packing number $m-1$, the remaining family has clique count at most $q-1$ and gap at most $d$. By minimality it costs at most $3(m-1)$, a contradiction. This test also works for simply removing a group of cost at most three.

**No stars.** Deleting a full group drops the packing number by at most one. By the test it does not drop at all. A packing of size $m$ avoiding that group must block all five rows. An outside row meeting the group meets its support in exactly three points and blocks two rows. The packing takes at most one row from any group. Therefore at least three distinct tops supply contacts, with distinct contact triples since the chosen rows are packed. Thus $3u\le10p$ and (2) gives $m\le18+p/3<24$.

**At least one star.** Delete all rows containing a fixed star anchor. Next delete all rows containing an arbitrary face, then all rows containing another arbitrary face. At each step the removed batch is a clique and the surviving clique count is at most $q-1$. The first drop in packing number would be to $m-1$, contradicting the test. For any two specified faces, some maximum packing therefore avoids both. Deleting all rows on any three specified faces thus costs at most one packing member.

Each row of $W\in U$ must now contain at least three active faces. Otherwise prescribe all its active faces and cover the full group with three payments. Every surviving row avoids that particular row. Any packing of survivors can therefore be enlarged by it in the original family, so the residual packing number is at most $m-1$. By the preceding paragraph it equals $m-1$, again impossible. Each face belongs to two rows of $W$, so at least eight faces are active.

For each supplying star choose a pair of its anchor in $W$ through which it supplies all its faces there. This is possible since every star row has just one point outside the anchor. If the entire anchor is inside $W$ it is the only supplied face, as an outside row cannot lie wholly in $W$. Otherwise the two anchor points inside $W$ are forced. Merge repeated pairs and retain one representative star per distinct pair. If $k=k(W)$ pairs remain, then
$$
 j(W)\ge8-3k,\qquad
 \sum_{W\in U}\binom{k(W)}2\le6\binom s2. \tag{4}
$$
For the second inequality, charge every pair counted on the left to its two representative stars. Fix two such stars with anchors $A,B$ and one choice $L$ of the first pair in $A$. The supports containing $L$ have disjoint remainders outside $L$. Each charged support contains a pair of $B$ different from $L$. For $|L\cap B|=0$ it uses at least two of the three points in $B$ outside $L$, so at most one support occurs. For $|L\cap B|=1$ it uses at least one of the other two points, giving at most two supports. For $L\subset B$ it must use the remaining point, giving at most one. Thus each choice costs at most two, and there are three choices in $A$.

## 3. Conclusion with the displayed input

Suppose $s\ge1$. For every $k$, (4) gives $j(W)+\binom k2\ge3$. At $k=0,1,2$ use $j(W)\ge8-3k$, and at larger $k$ use the binomial term alone. Hence $3u\le10p+6\binom s2$. With (2) and $p\le5-s$,
$$
 m\le18-3s+\frac{5-s+6\binom s2}{3}.
$$
For $s=1,2,3,4,5$ the integer upper bounds are respectively $16,15,15,18,23$. Including the no-star case, a violation of smallest packing number would have $m\le23$. Apply $H_{23}$ to that family. The resulting contradiction proves the conditional implication. No proof of the packing input is claimed here.

Javi Lopez coordinated this follow-up. OpenAI Codex assisted with the arguments and finite checks. The credits in the source papers apply here as well.
