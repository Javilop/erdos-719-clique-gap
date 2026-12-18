# Reproducing the checks

Use Python 3.10 or later from the repository root.

```sh
python3 -B checks/verify.py
```

The standard output of the three programs must concatenate to [counts.txt](counts.txt). None of these tests is required to infer the general statements of the new paper from the results cited there.

- [geometry.py](geometry.py) tests prescribed faces, all 1,024 graphs of pairs on five points, contact patterns for adjacent tops, and the two local incidence bounds of Section 6. The projections count test deliberately allows a superset of the possible local contacts. It enumerates the seven regions of three labelled supports, retains the intersection of each candidate five-set with their union, and maximizes the number of projections meeting pairwise in at most two points. Points outside the union may be taken fresh.
- [crowns.py](crowns.py) enumerates small graph cores on three through six vertices. For each of the 512 bipartite incidence graphs on three heads and three outside points, four choices of inside rows and every possible set of retained matched points, it recomputes both packing and cover optima by exact recursion. It also recovers the tetrahedra from the triple shadow in 108 connected examples, checking the displayed packing and cover in each.
- [controls.py](controls.py) checks the finite case split at the lower endpoint of the packing range and the point bound for gap five. It tests that seven altered inputs fail at the expected checks. The gap in these example inputs is the difference of the two supplied witness sizes. Optimality for the example family is proved in Section 12.

The [article](../paper.pdf) gives the general arguments, including the use of the earlier packing-number theorem and the separate finite reduction.
