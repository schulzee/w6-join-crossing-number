"""(copy of the version 1 script, as in v2.1; import path and final flag added.)
Crossing types of the explicit drawing of upper_family.py for the given n."""
import sys, math, itertools
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from upper_drawing import rat, V, m, proper_cross, boundary_point, target
from fractions import Fraction as Fr
def build(n, ang1=2*math.pi*0.37/12, ang2=2*math.pi*0.41/12, j=3, r=0.05):
    a, c = n // 2, n - n // 2
    h = (rat(0.003), rat(-0.002))
    ins = [(rat(r*(i+1)*math.cos(ang1) + 1e-4*i*i), rat(r*(i+1)*math.sin(ang1) - 2e-4*i)) for i in range(a)]
    outs = [(rat(r*(k+1)*math.cos(ang2) + 1e-4*k*k), rat(r*(k+1)*math.sin(ang2) - 2e-4*k)) for k in range(c)]
    s1, s2 = [], []
    for l in range(m): s1.append((h, V[l], ('h', 'v%d' % l), 'spoke'))
    for i, t in enumerate(ins):
        for l in range(m): s1.append((t, V[l], ('i%d' % i, 'v%d' % l), 'Rin%d' % i))
        s1.append((t, h, ('i%d' % i, 'h'), 'Hin%d' % i))
    for k, t in enumerate(outs):
        for l in range(m): s2.append((t, V[l], ('o%d' % k, 'v%d' % l), 'Rout%d' % k))
        P = boundary_point(j, Fr(1, 2) + Fr(k, 10**4)); eid = ('o%d' % k, 'h')
        s2.append((t, P, eid, 'Hout%d' % k)); s1.append((P, h, eid, 'Hout%d' % k))
    return s1, s2
from collections import Counter
def kind(lbl): return ''.join(ch for ch in lbl if not ch.isdigit())
if __name__ == "__main__":
    allok = True
    for n in [int(x) for x in sys.argv[1:]]:
        s1, s2 = build(n)
        cnt = Counter()
        for segs in (s1, s2):
            for (a, b, e, L1), (c, d, f, L2) in itertools.combinations(segs, 2):
                if e == f or (set(e[:2]) & set(f[:2])): continue
                if proper_cross(a, b, c, d):
                    cnt[tuple(sorted((kind(L1), kind(L2))))] += 1
        tot = sum(cnt.values()) + (n - n // 2)
        print(n, dict(cnt), "rim:", n - n // 2, "total", tot, "target", target(n))
        if tot != target(n): allok = False
    print("ALL OK:", allok)
    sys.exit(0 if allok else 1)
