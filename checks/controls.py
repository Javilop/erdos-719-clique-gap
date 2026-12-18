"""Control cases and exact numerical bounds from the paper."""
from math import isqrt
from crowns import family, certificate, opt
from geometry import need, largest


def Q(g):
    b = 3*g-1
    return (7*b + max(10*b, isqrt(3*b**3))) // 2


def nonsurvival():
    seen = 0
    # The worst value for the isolation bound is m=24, since it increases with m.
    for d in range(1, 5):
        b = 3*d - 1
        for ell in range(1, b+1):
            for h in range(d, ell):
                q = 24+d
                lower = q-b-ell+h
                if d == h == 4:
                    need(lower >= 8, "direct branch")
                    seen += 1
                    continue
                need(lower > min(2*h, b), "nonempty")
                for p in range(3, min(h, b//2)+1):
                    u = lower-b+2*p
                    if p == 3:
                        need(u > 5, "three")
                    elif d <= 3:
                        need((d, p, b - 2*p) == (3, 4, 0), "three gap")
                    elif p == 4:
                        need(u >= 8 and b - 2*p == 3, "four")
                    else:
                        need(p == 5 and b - 2*p == 1, "five")
                    seen += 1
    return seen


def reject(label, job):
    try:
        job()
    except ValueError as exc:
        if str(exc) != label:
            raise
        print("Rejected:", label)
    else:
        raise ValueError(f"Undetected mutation {label}")


def negative():
    rows, packing, faces = family(4, 15, 5)
    certificate(rows, packing, faces, 4)
    reject("foreign row", lambda: certificate(rows, packing+[frozenset(range(9, 13))], faces, 4))
    reject("repeated face", lambda: certificate(rows, packing+[packing[0]], faces, 4))
    reject("face order", lambda: certificate(rows, packing, faces | {frozenset([0, 1])}, 4))
    reject("uncovered", lambda: certificate(rows, packing, faces-{frozenset([0, 1, 2])}, 4))
    reject("witness gap", lambda: certificate(rows, packing, faces, 3))
    reject("projection", lambda: largest([frozenset([1, 2])]))
    # Dropping an extra outside point can destroy both parameters.
    u = frozenset([0, 1, 2, 5])
    v = frozenset([0, 1, 3, 6])
    reject("retained parameters", lambda: need(opt([u, v]) == opt([u]), "retained parameters"))


if __name__ == "__main__":
    print("Gap branch checks:", nonsurvival())
    need(Q(5) == 119, "Q")
    print("Q(5), point bound:", Q(5), 5*Q(5))
    negative()
