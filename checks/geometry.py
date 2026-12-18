"""Finite incidence checks for the clique covering gap paper, Python 3.10+."""
from itertools import combinations as choose, product
from collections import Counter


def subs(s, k):
    return tuple(map(frozenset, choose(sorted(s), k)))


def need(proposition, label):
    if not proposition:
        raise ValueError(label)


def meet(x, y):
    return len(x & y) >= 3


def check_top():
    w = frozenset(range(5))
    rows, faces = subs(w, 4), subs(w, 3)
    for a, b in choose(faces, 2):
        need(any(all(a < r or b < r or c < r for r in rows) for c in faces), "requests")
    pairs = subs(w, 2)
    dense = 0
    for bit in range(1 << len(pairs)):
        edges = [e for i, e in enumerate(pairs) if bit >> i & 1]
        active = [f for f in faces if any(e < f for e in edges)]
        if min(sum(f < r for f in active) for r in rows) < 3:
            continue
        dense += 1
        need(len(active) >= 8, "eight")
        need(len(edges) >= 4, "four")
        need(sum(sum(i in e for e in edges) >= 2 for i in w) >= 3, "centres")
    return len(list(choose(faces, 2))), dense


def check_edge():
    # Two distinct top supports with intersection three. Up to four fresh
    # points per outside row are available, even for disjoint supports.
    a = frozenset(range(5))
    b = frozenset([0, 1, 2, 5, 6])
    f = a & b
    left, right = subs(a, 4), subs(b, 4)
    partial = [s for s in choose(right, 4) if sum(f < r for r in s) == 1]
    # Only the blocked subsets of the two groups affect extension.
    masks = set()
    for r in subs(range(15), 4):
        if r in left or r in right:
            continue
        masks.add(frozenset(t for t in left + right if meet(r, t)))
    cases = 0
    for group in [right] + partial:
        for x, y in product(masks, repeat=2):
            used = x | y
            if all(t in used for t in group):
                continue
            can = any(p not in used and q not in used and not meet(p, q)
                      for p in left for q in group)
            need(can, "edge-extension")
            cases += 1
    # A row missing from the partial top, if taken, would hit all of it.
    need(len(partial) == 2, "partial")
    return cases


def largest(items):
    # The elements are support projections. Each has at least three
    # points, so it cannot occur twice in a packing by triples.
    items = list(set(items))
    need(all(len(x) >= 3 for x in items), "projection")
    best = 0

    def branch(pool, used):
        nonlocal best
        if used > best:
            best = used
        while len(pool) + used > best:
            x = pool.pop()
            branch([z for z in pool if len(x & z) <= 2], used + 1)

    branch(items, 0)
    return best


def pairs():
    bounds = []
    for c in range(4):
        a, b = frozenset(range(3)), frozenset(range(3-c, 6-c))
        vals = [p | q for p in subs(a, 2) for q in subs(b, 2) if p != q]
        bounds.append(largest(vals))
    need(max(bounds) <= 5, "L3")
    return bounds


def supports(sizes):
    # Venn cells for three labelled supports.
    for common, ab, ac, bc in product(*(range(6) for _ in range(4))):
        x, y, z = sizes
        alone = (x-common-ab-ac, y-common-ab-bc, z-common-ac-bc)
        if min(alone) < 0:
            continue
        h = [set(), set(), set()]
        k = 0
        for word, count in zip((7, 3, 5, 6, 1, 2, 4), (common, ab, ac, bc, *alone)):
            for i, s in enumerate(h):
                if word >> i & 1:
                    s.update(range(k, k+count))
            k += count
        a, b, d = map(frozenset, h)
        if a != b and a != d and b != d:
            yield a, b, d


def projections(triple):
    # Overestimate the possible contact triples. When a star's entire
    # support occurs, allow ANY two points of it on a contact triple.
    points = frozenset.union(*triple)
    sels = [subs(s, len(s)//2+1) for s in triple]
    out = set()
    for a, b, c in product(*sels):
        if a & b & c or len(a | b | c) > 5:
            continue
        base = a | b | c
        # The three contacting triples cover at least five distinct
        # points since they have empty intersection. These are all of W.
        # Complete base to five using any fresh points or support points.
        for r in range(6-len(base)):
            for u in subs(points-base, r):
                w = base | u
                whole = w | frozenset(range(-1, -(5-len(w))-1, -1))
                opts = [[t for t in subs(whole, 3) if v <= t] for v in (a, b, c)]
                if any(not (f & g & h) for f, g, h in product(*opts)):
                    out.add(w)
    return out


def neighbours():
    counts = Counter()
    for i in range(4):
        sizes = (3,)*i + (5,)*(3-i)
        for t in supports(sizes):
            v = largest(projections(t))
            need(v <= 5, "L4")
            counts[i, v] += 1
    return counts


if __name__ == "__main__":
    print("Requested face pairs, passing local pair graphs:", *check_top())
    print("Extension patterns at an edge of two tops:", check_edge())
    print("Pair projections by intersection size:", *pairs())
    print("Three neighbours by number of stars and projection bound:")
    print(sorted(neighbours().items()))
