"""Example 2.1 of paper/note.md: a good drawing of W_6 + D_3 in which the local step of
subcase 2.2.3 of Zhou-Wang (2013) fails. Pure Python 3, exact rational arithmetic.

The drawing (proposed by an AI referee of version 2.1 of this proof) is built from the base
drawing D_0 of Section 5:
  - delete the outer apex t_out;
  - replace the spoke e_0 = h v_0 by the segment h M in the inner disc (M = midpoint of the
    side v_3 v_4), followed by the segment M v_0 in the outer disc (one rim crossing, at M);
  - duplicate the inner apex t_in three times (Section 5, duplication with d = 7).

Part A checks with exact arithmetic that, in the inner disc, the spokes e_1..e_5 and the
rerouted piece h M cross the star of t_in exactly 4 times, and that the star of t_in does not
meet the rim. For the piece h M it checks only that M is the midpoint of v_3 v_4 and that h is
on the inner side of the line v_3 v_4; the outer segment M v_0 is not constructed. That it
meets no other edge follows from the convexity of the hexagon (the outer disc holds no other
edge after the deletion of t_out).
Part B evaluates the counts for the three copies by the duplication count of Section 5, not
by a geometric check of the three-copy drawing:
P = 3 * Z(7) = 27, S = 3 * 4 = 12, x = b = 1; total 40 >= T(3) = 17. It then compares
S with the value 6|A| = 18 of the local step, and evaluates the deletion inequality of
Theorem 7.1(e) and the bound D(s) >= K' of Lemma 8.4(i), both of which this drawing violates.
Usage: python3 stress_test.py"""
import sys, os, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
from upper_drawing import orient

# cross(): the same exact segment test as in check_upper.py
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


def Z(k): return (k // 2) * ((k - 1) // 2)
def T(n): return 9 * Z(n) + 5 * (n // 2) + n

ok = True
V = [(Fr(x), Fr(y)) for x, y in [(20, 0), (10, 20), (-10, 20), (-20, 0), (-10, -20), (10, -20)]]
h = (Fr(0), Fr(0)); tin = (Fr(2), Fr(1)); M = (Fr(-15), Fr(-10))
okA = M == ((V[3][0] + V[4][0]) / 2, (V[3][1] + V[4][1]) / 2)
# inner disc: spokes e_1..e_5, the rerouted piece h M of e_0, the star of t_in (6 edges to the rim + hub edge)
spokes = [(h, V[l], ('spoke', l)) for l in range(1, 6)] + [(h, M, ('spoke', 0))]
star = [(tin, V[k], ('ray', k)) for k in range(6)] + [(tin, h, ('inhub', 0))]
pairs = sorted((e[1], f[1]) for (a, b, e), (c, d, f) in itertools.product(spokes, star) if cross(a, b, c, d))
okA = okA and pairs == sorted([(1, 2), (1, 3), (2, 3), (5, 4)])
# no crossing inside the star or among the spokes (adjacent edges), and the star stays inside the hexagon
inside = all(orient(V[i], V[(i + 1) % 6], tin) > 0 for i in range(6))
okA = okA and inside and not any(cross(a, b, c, d) for (a, b, e), (c, d, f) in itertools.combinations(spokes, 2)) \
    and not any(cross(a, b, c, d) for (a, b, e), (c, d, f) in itertools.combinations(star, 2))
# the piece h M meets the rim only at M (M is an inner point of the side v_3 v_4; h is inside)
okA = okA and orient(V[3], V[4], h) > 0
print("A. inner crossings (spoke l, star edge to v_k):", pairs, "->", len(pairs), "| checks:", okA)
ok = ok and okA

n = 3
P = 3 * Z(7)          # three copies of a vertex of degree 7, pairwise Z(7) = 9 crossings
S = 3 * len(pairs)    # each copy crosses the spokes as t_in does
x = b = 1             # the rerouted spoke crosses the rim once, at M; no star meets the rim
total = P + S + x
A_size = 3            # all three stars are clean (they do not meet the rim)
claim = 6 * A_size
okB = (P, S, x, total) == (27, 12, 1, 40) and total >= T(n) and S < claim
print(f"B. n = {n}: P = {P}, S = {S}, x = b = {x}, total = {total}, T(3) = {T(n)}")
print(f"   local step of subcase 2.2.3 asserts S >= 6|A| = {claim}; here S = {S} < {claim}: {S < claim}")
print(f"   per star: crossings with the spokes = {len(pairs)} >= 2 (hypothesis of subcase 2.2.3): {len(pairs) >= 2}")
tau = T(n) - T(n - 1)
cost = 2 * Z(7) + len(pairs)   # crossings in which one star takes part
print(f"   deletion inequality (Theorem 7.1(e)) needs <= tau(3) - 1 = {tau - 1}; one star takes part in {cost}: violated = {cost > tau - 1}")
p = 3; Kp = 9 * (p - 1) - tau + 1
print(f"   Lemma 8.4(i) needs D(s) >= K' = {Kp}; all three stars have the same slot, so D(s) = 0 there: violated = {0 < Kp}")
okB = okB and len(pairs) >= 2 and cost > tau - 1 and 0 < Kp
ok = ok and okB
print("This drawing is not a counterexample to Theorem 1.1: it has", total, "crossings, more than T(3) =", T(n))
print("ALL OK:", ok)
sys.exit(0 if ok else 1)
