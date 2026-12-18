"""Finite checks for the combinatorial facts used in paper/note.md (copy of the version 1
script as in v2.1; an aggregate flag and an exit code were added).

1. Identity: target(m,n) = Z(m+1,n+1) - floor(m/2)floor(n/2) + ceil(n/2).
2. Sector sum: sum_{j=0}^{m-1} min(j, m-1-j) = Z(m).
3. Pair-lemma minimum: for m+1 points on a circle (one is the hub h), the minimum of
   sum over spokes (d(h,v)-1) + sum over rim edges (d(v_i,v_{i+1})-1), over all placements,
   is Z(m)+1, where d is the cyclic distance between positions.
4. y=0 counting: Z(m+1)Z(n) + n + (Z(m)-1)p >= target for p >= floor(n/2)+1.
5. Ho-type substitution: cr(K_{1,6,n}) formula = 9Z(n)+6floor(n/2) from Ho's inequalities with Z.
"""
from itertools import permutations

def Z(k):
    return (k // 2) * ((k - 1) // 2)

def target(m, n):
    return Z(m + 1) * Z(n) + (Z(m) - 1) * (n // 2) + n

flags = []
ok = True
for m in range(3, 40):
    for n in range(0, 60):
        k1mn = Z(m + 1) * Z(n + 1) - (m // 2) * (n // 2)
        if target(m, n) != k1mn + (n + 1) // 2:
            ok = False; print("identity fails", m, n)
flags.append(ok); print("1. identity target = cr(K_{1,m,n}) + ceil(n/2):", ok)

ok = all(sum(min(j, m - 1 - j) for j in range(m)) == Z(m) for m in range(1, 60))
flags.append(ok); print("2. sector sum = Z(m):", ok)

def pair_min(m):
    N = m + 1
    best = None
    # positions 0..m on a cycle; hub at position 0 (rotation symmetry); rim vertex i at pos[i]
    for perm in permutations(range(1, N)):
        pos = list(perm)
        d = lambda a, b: min((a - b) % N, (b - a) % N)
        cost = sum(d(0, p) - 1 for p in pos)
        cost += sum(d(pos[i], pos[(i + 1) % m]) - 1 for i in range(m))
        if best is None or cost < best:
            best = cost
    return best

for m in range(3, 9):
    pm = pair_min(m)
    flags.append(pm == Z(m) + 1)
    print(f"3. pair minimum m={m}: {pm}  Z(m)+1={Z(m)+1}  {'OK' if pm == Z(m)+1 else 'FAIL'}")

ok = True
for m in range(3, 30):
    for n in range(1, 80):
        p = n // 2 + 1
        if Z(m + 1) * Z(n) + n + (Z(m) - 1) * p < target(m, n) + (Z(m) - 1):
            ok = False
flags.append(ok); print("4. y=0 count exceeds target by >= Z(m)-1:", ok)

def Zb(a, b):
    return Z(a) * Z(b)
ok = True
for n in range(1, 200):
    want = 9 * Z(n) + 6 * (n // 2)
    m = 6
    if n % 2 == 0:
        lb = Zb(m + 1, n + 1) - (n * (m // 2) * ((m + 1) // 2)) // m
    else:
        lb2 = (Zb(m + 1, n + 2) + Zb(m + 1, n) - (m // 2) * (m // 2 + n - 1))
        assert lb2 % 2 == 0
        lb = lb2 // 2
    if lb != want:
        ok = False; print("Ho substitution mismatch", n, lb, want)
flags.append(ok); print("5. Ho inequalities + Zarankiewicz give 9Z(n)+6floor(n/2) for K_{1,6,n}:", ok)

ok = all(target(6, n) - target(6, n - 2) == 9 * (n - 2) + 7 for n in range(2, 500))
flags.append(ok); print("6. T(n) - T(n-2) = 9(n-2) + Z(6) + 1:", ok)
ok = all(target(6, n) - target(6, n - 1) == (9 * (n // 2 - 1) + 6 if n % 2 == 0 else 9 * (n // 2) + 1) for n in range(1, 500))
flags.append(ok); print("7. Delta(n) = 9(s-1)+6 (n=2s), 9s+1 (n=2s+1):", ok)

import sys
print("ALL OK:", all(flags))
sys.exit(0 if all(flags) else 1)
