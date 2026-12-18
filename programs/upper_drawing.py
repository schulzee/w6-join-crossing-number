"""Explicit drawings of W_6 + D_n and exact crossing counts (upper bound check).

Model: the rim C is the unit circle with v_j = exp(2 pi i j/6). Picture 1 = closed unit disk
(inside of C); picture 2 = the outside of C mapped to the unit disk by z -> 1/conj(z)
(rim vertices fixed). Inside: hub h and a = floor(n/2) apexes; spokes and their edges to the rim are
straight segments in picture 1. Outside: c = ceil(n/2) apexes with straight edges to the rim in picture 2;
the edge from an outside apex to h is a straight segment in picture 2 to a boundary point P,
then a straight segment in picture 1 from P to h (one rim crossing).
Crossings are counted exactly with rational arithmetic (positions are rationals)."""
from fractions import Fraction as Fr
import math, random, sys, itertools
m = 6
def Z(k): return (k // 2) * ((k - 1) // 2)
def target(n): return 9 * Z(n) + 5 * (n // 2) + n
def rat(x, den=10**6): return Fr(round(x * den), den)
# rim vertices: use exact-ish rational approximations ON the circle is impossible; use a
# convex hexagon instead of a circle (same combinatorics): v_j at hexagon corners.
V = [(rat(math.cos(2*math.pi*j/m)), rat(math.sin(2*math.pi*j/m))) for j in range(m)]
def orient(a, b, c):
    return (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])
def proper_cross(p1, p2, q1, q2):
    if p1 in (q1, q2) or p2 in (q1, q2):
        return False
    d1, d2 = orient(p1, p2, q1), orient(p1, p2, q2)
    d3, d4 = orient(q1, q2, p1), orient(q1, q2, p2)
    if 0 in (d1, d2, d3, d4):
        raise ValueError("degenerate")
    return (d1 > 0) != (d2 > 0) and (d3 > 0) != (d4 > 0)
def count(segs):
    """segs: list of (p, q, edge_id); segments of the same edge or of adjacent edges are skipped
    via the endpoint test and an explicit same-edge test."""
    cnt = 0
    for (a, b, e), (c, d, f) in itertools.combinations(segs, 2):
        if e == f or (set(e[:2]) & set(f[:2])):
            continue
        if proper_cross(a, b, c, d):
            cnt += 1
    return cnt
def boundary_point(j, frac):
    """point on hexagon side from v_j to v_{j+1}"""
    a, b = V[j], V[(j+1) % m]
    return (a[0] + (b[0]-a[0])*frac, a[1] + (b[1]-a[1])*frac)
def drawing_count(h, ins, outs, entry):
    """h, ins: points in picture 1; outs: points in picture 2; entry[k] = (side j, frac)."""
    s1, s2 = [], []
    for l in range(m):
        s1.append((h, V[l], ('h', 'v%d' % l)))
    for i, t in enumerate(ins):
        for l in range(m):
            s1.append((t, V[l], ('i%d' % i, 'v%d' % l)))
        s1.append((t, h, ('i%d' % i, 'h')))
    rim_cross = 0
    for k, t in enumerate(outs):
        for l in range(m):
            s2.append((t, V[l], ('o%d' % k, 'v%d' % l)))
        P = boundary_point(*entry[k])
        eid = ('o%d' % k, 'h')
        s2.append((t, P, eid)); s1.append((P, h, eid)); rim_cross += 1
    return count(s1) + count(s2) + rim_cross
def construct(n, seed=0, tries=200):
    rng = random.Random(seed)
    a, c = n // 2, n - n // 2
    best = None
    for _ in range(tries):
        ang1 = rng.uniform(0, 2*math.pi); ang2 = rng.uniform(0, 2*math.pi)
        r = 0.05
        h = (rat(rng.uniform(-r, r)), rat(rng.uniform(-r, r)))
        ins = [(rat(r*(i+1)*math.cos(ang1) + rng.uniform(-1e-3, 1e-3)),
                rat(r*(i+1)*math.sin(ang1) + rng.uniform(-1e-3, 1e-3))) for i in range(a)]
        outs = [(rat(r*(k+1)*math.cos(ang2) + rng.uniform(-1e-3, 1e-3)),
                 rat(r*(k+1)*math.sin(ang2) + rng.uniform(-1e-3, 1e-3))) for k in range(c)]
        j = rng.randrange(m); fr = rat(rng.uniform(0.1, 0.9))
        entry = [(j, fr + Fr(k, 10**4)) for k in range(c)]
        try:
            val = drawing_count(h, ins, outs, entry)
        except ValueError:
            continue
        if best is None or val < best[0]:
            best = (val, h, ins, outs, entry)
    return best
if __name__ == "__main__":
    for n in range(1, int(sys.argv[1]) + 1):
        b = construct(n, seed=n, tries=int(sys.argv[2]) if len(sys.argv) > 2 else 150)
        print(f"n={n}: best drawing crossings={b[0]}  target={target(n)}  {'MATCH' if b[0]==target(n) else ('BELOW!' if b[0]<target(n) else 'above')}", flush=True)
