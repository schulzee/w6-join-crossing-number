"""Finite checks for paper/note.md, sections 6-9 (m = 6). Pure Python 3, no dependencies.
(copy of the round-2 script, as in v2.1. Changes: item 1 also builds the 108 cut orders; item 4 also
checks the surplus T(n)+11; new item 6; the aggregate flag includes every item; exit code.)

1. Rotations: (a) Q(A_s,A_t) = 9 - delta(s,t) for all clean rotations (Lemma 6.5 table);
   (b) the 114 orders obtained from some A_t by moving one rim label v_j to any position (a
   relaxation that contains all beta rotations, and also the 6 clean ones); (c) the 108 cut
   orders: v_j moved into one of the four arcs not incident with v_j, h in any of the six gaps
   of the resulting order of six rim labels. Min Q over (b) and (c) (Woodall's Q = swaps from X
   to the reverse of Y). Remark after Lemma 8.3 only; the proof of Lemma 8.3 does not use it.
2. Identities on Z_6: delta(s,t)+delta(s+3,t) = 3; dv(s,l) = (delta(s,l-1)+delta(s,l)-1)/2;
   second difference of delta(.,t) at s is 2[t=s] - 2[t=s+3]; sum_l dv(s,l) = 6.
3. Walk inequality: delta(s,a1)+delta(a1,a2)+...+delta(a_{r-1},a_r)+dv(a_r,l) >= dv(s,l)
   for all s,l and all arc sequences of length r <= 4.
4. Closing inequality: for every n in [3, NMAX], every b >= 1, c = p - floor(n/2) with
   1 + b + q_h <= c, q_beta + q_h <= q = n - p, the number 5p/2 - 2K' - o is < 0, where
   K' = 9(p-1) + o + 3 q_beta + q_h - Delta(n) + 1 and o = q - q_beta - q_h; and the final
   count 9Z(n) + 5p + n + q_h + b >= T(n) (contradiction with cr_D <= T(n) - 1).
5. Random check of Lemma 8.4(i) (min of D over Z_6 is attained at an occupied slot)
   and of V_l <= 5p/2 - A* , G_l <= V_l - D(a) <= 5p/2 - 2A*.
Usage: python3 check_round2.py [NMAX]"""
import sys, random
from collections import deque
from fractions import Fraction
m = 6; N = 7; H = 0
def canon(seq):
    i = seq.index(0); return tuple(seq[i:] + seq[:i])
def nbrs(c):
    c = list(c)
    for i in range(N):
        d = c[:]; j = (i + 1) % N; d[i], d[j] = d[j], d[i]; yield canon(d)
def bfs(src):
    dist = {src: 0}; dq = deque([src])
    while dq:
        u = dq.popleft()
        for w in nbrs(u):
            if w not in dist: dist[w] = dist[u] + 1; dq.append(w)
    return dist
def A(s):  # zero-based slots 0..5; rim labels 1..6; hub between v_s and v_{s+1} (1-based s)
    rim = list(range(1, m + 1)); return canon(rim[:s] + [H] + rim[s:])
def rev(c): return canon(list(reversed(c)))
ok = True
# 1. beta rotations
betas = set()
for t in range(1, m + 1):
    base = list(A(t))
    for j in range(1, m + 1):
        rest = [x for x in base if x != j]
        for pos in range(len(rest)):
            betas.add(canon(rest[:pos] + [j] + rest[pos:]))
qmin = None
for s in range(1, m + 1):
    d = bfs(A(s))
    for b in betas:
        q = d[rev(b)]
        qmin = q if qmin is None else min(qmin, q)
    for t in range(1, m + 1):
        if d[rev(A(t))] != 9 - min((s - t) % m, (t - s) % m): ok = False
# (c) cut orders: boundary order of v_x (x != j) and y on arc A_c (c not in {j-1, j}),
# y relabelled v_j; then h inserted in one of the 6 gaps.  Rim labels 1..6 as in A(s).
cuts = set()
for j in range(1, m + 1):
    for c in range(1, m + 1):              # arc from label c to label c+1 (cyclic, 1..6)
        if c == j or c % m + 1 == j: continue   # arcs incident with v_j
        order = []
        for x in range(1, m + 1):
            if x != j: order.append(x)
            if x == c: order.append(j)      # y sits after v_c, before v_{c+1}
        for g in range(len(order)):
            cuts.add(canon(order[:g + 1] + [H] + order[g + 1:]))
cleans = {A(t) for t in range(1, m + 1)}
cmin = None
for s in range(1, m + 1):
    d = bfs(A(s))
    for b in cuts:
        q = d[rev(b)]
        cmin = q if cmin is None else min(cmin, q)
print("1. (a) Q(A_s,A_t) = 9 - delta:", ok)
print("   (b) relaxation: moved-label orders:", len(betas), "min Q(A_s, .) =", qmin)
print("   (c) cut orders:", len(cuts), "(disjoint from clean:", cuts.isdisjoint(cleans),
      "; subset of (b):", cuts <= betas, "; (b) minus clean = (c):", (betas - cleans) == cuts,
      ") min Q(A_s, .) =", cmin)
ok1 = ok and qmin >= 4 and cmin >= 4 and len(cuts) == 108 and len(betas) == 114 \
      and cuts.isdisjoint(cleans) and (betas - cleans) == cuts
