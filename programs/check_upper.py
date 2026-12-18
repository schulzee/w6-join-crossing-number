"""Checks for the upper bound of paper/note.md, Section 5. Pure Python 3, exact rational arithmetic.

A. Base drawing D_0 of W_6 + D_2 with the explicit coordinates of Section 5:
   rim v_0..v_5 = (20,0), (10,20), (-10,20), (-20,0), (-10,-20), (10,-20) (a convex hexagon),
   hub h = (0,0), inner apex t_in = (2,1), entry point P = (-15,-10) (midpoint of the side
   v_3 v_4). Inner picture: spokes h v_l, inner star t_in v_l and t_in h, segment P h.
   Outer picture (a second copy of the hexagon, glued along the boundary): t_out = (0,0) with
   straight segments to the six corners and to P. Checks: exactly 6 proper crossings, all
   between spokes and inner rim edges, at the listed index pairs; P h meets no other edge
   except at h; nothing in the outer picture crosses; total 6 + 1 (rim crossing at P) = 7.
B. The explicit family of upper_family.py / upper_breakdown.py (parameters (0, 0, 3)) for
   n = 1..N: every pair of segments in each picture is tested, adjacent edges included (only
   pairs that share an end point are skipped, after an overlap test). Checks: no crossing
   between adjacent edges, no two segments of one pair of edges cross twice, and the total is T(n).
Usage: python3 check_upper.py [N]   (default N = 24)"""
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
from upper_drawing import orient, target
from upper_breakdown import build

def cross(p1, p2, q1, q2):
    """True iff the closed segments meet in one point interior to both (proper crossing).
    Raises ValueError on a degenerate position (collinear points, or an end point on the
    other segment). Segments that share an end point are tested for overlap only (same direction)."""
    shared = {p1, p2} & {q1, q2}
    if shared:
        if len(shared) == 2: raise ValueError("same segment")
        c = shared.pop()
        a = p2 if p1 == c else p1
        b = q2 if q1 == c else q1
        if orient(c, a, b) == 0 and (a[0] - c[0]) * (b[0] - c[0]) + (a[1] - c[1]) * (b[1] - c[1]) > 0:
            raise ValueError("overlap at shared end point")
        return False
    d1, d2 = orient(p1, p2, q1), orient(p1, p2, q2)
    d3, d4 = orient(q1, q2, p1), orient(q1, q2, p2)
    def on_seg(a, b, c):  # c collinear with a, b: is c on the closed segment ab?
        return min(a[0], b[0]) <= c[0] <= max(a[0], b[0]) and min(a[1], b[1]) <= c[1] <= max(a[1], b[1])
    for dd, (a, b, c) in ((d1, (p1, p2, q1)), (d2, (p1, p2, q2)), (d3, (q1, q2, p1)), (d4, (q1, q2, p2))):
        if dd == 0 and on_seg(a, b, c): raise ValueError("end point on the other segment")
    return d1 * d2 < 0 and d3 * d4 < 0

ok = True
# ---- A. base drawing
Vb = [(20, 0), (10, 20), (-10, 20), (-20, 0), (-10, -20), (10, -20)]
Vb = [(Fr(x), Fr(y)) for x, y in Vb]
h = (Fr(0), Fr(0)); tin = (Fr(2), Fr(1)); P = (Fr(-15), Fr(-10))
def inside_convex(pt):
    return all(orient(Vb[i], Vb[(i + 1) % 6], pt) > 0 for i in range(6))
okA = inside_convex(h) and inside_convex(tin)
okA = okA and P == ((Vb[3][0] + Vb[4][0]) / 2, (Vb[3][1] + Vb[4][1]) / 2)
inner = [(h, Vb[l], ('spoke', l)) for l in range(6)]
inner += [(tin, Vb[l], ('ray', l)) for l in range(6)] + [(tin, h, ('inhub', 0)), (P, h, ('Ph', 0))]
pairs = []
for (a, b, e), (c, d, f) in itertools.combinations(inner, 2):
    if cross(a, b, c, d): pairs.append((e, f))
sr = sorted((e[1], f[1]) if e[0] == 'spoke' else (f[1], e[1]) for e, f in pairs)
okA = okA and all({e[0], f[0]} == {'spoke', 'ray'} for e, f in pairs)
okA = okA and sr == sorted([(0, 4), (0, 5), (1, 2), (1, 3), (2, 3), (5, 4)])
outer = [((Fr(0), Fr(0)), Vb[l], ('oray', l)) for l in range(6)] + [((Fr(0), Fr(0)), P, ('ohub', 0))]
outer_cr = sum(cross(a, b, c, d) for (a, b, e), (c, d, f) in itertools.combinations(outer, 2))
okA = okA and outer_cr == 0
total = len(pairs) + outer_cr + 1
okA = okA and total == 7
print("A. base drawing: inner crossings (spoke l, inner edge to v_k):", sr,
      "| outer crossings:", outer_cr, "| total with the rim crossing at P:", total, "|", okA)
ok = ok and okA
# ---- B. all pairs in the explicit family
N = int(sys.argv[1]) if len(sys.argv) > 1 else 24
okB = True
for n in range(1, N + 1):
    s1, s2 = build(n)
    adj_cr = 0; nonadj = 0; seen = {}
    for segs in (s1, s2):
        for (a, b, e, L1), (c, d, f, L2) in itertools.combinations(segs, 2):
            if e == f: continue
            if cross(a, b, c, d):
                key = tuple(sorted((e, f)))
                seen[key] = seen.get(key, 0) + 1
                if set(e[:2]) & set(f[:2]): adj_cr += 1
                else: nonadj += 1
    twice = sum(1 for v in seen.values() if v > 1)
    tot = nonadj + (n - n // 2)
    good = adj_cr == 0 and twice == 0 and tot == target(n)
    okB = okB and good
    print(f"B. n={n}: crossings {tot} target {target(n)} adjacent-pair crossings {adj_cr} "
          f"pairs crossing twice {twice} {'OK' if good else 'FAIL'}")
ok = ok and okB
print("ALL OK:", ok)
sys.exit(0 if ok else 1)
