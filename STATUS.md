# Status and open risks (version 1.1)

Date: 2026-12-18. This file lists what is established and what can still be wrong.

| Question | Answer |
|---|---|
| What is claimed? | A complete proof of `cr(W₆ + Dₙ) = 9Z(n) + 5⌊n/2⌋ + n` for all `n ≥ 0`: the upper bound without conditions; the lower bound from `cr(K_{7,k}) ≥ 9Z(k)` for `k ≤ n + 2` (classical for `n ≤ 8`). An analysis of one step of the 2013 proof of Zhou and Wang. |
| What is not claimed? | That the formula is new (it is Theorem 0.1 of Zhou–Wang 2013). That the 2013 proof cannot be repaired. That Example 2.1 is a counterexample to anything except the local inference. Priority for `n ≤ 8`. The conjecture of Berežný and Staš for `m ≠ 6`. |
| Did a human mathematician check the proof? | **No.** |
| Who checked the proof? | Version 2.1 of the proof was read by two blind AI referees in fresh sessions: GPT-6.3 Astra (OpenAI) and Claude Opus 5.5 (Anthropic). Earlier versions had three further AI referee reports (two GPT-6.3 Astra, one Claude). Both version 2.1 referees found no error in the proof. Claude: "accept with minor revisions". GPT-6.3 Astra: "major revisions", because of the 2013 paper; "the conditional mathematics of Theorem 1 survives review". |
| What changed after the version 2.1 referees? | Version 1.0 of the note recasts the result as a new proof of a known formula, credits Zhou–Wang 2013 and the shared reductions, adds Section 2 and Section 9.2, and applies the minor corrections (see below). |
| Who checked the note? | Version 1.0 of the note (all sections, including the new Sections 1, 2 and 9.2) was read by two blind AI referees in fresh sessions: GPT-6.3 Astra (OpenAI) and Claude Opus 5.5 (Anthropic). Both: "accept with minor revisions"; both found no error in the proof. Version 1.1 applies all their revisions (see below). |
| Version numbers | "Version 1", "version 2.1" and "an earlier version" in the note are internal project versions of the proof before version 1.0 of the note; they were not published. |
| Is the proof machine-checked? | No. |
| Does the proof depend on unrefereed work? | For `n ≥ 9`: yes, on Zarankiewicz's formula for `K_{7,k}`, `k ≥ 11` (OpenAI preprint of 23 September 2026 with a Lean formalization; Schaefer–Štefankovič, arXiv:2611.21516, Theorem 2). We did not audit these. |
| Was the Chinese paper read? | Yes, pages 11 to 17 of the journal PDF, by an AI system (images of the pages). The quoted passage of subcase 2.2.3 and our translation are in Section 2.2 of the note. We looked for a justification of the step elsewhere in the paper and found none. Both note referees read pages 10 to 18, compared the quotation and the translation with page 16, and found them faithful (punctuation normalized). No human reader of Chinese has checked them. |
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

## Revisions applied from the version 1.0 note referee reports

| Referee item | Change in version 1.1 |
|---|---|
| Section 3, drawing class (Astra) | Every admissible drawing: edge interiors avoid vertices, finitely many common points, each a proper crossing of exactly two edges (as in OA26); then the standard uncrossing reduction to good drawings. This also covers the smoothing of Lemma 6.1. |
| "Rim edge" (Astra) | Used only for edges of `C`; the edges `t_k v_l` of a star are "edges to the rim" (Sections 3, 5, 6.5, 8.1, 8.3). |
| Section 2.3, item 1, "only if" (both) | Replaced by the identity `S − (μ − ν) = (P + S − μ) − (P − ν)`: the subtraction works if the stars alone cross exactly `cr(K_{7,n})` times; optimality for the larger subgraph is not needed. The objection stays. |
| Example 2.1 scope (Astra) | "A repair must use the global hypothesis" replaced; the example refutes the final step to `6|A|`, not the intermediate bound `6⌊|A|/2⌋`. |
| Berežný–Staš wording (Astra) | Abstract, Section 1.2 and README: they conjecture the general formula and do not list `m = 6` among the established cases; no claim that they call it open. Citation of their 2025 paper (pages 51–52) added. |
| Zhou–Wang visibility (both) | The keywords include "join product", and the Chinese introduction (page 12) announces the join result; the causal guess about later citation omissions is removed. |
| Chinese passage (Astra) | Called a transcription with normalized punctuation; one sentence notes that the words for "the number of crossings is" read as an equality while page 17 uses only the lower bound. |
| Section 9.2 (Astra) | Gain bound `G_l ≤ 5p/2 − 2K'` only for spokes that cross `C`; `G_l = 0` for the other spokes; `O_l = 0 ⇒ G_l ≤ 0`; otherwise `O_l ≥ 1`. Guaranteed charges distinguished from actual counts; the deletion inequality caps the incidence of one star, not every surplus. |
| Section 10 (Astra) | Coarse bound `k ≤ N + 2` and the parity refinement (`N + 1` for even `N`) stated separately; Woodall's classical results involve computation. "Self-contained" qualified by the cited inputs (abstract, Section 1.3). |
| Woodall theorem numbers (Claude) | Checked against the paper: Section 3, Theorem 5 (rotation bound), Theorem 3(c), antidistance on page 661, Theorem 1 and Corollary 1.1 (deletion step). Numbers were correct; the page of the antidistance and the pair-count remark are added. |
| KPV17 reference (Claude) | Checked against the paper: Discuss. Math. Graph Theory 37 (2017) 399–413; Lemma 1 on pages 401–402. Reference completed. |
| Version numbers (Claude) | Explained as internal project versions (Section 1.4, README). |
| Section 11 and `stress_test.py` (both) | `P = 27`, `S = 12`, `x = 1` come from the duplication count, not a geometric check of the three-copy drawing; the docstring no longer says that the outer chord is checked directly. |
| README path (Claude) | The note is at `paper/note.md`, as the README says; no change. |

## Verification record

| Part | Checked by | Result |
|---|---|---|
| Lemmas 4.1 to 8.4, Theorem 7.1, Proposition 9.1 | Two version 2.1 referees, line by line; both re-derived the algebra of Proposition 9.1 and re-ran the programs | No error found |
| Lemma 4.1 (rectangle construction) | Both referees with own exact simulations (fan–fan crossings 6, hub-segment crossings `3n`) | Agrees |
| Upper bound | Explicit coordinates checked exactly (`check_upper.py`); one referee checked the family with an independent intersection program, `n ≤ 24` | Agrees |
| Example 2.1 | Proposed by the GPT-6.3 Astra referee; `programs/stress_test.py` checks the four crossings exactly | Agrees |
| Markdown and LaTeX | `tools/compare_md_tex.py` (mathematics and words equal, the Chinese block excepted) | Equal |
| Note version 1.0 (all sections) | Two blind AI referees (GPT-6.3 Astra, Claude Opus 5.5); both re-ran all eight programs and wrote independent checks of Example 2.1 and the base drawing | Accept with minor revisions; no error in the proof |
| Chinese quotation and translation | Both note referees, against page 16 of the journal PDF | Faithful; punctuation normalized; no human reader of Chinese |
| Human review | — | none |

## Open risks

- No human review of the proof or of the translation; the Chinese text was checked by AI systems only.
- The 2026 proofs of Zarankiewicz's formula are recent; the lower bound for `n ≥ 9` depends on them.
- We did not audit the other cases of the 2013 proof.
- One of the two note referees (Claude) is of the same model family as the authors; the other (GPT-6.3 Astra) is not.