# 2. identities
def delta(s, t): return min((s - t) % m, (t - s) % m)
def dv(s, l): return min(delta(s, l), delta(s, (l - 1) % m))
ok2 = True
for s in range(m):
    if sum(dv(s, l) for l in range(m)) != 6: ok2 = False
    for t in range(m):
        if delta(s, t) + delta((s + 3) % m, t) != 3: ok2 = False
        if 2 * dv(s, t) != delta(s, (t - 1) % m) + delta(s, t) - 1: ok2 = False
        sd = delta((s - 1) % m, t) + delta((s + 1) % m, t) - 2 * delta(s, t)
        if sd != 2 * (t == s) - 2 * (t == (s + 3) % m): ok2 = False
print("2. identities on Z_6:", ok2)
# 3. walk inequality
from itertools import product
ok3 = True
for s in range(m):
    for l in range(m):
        for r in range(1, 5):
            for arcs in product(range(m), repeat=r):
                tot = delta(s, arcs[0]) + sum(delta(arcs[i], arcs[i + 1]) for i in range(r - 1)) + dv(arcs[-1], l)
                if tot < dv(s, l): ok3 = False
print("3. walk inequality (r <= 4):", ok3)
# 4. closing inequality
def Z(k): return (k // 2) * ((k - 1) // 2)
def T(n): return 9 * Z(n) + 5 * (n // 2) + n
NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 400
ok4 = True; worst = None; cases = 0
for n in range(3, NMAX + 1):
    Dn = T(n) - T(n - 1); r = n // 2
    for p in range(r + 2, n + 1):
        q = n - p; c = p - r
        for b in range(1, c):
            for qh in range(0, c - b):          # q_h <= c - 1 - b
                if qh > q: break
                for qb in range(0, q - qh + 1):
                    o = q - qb - qh
                    K = 9 * (p - 1) + o + 3 * qb + qh - Dn + 1
                    val = Fraction(5 * p, 2) - 2 * K - o
                    cases += 1
                    if val >= 0: ok4 = False
                    if worst is None or val > worst[0]: worst = (val, n, p, b, qh, qb)
                    if 9 * Z(n) + 5 * p + n + qh + b < T(n) + 11: ok4 = False
print(f"4. closing inequality (and final count >= T(n)+11) for 3 <= n <= {NMAX}: {ok4} ({cases} cases; largest value of 5p/2-2K'-o = {worst[0]} at n,p,b,qh,qb = {worst[1:]})")
# 5. random check of the D/V bounds
random.seed(1)
ok5 = True
for _ in range(20000):
    ps = [random.choice([0, 0, random.randint(0, 40)]) for _ in range(m)]
    if sum(ps) == 0: continue
    p = sum(ps)
    D = [sum(ps[t] * delta(s, t) for t in range(m)) for s in range(m)]
    V = [sum(ps[s] * dv(s, l) for s in range(m)) for l in range(m)]
    Amin = min(D)
    if min(D[s] for s in range(m) if ps[s] > 0) != Amin: ok5 = False
    for l in range(m):
        if 2 * V[l] != D[(l - 1) % m] + D[l] - p: ok5 = False
        if Fraction(V[l]) > Fraction(5 * p, 2) - Amin: ok5 = False
        for a in range(m):
            G = sum(ps[s] * (dv(s, l) - delta(s, a)) for s in range(m))
            if G != V[l] - D[a] or Fraction(G) > Fraction(5 * p, 2) - 2 * Amin: ok5 = False
print("5. random D/V checks (min at occupied slot, 2V_l = D(l-1)+D(l)-p, gain bounds):", ok5)
# 6. boundary counts of Lemma 6.3 (separation in a disc), k leaves u_0..u_{k-1} on a circle.
# Positions: arc i = open arc from u_i to u_{i+1}; a sector is identified with its arc.
# For a start on arc i and an end on arc a (resp. at leaf u_l), L1, L2 are the leaves strictly
# between them in the two directions (the end leaf excluded); the bound is min(|L1|,|L2|).
def between(k, i, end, end_is_leaf):
    # walk forward from arc i to the end; count leaves passed (exclusive of an end leaf)
    if end_is_leaf:
        f = (end - (i + 1)) % k          # leaves u_{i+1}, ..., u_{end-1}
        g = (i - end) % k                # leaves u_i, u_{i-1}, ..., u_{end+1}
    else:
        f = (end - i) % k                # leaves u_{i+1}, ..., u_end
        g = (i - end) % k                # leaves u_i, ..., u_{end+1}
    return min(f, g)
ok6 = True
for s_ in range(m):
    for a in range(m):
        if between(m, s_, a, False) != delta(s_, a): ok6 = False
        if between(m, s_, a, True) != dv(s_, a): ok6 = False
five = [sum(between(5, i, l, True) for l in range(5)) for i in range(5)]
if five != [4] * 5: ok6 = False
print("6. Lemma 6.3 counts: arcs give delta, leaves give dv (m = 6); five-leaf sums", five, ":", ok6)
allok = ok1 and ok2 and ok3 and ok4 and ok5 and ok6
print("ALL OK:", allok)
sys.exit(0 if allok else 1)
