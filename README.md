# A complete proof of the crossing number of W₆ + Dₙ

**In three sentences.** Take a wheel with a hub and six spokes, add `n` new points, and join each new point to
all seven points of the wheel; this repository contains a proof that every drawing of this graph has at least
`9·⌊n/2⌋·⌊(n−1)/2⌋ + 5·⌊n/2⌋ + n` crossings, and a drawing with exactly this number. The formula was stated
before, in a 2013 paper in Chinese by Zhou and Wang, but we found a step in their proof that does not follow
as written, and our proof avoids that step. The proof was written and checked by AI systems only, and for
`n ≥ 9` it uses the 2026 proofs of Zarankiewicz's formula for the crossing number of `K_{7,k}`.

> **Status.** Written by AI agents (Claude, Anthropic). The proof (version 2.1 of the project) was reviewed
> by AI referees of two model families: GPT-6.3 Astra (OpenAI) and Claude (Anthropic). Neither found an
> error in the proof. Version 1.0 of the note, including the discussion of the 2013 paper (Sections 1 and 2)
> and the explanation in Section 9.2, was then reviewed by two blind AI referees of different model
> families, GPT-6.3 Astra and Claude. Both recommended acceptance with minor revisions; version 1.1 applies
> these revisions. Both AI referees checked the Chinese quotation and our translation against the journal
> PDF; no human reader of Chinese has checked them. **No human mathematician has checked the proof.** The lower bound for `n ≥ 9` is conditional on
> Zarankiewicz's formula `cr(K_{7,k}) = 9Z(k)` (OpenAI preprint of 23 September 2026 with a Lean
> formalization; written proof in arXiv:2611.21516, Theorem 2); we did not audit those proofs. For `n ≤ 8`
> only classical cases are used. **The formula is due to Zhou and Wang (2013)**, who stated it under
> Zarankiewicz's conjecture for part size 7.

**Version 1.1 (18 December 2026).** The version numbers 1 to 2.1 that the note mentions are internal
project versions of the proof before version 1.0 of the note; they were not published.

## The statement

Notation: `Z(k) = ⌊k/2⌋·⌊(k−1)/2⌋`. `W₆` is the wheel with a hub `h` and rim vertices `v₀, …, v₅`. `Dₙ` is
the edgeless graph on `n` vertices, and `+` is the join. `cr` is the ordinary crossing number.

**Theorem 1.1.** For every `n ≥ 0`,

```
cr(W₆ + Dₙ) = T(n) := 9Z(n) + 5⌊n/2⌋ + n.
```

The upper bound holds for all `n` without conditions. The lower bound uses `cr(K_{7,k}) ≥ 9Z(k)` for
`k ≤ n + 2`; for `n ≤ 8` this needs only `k ≤ 9` (Kleitman 1970, Woodall 1993).

This is the case `m = 6` of the conjecture of Berežný and Staš (Carpathian J. Math. 36 (2020) 381–390):
`cr(W_m + D_n) = Z(m+1)Z(n) + (Z(m) − 1)⌊n/2⌋ + n`.

The note: [`paper/note.pdf`](paper/note.pdf) (16 pages), [`paper/note.md`](paper/note.md) (reference
text; it also contains the Chinese original of the quoted step), [`paper/note.tex`](paper/note.tex) (made
from the reference text by [`tools/md2tex.py`](tools/md2tex.py)).

## What is new and what is not

| Item | Status |
|---|---|
| The formula `cr(W₆ + Dₙ) = T(n)` | **Not new as a statement.** Zhou Zhidong and Wang Jing, *On the crossing numbers of W₆ × Sₙ*, Operations Research Transactions 17(2) (2013) 10–18 (in Chinese), Theorem 0.1 on page 12, under Zarankiewicz's conjecture for `m = 7`. [Journal page](https://www.ort.shu.edu.cn/EN/abstract/abstract180.shtml). Berežný and Staš (2020) conjecture the general formula and do not list `m = 6` among the cases established for all `n`. The keywords of the 2013 paper include "join product", and its Chinese introduction announces the join result. |
| A complete, self-contained proof | Ours (Sections 3 to 9 of the note). Several reductions also occur in the 2013 paper and are attributed there: the pair lemma, the deletion of a pair of stars with `cr(K_{3,7}) = 9`, the bound through `K_{1,6,n}`. |
| The step in subcase 2.2.3 of the 2013 proof | We explain why the inference is not justified as written (Section 2): a subtraction of two graph minima, then "at least two per star" raised to `6|A|`. A good drawing shows that the local claim fails (Example 2.1). It is **not** a counterexample to the theorem, and we do not claim that the 2013 proof cannot be repaired. |
| How our proof avoids it | A deletion inequality controls the combined crossings of the spokes, including spokes that leave the inner disc and come back (Section 9.2). |
| Validity for all `n` | Conditional on the 2026 proofs of Zarankiewicz's formula. For `n ≤ 8` from classical inputs; this range is a property of our proof's dependencies, and we claim no priority for it. |
| The general conjecture `W_m + D_n`, `m ≥ 7` | **Not proved here.** |

## How to check

**Read.** The note is short. The key parts are Section 2 (the 2013 step), Lemma 6.3 (separation in a disc),
Lemma 8.2 (walk lemma), Lemma 8.4 (gain of one spoke) and Proposition 9.1.

**Run the checks.** Python 3.9 or later, standard library only, from the root of the repository:

```
nice -n 15 python3 -I programs/run_all.py      # about 100 s; logs in programs/logs/
```

The proof does not depend on computation; the programs check finite instances of identities that the text
proves by hand, the explicit drawings, and Example 2.1. See [`programs/README.md`](programs/README.md) for
single commands and what each program asserts. The recorded run (`programs/logs/run_all.log`) has all eight
checks `ALL OK=True`.

**Rebuild the note.** `python3 tools/md2tex.py`, then `python3 tools/compare_md_tex.py` (compares the
mathematics and the words of the two files), then `cd paper && tectonic note.tex`.

## Status and risks

See [`STATUS.md`](STATUS.md). The main risks: no human review; the dependence on the 2026 preprints for
`n ≥ 9`; the Chinese text was read and checked by AI systems only and should be checked by a human reader of Chinese.

## Licence

Text (the note, README, STATUS): [CC BY 4.0](LICENSE-CC-BY-4.0.txt). Programs: [MIT](LICENSE).
The 2013 paper is not included in this repository; it is cited with its journal address.
