#!/usr/bin/env python3
"""Independent finite checks for the numerical and five-point parts."""
from itertools import combinations as choose, product
from math import comb, isqrt

def need(ok, what):
    if not ok:
        raise ValueError(what)

V = frozenset(range(5))
edges = [frozenset(p) for p in choose(V, 2)]

def degrees(E):
    return [sum(x in e for e in E) for x in V]

def local(raise_D=0, raise_charge=0):
    active = [set(edges).difference(missing)
              for i in range(3) for missing in choose(edges, i)
              if min(degrees(set(edges).difference(missing))) >= 3]
    checks = 0
    for flags in product((False, True), repeat=10):
        F = [e for f,e in zip(flags,edges) if f]
        allowed = {e for e in edges if any(not (e & p) for p in F)}
        D = sum(1 if a & b else 2 for a,b in choose(F,2))
        high = sum(d >= 2 for d in degrees(F))
        for E in active:
            j = len(E - allowed)
            # Increasing j raises the second expression by at least 14-5.
            A = high * max(0, 2-j)
            need(2*j+D >= 6+raise_D, "first local inequality")
            need(2*D+A+14*j >= 24+raise_charge, "second local inequality")
            checks += 1
    need(checks == 26624, "coverage")
    return checks

def star_pair():
    seen = 0
    B = frozenset((0,1,2))
    for P in edges:
        pieces = [frozenset(Q)-P for Q in choose(B,2) if frozenset(Q) != P]
        for k in range(len(pieces)+1):
            for R in choose(pieces,k):
                total = sum(map(len, R))
                if len(frozenset().union(*R)) == total:
                    need(total <= 2, "star budget")
                    seen += 1
    return seen

def high_points(delta=0):
    for s,coef in ((6,4),(7,4),(8,5)):
        for r in range(1,s+1):
            need(min(4*r*(r-1),3*(s-r)) <= (coef-delta)*r, "anchor charges")
    return 21

def ranges(relax=0):
    best = []
    for s in range(9):
        line = []
        for p in range(9-s):
            j = 10*p
            if s==0:
                u = j//3
            elif s==1:
                u = j//5
            else:
                u = (2*j+6*comb(s,2))//6
                if s>=6:
                    cap = 3*s*(5 if s==8 else 4)
                    u = min(u, (12*comb(s,2)+cap+14*j)//24)
            q = 34+relax-3*(s+p)+u
            if (s,q) in [(0,36),(6,31)]:
                need(p>0,"contact")
            line.append(q)
        best.append(max(line))
    need(best == [36,31,31,29,29,30,31,29,29], "clique bounds")
    return best

def links(perturb=0):
    for x in range(5,14):
        lower = [(3*x+1)//2,x,x]
        if x <= 11:
            lower = [2*x,2*x,2*x-2]
        if x==12:
            lower = [24,21,21]
        g,h,i = lower
        need(9*g>=11*x+35+perturb and 8*h>=3*x+65 and 8*i>=5*x+39, "chords")
    # At x>=14 use 2g>=3x for p=10 and g>=x otherwise.
    need(27*14 >= 22*14+70 and 8*14>=3*14+65 and 8*14>=5*14+39, "tail")
    need([(a*e+b*14+c-1)//c for a,b,c,e in
          [(22,35,27,47),(6,65,24,51),(10,39,24,55)]] == [57,51,46], "rounding")

def final(drop=False):
    for n in (12,13,14,15,16):
        for s in range(9):
            q = 36 if s==0 else (31 if s<=6 else 29)
            M = 5*q+(n-8)*s
            T = 10*q+(n-10)*s
            if s in (0,6) and not drop:
                T -= 3
            if n<=13:
                need(4*M<68*n, "small")
            elif n==14:
                need(4*M+2*T<106*n, "fourteen")
            else:
                need(4*M+3*T<120*n, "large")
                need(7*s<120, "slope")

def reduction():
    # Theorem 2, sample each split of the budget on the upper boundary.
    # q <= 2*b + sqrt(3*s^3) - 3*s + 16*p/3. Take 2*p=b-2*s.
    checks = 0
    for g in range(1,201):
        b = 3*g-1
        R = max((14*b)//3,(b+isqrt(3*b**3//2))//2)
        for s in range(b//2+1):
            bound = (14*b-25*s + isqrt(27*s**3))//3
            need(bound <= R, "convexity")
            checks += 1
        if g == 7:
            need(R == 93, "seven")
    return checks

if __name__ == "__main__":
    print("Local patterns",local())
    print("Disjoint remainders",star_pair())
    print("Anchor charges", high_points())
    print("Maximum group counts from the ledger", ranges())
    links()
    print("Gap splits through 200", reduction())
    final()
    controls = [
        (lambda:local(1,0),"first local inequality"),
        (lambda:local(0,1),"second local inequality"),
        (lambda:high_points(1),"anchor charges"),
        (lambda:ranges(1),"clique bounds"),
        (lambda:links(1),"chords"),
        (lambda:final(True),"large")]
    for check,wanted in controls:
        try:
            check()
        except ValueError as exc:
            if str(exc) != wanted:
                raise
            print("Rejected altered",wanted)
        else:
            raise ValueError("Undetected mutation of "+wanted)
    print("PASS arithmetic and finite controls")
