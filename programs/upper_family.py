"""(copy of the version 1 script, as in v2.1; only the import path and the final flag changed.)
Deterministic family: inside apexes on a ray, outside apexes on a ray, hub near the centre,
all hub edges of outside apexes enter through one hexagon side. Scan a few parameters and
report the parameters that reach target(n) for every n in a range."""
import sys, math
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from upper_drawing import drawing_count, rat, target, m
from fractions import Fraction as Fr
def family(n, ang1, ang2, hpos, j, fr, r=0.05):
    a, c = n // 2, n - n // 2
    h = (rat(hpos[0]), rat(hpos[1]))
    ins = [(rat(r*(i+1)*math.cos(ang1) + 1e-4*i*i), rat(r*(i+1)*math.sin(ang1) - 2e-4*i)) for i in range(a)]
    outs = [(rat(r*(k+1)*math.cos(ang2) + 1e-4*k*k), rat(r*(k+1)*math.sin(ang2) - 2e-4*k)) for k in range(c)]
    entry = [(j, Fr(fr) + Fr(k, 10**4)) for k in range(c)]
    return drawing_count(h, ins, outs, entry)
N = int(sys.argv[1])
cands = []
for a1 in range(12):
    for a2 in range(12):
        for j in range(6):
            ang1 = 2*math.pi*(a1 + 0.37)/12; ang2 = 2*math.pi*(a2 + 0.41)/12
            ok = True
            for n in range(1, 9):
                try:
                    if family(n, ang1, ang2, (0.003, -0.002), j, Fr(1, 2)) != target(n):
                        ok = False; break
                except ValueError:
                    ok = False; break
            if ok:
                cands.append((a1, a2, j))
print("parameter sets matching n<=8:", len(cands), cands[:10], flush=True)
allmatch = bool(cands)
if cands:
    a1, a2, j = cands[0]
    ang1 = 2*math.pi*(a1 + 0.37)/12; ang2 = 2*math.pi*(a2 + 0.41)/12
    for n in range(1, N + 1):
        v = family(n, ang1, ang2, (0.003, -0.002), j, Fr(1, 2))
        print(f"n={n}: {v} target={target(n)} {'MATCH' if v == target(n) else 'DIFF'}", flush=True)
        if v != target(n): allmatch = False
print("ALL OK:", allmatch)
sys.exit(0 if allmatch else 1)
