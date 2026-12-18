# Status and open risks (version 1.0)

Date: 2026-12-18. This file lists what is established and what can still be wrong.

| Question | Answer |
|---|---|
| What is claimed? | A complete proof of `cr(W₆ + Dₙ) = 9Z(n) + 5⌊n/2⌋ + n` for all `n ≥ 0`: the upper bound without conditions; the lower bound from `cr(K_{7,k}) ≥ 9Z(k)` for `k ≤ n + 2` (classical for `n ≤ 8`). An analysis of one step of the 2013 proof of Zhou and Wang. |
| What is not claimed? | That the formula is new (it is Theorem 0.1 of Zhou–Wang 2013). That the 2013 proof cannot be repaired. That Example 2.1 is a counterexample to anything except the local inference. Priority for `n ≤ 8`. The conjecture of Berežný and Staš for `m ≠ 6`. |
| Did a human mathematician check the proof? | **No.** |
| Who checked the proof? | Version 2.1 of the proof was read by two blind AI referees in fresh sessions: GPT-6.3 Astra (OpenAI) and Claude Opus 5.5 (Anthropic). Earlier versions had three further AI referee reports (two GPT-6.3 Astra, one Claude). Both version 2.1 referees found no error in the proof. Claude: "accept with minor revisions". GPT-6.3 Astra: "major revisions", because of the 2013 paper; "the conditional mathematics of Theorem 1 survives review". |
| What changed after the referees? | The note recasts the result as a new proof of a known formula, credits Zhou–Wang 2013 and the shared reductions, adds Section 2 and Section 9.2, and applies the minor corrections (see below). **This new text has not been refereed.** |
| Is the proof machine-checked? | No. |
| Does the proof depend on unrefereed work? | For `n ≥ 9`: yes, on Zarankiewicz's formula for `K_{7,k}`, `k ≥ 11` (OpenAI preprint of 23 September 2026 with a Lean formalization; Schaefer–Štefankovič, arXiv:2611.21516, Theorem 2). We did not audit these. |
| Was the Chinese paper read? | Yes, pages 11 to 17 of the journal PDF, by an AI system (images of the pages). The quoted sentence of subcase 2.2.3 and our translation are in Section 2.2 of the note. We looked for a justification of the step elsewhere in the paper and found none. A reader of Chinese should check the translation. |
| Was anything published or was anybody contacted? | No. This repository was prepared locally. |

## Corrections applied from the version 2.1 referee reports

From the Claude referee:

1. Section 5: the explicit point `t_in = (2, 1)` is not on the ray opposite to `M`; the text now states only the properties used, and notes that `(3, 2)` on that ray also works.
2. Section 3: (3.2) is checked by the program in an equivalent form; the text says so.
3. Lemma 4.1: the labels `L`, `R` of the two strands of a spoke follow the horizontal order of their ports on both sides of the rectangle.
4. Salazar's exposition is cited as version 2 (25 November 2026), whose Section 11 records the bipartite consequence.

From the GPT-6.3 Astra referee:

1. Prior work: Zhou–Wang 2013 is credited in the abstract and the introduction; the negative search statement is removed; the shared reductions are attributed (pair lemma = their Lemma 1.2; pair deletion with `K_{3,7}` = their Case 1; the `K_{1,6,n}` rim bound = their Case 2; upper drawing = their Figure 2).
2. Lemma 6.1 credits Lemma 1 of Klešč–Petrillová–Valo (2017).
3. Lemma 6.3: the end point on an arc is on the open arc (relative interior); the last inference is stated with the correct quantifiers; the case `k = 2` is named; the remark on subarcs requires consecutive contacts with `C` and an edge distinct from those of `R`.
4. Section 5: the general description is restricted to the explicit affine regular hexagon; the duplication sentence says "outside `B`, against unaffected edges".
5. Lemma 6.4: "at least `d − 1`" for each spoke. Lemma 6.5: the common orientation is fixed.
6. Section 3 defines the ordinary point-count crossing number before good drawings.
7. Section 11 distinguishes asserted checks from printed statistics, and says that the rim crossings of the explicit family are added separately.
8. Section 9.2 explains how Lemmas 8.2 to 8.4 and the deletion inequality control the combined spoke contribution, including returning spokes.

## Verification record

| Part | Checked by | Result |
|---|---|---|
| Lemmas 4.1 to 8.4, Theorem 7.1, Proposition 9.1 | Two version 2.1 referees, line by line; both re-derived the algebra of Proposition 9.1 and re-ran the programs | No error found |
| Lemma 4.1 (rectangle construction) | Both referees with own exact simulations (fan–fan crossings 6, hub-segment crossings `3n`) | Agrees |
| Upper bound | Explicit coordinates checked exactly (`check_upper.py`); one referee checked the family with an independent intersection program, `n ≤ 24` | Agrees |
| Example 2.1 | Proposed by the GPT-6.3 Astra referee; `programs/stress_test.py` checks the four crossings exactly | Agrees |
| Markdown and LaTeX | `tools/compare_md_tex.py` (mathematics and words equal, the Chinese block excepted) | Equal |
| Human review | — | none |

## Open risks

- No human review of the proof or of the translation.
- The 2026 proofs of Zarankiewicz's formula are recent; the lower bound for `n ≥ 9` depends on them.
- The new text of the note (Sections 1, 2, 9.2) was not refereed.
- We did not audit the other cases of the 2013 proof.
