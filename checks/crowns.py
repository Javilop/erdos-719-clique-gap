"""Small independent checks on the graph reductions and the point compression."""
from itertools import combinations as choose, permutations, product
from functools import lru_cache
from geometry import subs, need, meet


def small_core():
    def connected(n, edges):
        seen = {0}
        for _ in range(n):
            seen.update(b for a, b in edges if a in seen)
            seen.update(a for a, b in edges if b in seen)
        return len(seen) == n

    def cycle4(v, es):
        return any(all(frozenset({p[i-1], p[i]}) in es for i in range(4))
                   for p in permutations(v, 4))

    totals = [0, 0, 0, 0]
    for n in range(3, 7):
        pts = range(n)
        all_edges = list(choose(pts, 2))
        for code in range(1 << len(all_edges)):
            if code.bit_count() < n:
                continue
            edges = [e for i, e in enumerate(all_edges) if code >> i & 1]
            if any(sum(v in e for e in edges) < 2 for v in pts) or not connected(n, edges):
                continue
            totals[n-3] += 1
            es = set(map(frozenset, edges))
            if n == 4:
                need(cycle4(pts, es), "cycle on four")
            if n >= 5:
                need(any(all(frozenset(t[i:i+2]) in es for i in range(4))
                         for t in permutations(pts, 5)), "path through five")
    return totals


def opt(rows):
    # Exponential reference functions for the tiny ground sets in this file.
    rows = tuple(rows)
    neighbourhood = []
    calls = {}
    for i, r in enumerate(rows):
        neighbourhood.append(sum(1 << j for j, s in enumerate(rows) if meet(r, s)))
        for f in subs(r, 3):
            calls[f] = calls.get(f, 0) | 1 << i

    @lru_cache(None)
    def score(rem):
        if not rem:
            return 0, 0
        bit = rem & -rem
        i = bit.bit_length() - 1
        skip, _ = score(rem ^ bit)
        take, _ = score(rem & ~neighbourhood[i])
        pay = min(score(rem & ~calls[f])[1] for f in subs(rows[i], 3))
        return max(skip, 1 + take), 1 + pay

    return score((1 << len(rows)) - 1)


def matchings(heads, tails, pairs):
    # All maximum matchings, represented by the sets of retained points.
    outcomes = set()
    for assignment in product([None, *tails], repeat=len(heads)):
        chosen = frozenset(z for z in assignment if z is not None)
        if len(chosen) != sum(z is not None for z in assignment):
            continue
        if all(z is None or (h, z) in pairs for h, z in zip(heads, assignment)):
            outcomes.add(chosen)
    m = max(map(len, outcomes))
    return [t for t in outcomes if len(t) == m]


def compress():
    masks = [(0, 1, 2), (0, 1, 3), (0, 2, 4)]
    heads = tuple(map(frozenset, masks))
    tails = range(5, 8)
    edges = list(product(heads, tails))
    inside = subs(range(5), 4)
    cnt = strict = 0
    for code in range(1 << len(edges)):
        graph = {e for i, e in enumerate(edges) if code >> i & 1}
        outside = [(h | {z}, z) for h, z in graph]
        matches = matchings(heads, tails, graph)
        for fixed in [[], inside[:1], inside[:3], inside]:
            all_rows = tuple(fixed) + tuple(row for row, _ in outside)
            target = opt(all_rows)
            for used in matches:
                rows = tuple(fixed) + tuple(row for row, z in outside if z in used)
                need(opt(rows) == target, "retained parameters")
                cnt += 1
                strict += len(rows) < len(all_rows)
    return cnt, strict


def family(j, w, leaves):
    v = 2
    new = 3
    links = set()
    packing = set()
    cover = {v}
    for _ in range(j):
        ring = list(range(new, new+5))
        new += 5
        links.add((v, ring[0]))
        links.update((ring[i], ring[(i+1) % 5]) for i in range(5))
        packing.update([(ring[0], ring[1]), (ring[2], ring[3])])
        cover.update(ring[::2])
    for _ in range(w):
        links.update([(v, new), (new, new+1)])
        packing.add((new, new+1))
        cover.add(new)
        new += 2
    packing.add((v, new))
    links.update((v, z) for z in range(new, new+leaves))
    rows = {frozenset((0, 1, a, b)) for a, b in links}
    chosen = [frozenset((0, 1, a, b)) for a, b in packing]
    faces = {frozenset((0, 1, c)) for c in cover}
    return rows, chosen, faces


def certificate(rows, pack, faces, gap):
    need(all(r in rows for r in pack), "foreign row")
    need(not any(meet(a, b) for a, b in choose(pack, 2)), "repeated face")
    need(all(len(f) == 3 for f in faces), "face order")
    need(all(any(f < r for f in faces) for r in rows), "uncovered")
    need(len(faces) - len(pack) == gap, "witness gap")


def examples():
    total = cnt = 0
    for j, w, leaves in product(range(9), [0, 1, 15, 23], [1, 5, 25]):
        rows, pack, faces = family(j, w, leaves)
        certificate(rows, pack, faces, j)
        shadow = set().union(*(subs(r, 3) for r in rows))
        # Recover every possible row from two distinct shadow faces.
        recovered = set()
        for f, g in choose(shadow, 2):
            s = f | g
            if len(s) == 4 and all(t in shadow for t in subs(s, 3)):
                recovered.add(s)
        need(recovered == rows, "shadow")
        need(len(pack) == 2*j + 1 + w, "packing size")
        cnt += 1
        total += len(rows)
    return cnt, total


if __name__ == "__main__":
    print("Graph cores of orders 3, 4, 5 and 6:", *small_core())
    print("Rows before and after compression: tests, strict reductions:", *compress())
    print("Examples: families, total rows:", *examples())
