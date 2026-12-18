# Programs

Pure Python 3 (3.9 or later; tested with 3.12), standard library only. Exact rational arithmetic
where geometry is involved. **The proof in `paper/note.md` does not depend on these programs**: they
check finite instances of identities and inequalities that the text proves by hand, the explicit
upper-bound drawings, and Example 2.1.

## Replay

From the root of the repository:

```
nice -n 15 python3 -I programs/run_all.py          # all checks, about 100 s on one core
```

`run_all.py` runs each program, writes its output to `programs/logs/<name>.log`, and writes the
aggregate flag to `programs/logs/run_all.log`. It exits with code 0 only if every program exits with
code 0 and prints `ALL OK: True`. Single programs:

```
python3 -I programs/check_lemmas.py
python3 -I programs/q_slots.py 6
python3 -I programs/check_upper.py 24
python3 -I programs/upper_family.py 24
python3 -I programs/upper_breakdown.py 2 3 4 5 6 7 8 9 10
python3 -I programs/check_round2.py 80      # about 7 s
python3 -I programs/check_round2.py 160     # about 80 s
python3 -I programs/stress_test.py
```

Seed 1 is used only for the random examples of `check_round2.py`, item 5 (not used by the proof).

## What each program asserts

| Program | Asserted (part of `ALL OK`) | Printed only |
|---|---|---|
| `check_lemmas.py` | item 1: `T(n)` in an equivalent form of (3.2); item 2: `sum_l d_v(s,l) = Z(m)`; item 3: minimum `Z(m)+1` of Lemma 6.4 for `m = 3..8`; item 4: the count of Theorem 7.1(d); item 5: the substitution of Proposition 4.2; (3.3), (3.4) | |
| `q_slots.py 6` | `Q(rho_s, rho_t) = 9 - delta(s,t)` (Lemma 6.5) | |
| `check_upper.py 24` | A: the base drawing of Section 5 (six crossings at the listed pairs, none outside, total 7); B: for `n <= 24`, in each disc every pair of non-rim segments of the explicit family, adjacent edges included; no crossing of adjacent edges, no pair crossing twice, total `T(n)` with the rim crossings added separately | |
| `upper_family.py 24` | the explicit family has exactly `T(n)` crossings for `n <= 24` | the parameters tried |
| `upper_breakdown.py 2 ... 10` | the total `T(n)` | the crossing types |
| `check_round2.py N` | items 1 to 6: the 36 clean pairs; the 114 and 108 orders and minimum `Q >= 4` (Remark after Lemma 8.3); identities on `Z_6`; the walk inequality (Lemma 8.2(iii)) for arc sequences of length `<= 4`; `Phi < 0` and the final count `>= T(n) + 11` for all admissible tuples with `3 <= n <= N` (Proposition 9.1); random checks of Lemma 8.4; the counts of Lemma 6.3 | the minima, the largest `Phi` (`-21/2`), the number of tuples |
| `stress_test.py` | Example 2.1: exactly four inner crossings (exact arithmetic); `P = 27`, `S = 12 < 18`, `x = b = 1` for the three copies by the duplication count (not a geometric check of the three-copy drawing), total `40 >= T(3)`; the deletion inequality and Lemma 8.4(i) fail for this drawing | |

## Numbering

The programs and the note use the numbering of `paper/note.md`. The project's version 2.1 used other
numbers: Lemma 2.1 → Lemma 4.1, Proposition 2.2 → 4.2, Theorem U → 5.1, Lemmas 1–5 → 6.1–6.5,
Theorem L → 7.1, Lemma 5′ → 8.1, Lemmas 6, 7, 8 → 8.2, 8.3, 8.4, Proposition 3 → 9.1. The programs are
copies of the version 2.1 programs with updated comments, and `stress_test.py` is new.

## Recorded run

`logs/run_all.log` (18 December 2026): all eight checks `ALL OK=True`, `AGGREGATE ALL OK: True`.
