"""Q(A_s, A_t) for the rotations A_s = (v1 .. vs h v_{s+1} .. vm), m = 6 (7 elements).
Q(X, Y) = minimum number of swaps of cyclically adjacent elements that turn X into the
inverse (reverse) of Y (Woodall 1993). Computed by BFS on cyclic orders."""
from collections import deque
import sys
m = int(sys.argv[1]) if len(sys.argv) > 1 else 6
N = m + 1
def canon(seq):
    i = seq.index(0)
    return tuple(seq[i:] + seq[:i])
def neighbours(c):
    c = list(c)
    for i in range(N):
        d = c[:]
        j = (i + 1) % N
        d[i], d[j] = d[j], d[i]
        yield canon(d)
def bfs(src):
    dist = {src: 0}
    dq = deque([src])
    while dq:
        u = dq.popleft()
        for w in neighbours(u):
            if w not in dist:
                dist[w] = dist[u] + 1
                dq.append(w)
    return dist
H = 0  # hub label 0; rim labels 1..m
def A(s):
    rim = list(range(1, m + 1))
    return canon(rim[:s] + [H] + rim[s:])
def rev(c):
    return canon(list(reversed(c)))
Z = lambda k: (k // 2) * ((k - 1) // 2)
ok = True
for s in range(1, m + 1):
    d = bfs(A(s))
    for t in range(1, m + 1):
        q = d[rev(A(t))]
        delta = min((s - t) % m, (t - s) % m)
        if q != Z(N) - delta:
            ok = False
        print(f"s={s} t={t} Q={q} Z(m+1)-delta={Z(N)-delta}")
print("Q(A_s,A_t) == Z(m+1) - delta(s,t) for all s,t:", ok)
print("ALL OK:", ok)
sys.exit(0 if ok else 1)
