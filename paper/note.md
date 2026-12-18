# A complete proof of the crossing number of $W_6+D_n$

AI-generated; not checked by a human mathematician; version 1.1 of this note; see Section 1.4. 2026-12-18.

## Abstract

Let $W_6$ be the wheel with a hub and six rim vertices, $D_n$ the edgeless graph on $n$ vertices, and $Z(k)=\lfloor k/2\rfloor\lfloor (k-1)/2\rfloor$. We give a complete proof, self-contained apart from the cited inputs of Section 4, that $\operatorname{cr}(W_6+D_n)=9Z(n)+5\lfloor n/2\rfloor+n$ for every $n\ge 0$, conditional on Zarankiewicz's formula $\operatorname{cr}(K_{7,k})=9Z(k)$ for $k\le n+2$. This formula is the case $m=6$ of a conjecture of Berežný and Staš (2020). It is not new as a statement: Zhou and Wang (2013, in Chinese) stated it as their Theorem 0.1, under Zarankiewicz's conjecture for part size 7. Berežný and Staš conjectured the general formula and did not list $m=6$ among the cases established for all $n$. We analyse one step of the 2013 proof (subcase 2.2.3), in which the number of crossings of the spokes is obtained by a subtraction of two graph minima and then raised from two to six per star; we explain why this inference is not justified as written and give a good drawing in which the local claim fails. That drawing is not a counterexample to the theorem, and we do not claim that the 2013 proof cannot be repaired. Our proof controls the combined spoke contribution, including spokes that leave and enter the inner disc again, by a deletion inequality, and it does not use the subtraction step. Zarankiewicz's formula for all part sizes is now available (OpenAI preprint of 23 September 2026 with a Lean formalization; written proof by Schaefer and Štefankovič, arXiv:2611.21516, Theorem 2), so the formula holds for all $n$ conditional on these 2026 works; for $n\le 8$ our proof uses only the classical cases $k\le 9$. **Status.** The proof was written by AI agents and reviewed by blind AI referees of two model families; no human mathematician has checked it.

## 1. Introduction

### 1.1 The result

The *crossing number* $\operatorname{cr}(G)$ of a graph $G$ is the least number of crossing points in a drawing of $G$ on the sphere (or in the plane). The *join* $G+H$ of two disjoint graphs consists of $G$, $H$ and all edges between them. The graph $W_6+D_n$ is the wheel $W_6$ (a hub joined to the six vertices of a 6-cycle) together with $n$ further vertices, each joined to all seven vertices of the wheel. Put

```math
T(n)=9Z(n)+5\lfloor n/2\rfloor+n,\qquad Z(k)=\lfloor k/2\rfloor\lfloor (k-1)/2\rfloor .
```

**Theorem 1.1.**
For every $n\ge 0$, $\operatorname{cr}(W_6+D_n)\le T(n)$. For every $n\ge 0$, $\operatorname{cr}(W_6+D_n)\ge T(n)$ if $\operatorname{cr}(K_{7,k})\ge 9Z(k)$ for all $k\le n+2$. In particular $\operatorname{cr}(W_6+D_n)=T(n)$ for $n\le 8$ from classical inputs only, and for all $n$ if the 2026 proofs of Zarankiewicz's formula [OA26, SS26] are correct.
<!-- end -->

Labels used below: PROVED (a complete argument in this note), COMPUTED (a finite check with a replay command, Section 11), CITED (a published or preprint result that we use without proof).

### 1.2 History, and the earlier paper of Zhou and Wang

Berežný and Staš [BS20, abstract and Section 1] conjectured that $\operatorname{cr}(W_m+D_n)=Z(m+1)Z(n)+(Z(m)-1)\lfloor n/2\rfloor+n$ for $m\ge 3$ and $n\ge 1$. For $m=6$ the right side is $T(n)$, because $Z(7)=9$ and $Z(6)=6$. The proved cases that [BS20] lists are $m=3$ (Klešč and Schrötter [KS11]), $m=4$ (Staš [Sta20], Theorem 3.2), $m=5$ ([BS20], Theorem 3.1; [BS20, Section 4] notes an earlier claim in Chinese by Ma and Cai [MC08], which we did not read), $n=1,2$ for all $m$ ([BS20], Theorem 4.2), and $n=3,4,5$ for all $m$ (Klešč, Petrillová and Valo [KPV17], through $S_n+C_m\cong W_m+D_n$). So [BS20] conjectures the general formula and does not list $m=6$ among the cases established for all $n$; it does not call this case open explicitly. Berežný and Staš repeat the general conjecture in 2025 [BS25, pages 51 and 52], and, as far as we found, later papers on these joins do not list $m=6$ as established either.

The formula for $m=6$ was stated earlier. Zhou and Wang [ZW13], *On the crossing numbers of $W_6\times S_n$*, Operations Research Transactions 17(2) (2013), pages 10 to 18, in Chinese, state on page 12, after the hypothesis that Zarankiewicz's conjecture holds for $m=7$:

```math
\text{Theorem 0.1 of [ZW13]:}\quad \operatorname{cr}(W_6\vee nK_1)=9\Bigl\lfloor\frac n2\Bigr\rfloor\Bigl\lfloor\frac{n-1}2\Bigr\rfloor+n+5\Bigl\lfloor\frac n2\Bigr\rfloor\qquad(n\ge 1).
```

The symbol $\vee$ is defined there as the join, so $W_6\vee nK_1$ is our $W_6+D_n$. The title and the English abstract of [ZW13] mention only the Cartesian product $W_6\times S_n$ (their Theorem 0.2). But the keywords of [ZW13], in Chinese and in English, include “join product”, and the Chinese introduction on page 12 announces the join result explicitly. [ZW13] is not cited in the later literature on $W_m+D_n$ that we read; we do not know why. We found [ZW13] only after our proof had been written; an AI referee of our version 2.1 found it. The paper is available from the journal: <https://www.ort.shu.edu.cn/EN/abstract/abstract180.shtml>.

Several reductions of our proof also occur in [ZW13], and we attribute them: an upper-bound drawing (their Figure 2); the bound of seven crossings between the wheel and two stars that do not cross each other (their Lemma 1.2, page 12; our Lemma 6.4); the deletion of such a pair together with $\operatorname{cr}(K_{3,7})=9$ (their Case 1, page 13; our Theorem 7.1(c)); and the use of $\operatorname{cr}(K_{1,6,n})$ to bound the number of crossings on the rim (their Case 2, page 14; our Lemma 6.2). The smoothing argument of our Lemma 6.1 is, in a more general form, Lemma 1 of [KPV17], pages 401 and 402.

### 1.3 What this note contributes

- (a) A complete proof of Theorem 1.1 (Sections 3 to 9), self-contained apart from the cited inputs C1, C3 and C4 of Section 4. It is a revision of our version 2.1, which two AI referees of different model families reviewed (Section 1.4).
- (b) An analysis of one step of the proof in [ZW13], in subcase 2.2.3 on page 16 (Section 2). There the number of crossings between the spokes and the stars is obtained by a subtraction of the minima of $K_{1,6,n}$ and $K_{7,n}$, and then “at least two crossings per clean star” is raised to $6\lvert A\rvert$. We explain why this inference is not justified as written, and we give a good drawing in which the local claim fails (Example 2.1). That drawing is not a counterexample to the theorem, and we do not claim that the proof of [ZW13] cannot be repaired.
- (c) A statement of the present status. Zarankiewicz's formula for $K_{7,k}$ for all $k$ is now available (OpenAI preprint of 23 September 2026 with a Lean formalization [OA26]; written proof by Schaefer and Štefankovič [SS26], Theorem 2). With it, the formula holds for all $n$. Our proof uses $\operatorname{cr}(K_{7,k})\ge 9Z(k)$ only for $k\le n+2$, and by a parity refinement (Section 10) for $n\le 8$ it needs only the classical cases $k\le 9$ (Kleitman, Woodall). This range is a property of the dependencies of our proof; we claim no priority for it.

The main difference from [ZW13] is the treatment of the crossings between the spokes and the stars that do not cross the rim. We never subtract a minimum for one subgraph from a minimum for another. Every count in our proof is a lower bound for crossings of the given drawing itself, and the possible deficit of spoke crossings is controlled through a deletion inequality (Section 9.2).

### 1.4 Status and authorship

> **Status.** This note and the proof were written by AI agents (Claude, Anthropic). The proof (version 2.1 of the project) was reviewed by AI referees of two model families: GPT-6.3 Astra (OpenAI) and Claude (Anthropic), in independent sessions. Both found no mathematical error in the proof. The OpenAI referee asked for a major revision because of the earlier paper [ZW13]; version 1.0 of this note was that revision. Version 1.0, including its new Sections 1, 2 and 9.2, was then reviewed by two blind AI referees of different model families, GPT-6.3 Astra (OpenAI) and Claude (Anthropic), in fresh sessions. Both recommended acceptance with minor revisions, and found no error in the proof; this version 1.1 applies their revisions. Both AI referees compared the Chinese quotation and our translation in Section 2.2 with the journal PDF; no human reader of Chinese has checked them. **No human mathematician has checked the proof.** The lower bound for $n\ge 9$ is conditional on Zarankiewicz's formula for $K_{7,k}$ (the 2026 preprints [OA26, SS26], which we did not audit). The formula itself is due to Zhou and Wang [ZW13], who stated it under Zarankiewicz's conjecture for $m=7$.

The analysis of [ZW13] in Section 2 is ours; the AI referee of OpenAI's model family first pointed to the step and proposed the drawing of Example 2.1. We read the relevant pages of [ZW13] in the journal PDF (pages 11 to 17). Our reading of Chinese mathematical text is that of an AI system; the translation in Section 2.2 should be checked by a human reader of Chinese. The version numbers of the proof that occur in the text (“version 1”, “version 2.1”, “an earlier version”) are internal project versions that preceded this note; they were not published.

### 1.5 Structure

Section 2 discusses the proof of [ZW13]. Section 3 fixes the notation, Section 4 the cited inputs and two bipartite reductions. Section 5 gives the upper bound. Sections 6 to 9 prove the lower bound by a minimal counterexample. Section 10 lists the dependencies, and Section 11 the computational checks.

## 2. The proof of Zhou and Wang

### 2.1 The structure of their proof

We follow the notation of [ZW13]. The hub of $W_6$ is $v_0$ and the rim vertices are $v_1,\dots,v_6$. $E_0$ is the set of the six spokes and $E_c$ the set of the six rim edges. The added vertices are $t_1,\dots,t_n$, and $T_i$ is the set of the seven edges from $t_i$ to $v_0,\dots,v_6$ (so $T_i$ contains the edge to the hub). Then $W_6\vee nK_1=K_{7,n}\cup E_0\cup E_c$, their equation (1.1). The main steps are these.

- Page 12. Lemma 1.1: $\operatorname{cr}(W_6\vee K_1)=1$ and $\operatorname{cr}(W_6\vee 2K_1)=7$ (the second through $W_6\vee 2K_1\cong C_6\vee P_3$ and a result of Klešč). Lemma 1.2: if $\operatorname{cr}_D(T_1,T_2)=0$ in a good drawing $D$, then $\operatorname{cr}_D(W_6,T_1\cup T_2)\ge 7$.
- Page 13. The upper bound comes from the drawing of their Figure 2. The lower bound is proved by induction on $n$ with the base $n=1,2$. A good drawing $D$ with fewer than $T(n)$ crossings is assumed, their (1.2). Case 1: two stars with $\operatorname{cr}_D(T_i,T_j)=0$; deletion of the pair, $\operatorname{cr}(K_{3,7})=9$ and Lemma 1.2 give a contradiction.
- Page 14. Case 2: every two stars cross. They use $\operatorname{cr}(K_{1,6,n})=9Z(n)+6\lfloor n/2\rfloor$ (cited as [15] in the proof; the introduction on page 11 attributes this formula to their reference [14], Huang and Zhao 2006, under Zarankiewicz's conjecture for $m=7$). If the rim takes part in at least $\lceil n/2\rceil$ crossings, the bound follows. Otherwise the rim takes part in at most $\lfloor n/2\rfloor$ crossings, their (1.3). They put $A=\lbrace t_i:\operatorname{cr}_D(T_i,E_c)=0\rbrace$ and $B$ for the other vertices, with $\lvert B\rvert=t\le\lfloor n/2\rfloor$. Case 2.1: the rim crosses itself, $\operatorname{cr}_D(E_c)\ge 1$; a region analysis of $T_n\cup E_c$ (their Figure 4).
- Pages 15 and 16. Case 2.2: $\operatorname{cr}_D(E_c)=0$. Subcase 2.2.1: some $t_i\in A$ with $\operatorname{cr}_D(T_i,E_0)=0$ (Figure 5). Subcase 2.2.2: some $t_i\in A$ with $\operatorname{cr}_D(T_i,E_0)=1$ (Figure 6, four drawings). Subcase 2.2.3: $\operatorname{cr}_D(T_i,E_0)\ge 2$ for all $t_i\in A$.
- Page 17. The end of subcase 2.2.3, and the conclusion by induction.

We read the cases other than subcase 2.2.3 only for their structure. Several of their claims there are of the form “it is easy to verify” for region analyses; we did not audit them and make no statement about them.

### 2.2 The step in subcase 2.2.3

Page 16 of [ZW13], subcase 2.2.3, gives the following argument. The original passage (Chinese; a transcription with normalized spaces and punctuation; reproduced in the Markdown version of this note only) is:

<!-- md-only -->
> 由 (1.1) 式知 $W_6\vee nK_1=K_{1,6,n}\cup E_c=E_0\cup E_c\cup\bigcup_{i=1}^n T_i=K_{7,n}\cup E_0\cup E_c$，其中 $n$ 个 $t_i$ 分成两部分，$\lvert A\rvert$ 个 $t_i$ 与 $E_0$ 交叉，$(n-\lvert A\rvert)$ 个 $t_i$ 与 $E_c$ 交叉。由于 $\operatorname{cr}(K_{1,6,n})=\operatorname{cr}(K_{7,n}\cup E_0)=9\lfloor\frac n2\rfloor\lfloor\frac{n-1}2\rfloor+6\lfloor\frac n2\rfloor$，而由假定著名的Zarankiewicz的猜想对 $m=7$ 的情形成立时，$\operatorname{cr}(K_{7,n})=9\lfloor\frac n2\rfloor\lfloor\frac{n-1}2\rfloor$，知 $E_0$ 与 $n$ 个 $t_i$ 产生的交叉数为 $6\lfloor\frac n2\rfloor$，则 $E_0$ 与 $\lvert A\rvert$ 个 $t_i$ 产生的交叉数为 $6\lfloor\frac{\lvert A\rvert}2\rfloor$，又因为此时 $\operatorname{cr}_D(T_i,E_0)\ge 2$，所以 $E_0$ 与 $\lvert A\rvert$ 个 $t_i$ 产生的交叉为 $6\lfloor\frac{2\lvert A\rvert}2\rfloor=6\lvert A\rvert$。另一方面因为 $\operatorname{cr}_D(T_i,E_c)\ge 1$，所以 $(n-\lvert A\rvert)$ 个 $t_i$ 与 $E_c$ 产生的交叉为 $(n-\lvert A\rvert)$。
<!-- /md-only -->

Our translation:

> “By (1.1), $W_6\vee nK_1=K_{1,6,n}\cup E_c=E_0\cup E_c\cup\bigcup_{i=1}^n T_i=K_{7,n}\cup E_0\cup E_c$, where the $n$ vertices $t_i$ fall into two parts: $\lvert A\rvert$ of the $t_i$ cross $E_0$, and $(n-\lvert A\rvert)$ of the $t_i$ cross $E_c$. Since $\operatorname{cr}(K_{1,6,n})=\operatorname{cr}(K_{7,n}\cup E_0)=9\lfloor\frac n2\rfloor\lfloor\frac{n-1}2\rfloor+6\lfloor\frac n2\rfloor$, and, under the assumption that the famous conjecture of Zarankiewicz holds for $m=7$, $\operatorname{cr}(K_{7,n})=9\lfloor\frac n2\rfloor\lfloor\frac{n-1}2\rfloor$, we know that the number of crossings that $E_0$ makes with the $n$ vertices $t_i$ is $6\lfloor\frac n2\rfloor$; then the number of crossings that $E_0$ makes with the $\lvert A\rvert$ vertices $t_i$ is $6\lfloor\frac{\lvert A\rvert}2\rfloor$. Moreover, since in this case $\operatorname{cr}_D(T_i,E_0)\ge 2$, the crossings of $E_0$ with the $\lvert A\rvert$ vertices $t_i$ are $6\lfloor\frac{2\lvert A\rvert}2\rfloor=6\lvert A\rvert$. On the other hand, since $\operatorname{cr}_D(T_i,E_c)\ge 1$, the crossings of the $(n-\lvert A\rvert)$ vertices $t_i$ with $E_c$ are $(n-\lvert A\rvert)$.”

The Chinese words translated as “the number of crossings is” read as an equality; page 17 uses only the lower bound. On page 17 the proof ends with

```math
\operatorname{cr}_D(W_6\vee nK_1)\ge 6\lvert A\rvert+(n-\lvert A\rvert)+9Z(n)=9Z(n)+n+5\lvert A\rvert\ge 9Z(n)+n+5\lfloor n/2\rfloor,
```

because $\lvert A\rvert=n-t\ge\lceil n/2\rceil$. The term $6\lvert A\rvert$ is the number of crossings between the spokes and the stars of $A$.

### 2.3 Why the inference is not justified as written

The argument contains three steps.

1. *Subtraction.* From $\operatorname{cr}(K_{1,6,n})=9Z(n)+6\lfloor n/2\rfloor$ and $\operatorname{cr}(K_{7,n})=9Z(n)$ the text concludes that in $D$ the spokes and the $n$ stars have $6\lfloor n/2\rfloor$ crossings. In the drawing $D$, the number of crossings of the induced drawing of $K_{1,6,n}$ is the number of crossings among the stars plus the number of crossings between the spokes and the stars. The first inequality bounds only this sum from below. The second inequality bounds the first summand from below. Neither gives a lower bound for the second summand: if the stars cross each other more than $9Z(n)$ times, the spokes can cross the stars fewer than $6\lfloor n/2\rfloor$ times. Let $P$ and $S$ be the two summands (as in Section 3), $\mu=\operatorname{cr}(K_{1,6,n})$ and $\nu=\operatorname{cr}(K_{7,n})$. Then $S-(\mu-\nu)=(P+S-\mu)-(P-\nu)$. Both brackets are nonnegative, but their difference has no prescribed sign. The subtraction gives $S\ge\mu-\nu$ if the stars alone cross exactly $\nu$ times ($P=\nu$); optimality of the drawing for the larger subgraph is not needed. Nothing in the argument gives $P=\nu$ or a comparison of the two excesses.
2. *Restriction to $A$.* The same formula is then applied to the $\lvert A\rvert$ stars of $A$ alone. This has the same problem.
3. *From two to six.* The hypothesis of the subcase is that each star of $A$ crosses the spokes at least twice. This gives directly $2\lvert A\rvert$. The text replaces $\lvert A\rvert$ by $2\lvert A\rvert$ inside the floor of step 2 and obtains $6\lfloor 2\lvert A\rvert/2\rfloor=6\lvert A\rvert$. We see no argument in [ZW13] for this replacement.

We looked for a justification elsewhere in [ZW13] (pages 11 to 17) and did not find one. Subcases 2.2.1 and 2.2.2 treat stars of $A$ with zero or one spoke crossing by region analyses; subcase 2.2.3 has no such analysis. So we regard the step as an *apparent gap* in the proof as written. The final inequality of Theorem 0.1 can still be true, and it is true if our proof is correct; the point is only that the step does not follow from what precedes it.

**Example 2.1 (the local step fails).**
This drawing was proposed by the AI referee of OpenAI's model family for our version 2.1. Start from the base drawing $D_0$ of Section 5 (explicit coordinates there). Delete the outer apex $t_{\mathrm{out}}$. Replace the spoke $e_0=hv_0$ by the segment from $h$ to the midpoint $M$ of the side $v_3v_4$ in the inner disc, followed by the segment from $M$ to $v_0$ in the outer disc. The new spoke crosses the rim once, at $M$, and it no longer crosses the star of $t_{\mathrm{in}}$: the two crossings $(e_0,t_{\mathrm{in}}v_4)$ and $(e_0,t_{\mathrm{in}}v_5)$ disappear, and the star of $t_{\mathrm{in}}$ crosses the spokes exactly 4 times. The drawing is good. Now replace $t_{\mathrm{in}}$ by three copies with the duplication of Section 5. The result is a good drawing of $W_6+D_3$ in which no star crosses the rim, the rim does not cross itself, every two stars cross $Z(7)=9$ times, and every star crosses the spokes 4 times. In the notation of [ZW13], $A$ contains all three vertices, $\operatorname{cr}_D(E_c)=0$, the rim takes part in one crossing ($\le\lfloor 3/2\rfloor$, so (1.3) of [ZW13] holds), and $\operatorname{cr}_D(T_i,E_0)=4\ge 2$ for each $i$. These are the local hypotheses of subcase 2.2.3. The spokes and the stars of $A$ cross $12<18=6\lvert A\rvert$ times. (COMPUTED: `programs/stress_test.py`.)

This drawing is **not a counterexample** to Theorem 1.1 or to Theorem 0.1 of [ZW13]: it has $27+12+1=40$ crossings, much more than $T(3)=17$. It does not satisfy the global hypothesis (1.2) of [ZW13], that the drawing has fewer than $T(n)$ crossings. It shows only that the local inference “each star of $A$ crosses the spokes at least twice, so the spokes and the stars of $A$ cross at least $6\lvert A\rvert$ times” is false for good drawings in general; a proof of the same bound needs additional information, or one can instead bound the total number of crossings. The example refutes the final step to $6\lvert A\rvert$; it does not refute the intermediate bound $6\lfloor\lvert A\rvert/2\rfloor=6$ for these three stars ($12\ge 6$). A surplus of crossings among the stars (here $27$ instead of $9Z(3)=9$) pays for the deficit of spoke crossings. We do not claim that the proof of [ZW13] cannot be repaired.

### 2.4 How our proof avoids the step

In Example 2.1 the three stars have the same rotation, so they cross each other many times. Our proof turns this observation into an inequality. If a minimal counterexample $D$ existed, the deletion of one star would remove at most $T(n)-T(n-1)-1$ crossings (Theorem 7.1(e)). For $n=3$ this is $9$, but in Example 2.1 one star takes part in $9+9+4=22$ crossings. In general, Lemma 8.4 uses the deletion inequality to show that the stars that do not cross the rim cannot be concentrated near one position, and from this it bounds the possible deficit of spoke crossings, spoke by spoke, against the crossings that the same spokes must have outside the rim. Section 9.2 explains this in detail.

## 3. Notation and conventions

**Drawings.** A drawing is on the sphere. Vertices are distinct points, and edges are simple arcs between their ends. In every drawing of this note, including the drawings over which the minimum below is taken, the interior of an edge contains no vertex, two edges have only finitely many common points, and every common point of two edges that is not a common end is a proper (transversal) crossing of exactly these two edges; so no three edges pass through one point (as in [OA26]). $\operatorname{cr}_D$ is the number of crossing points of a drawing $D$, and $\operatorname{cr}(G)$ is the least $\operatorname{cr}_D$ over all drawings of $G$ (the ordinary crossing number, which counts points; in these drawings it is also the number of crossing pairs of edges, counted with multiplicity). A *good* drawing has in addition these properties: adjacent edges do not meet except at their common end, and two edges meet at most once. The standard uncrossing reduction (exchange the parts of two adjacent edges between their common end and a common crossing, or of two edges between two common crossings, and remove the touching point by a small perturbation) gives a drawing with fewer crossings if a drawing is not good. So an optimal drawing can be chosen good, and we always do so. The smoothing in Lemma 6.1 gives a drawing in this class that need not be good. Both closed sides of a simple closed curve on the sphere are closed discs.

**The graph.** $W_6$ has the hub $h$ and the rim vertices $v_0,\dots,v_5$ (indices modulo 6). The rim $C$ is the cycle $v_0v_1\dots v_5$, and the rim edge $v_av_{a+1}$ is called the arc $A_a$. We use “rim edge” only for the six edges of $C$. The spokes are $e_l=hv_l$, and $S_h$ is the set of the six spokes. The vertices $t_1,\dots,t_n$ of $D_n$ are the *apexes*. $T^k$ is the *star* of $t_k$: its six *edges to the rim* $t_kv_l$ (together: the rim part $R_k$) and its hub edge $t_kh$. The stars $T^1,\dots,T^n$ form $K_{7,n}$ with the parts $\lbrace h,v_0,\dots,v_5\rbrace$ and $\lbrace t_1,\dots,t_n\rbrace$. Without the rim edges, $W_6+D_n$ is $K_{1,6,n}$ with the parts $\lbrace h\rbrace$, $\lbrace v_0,\dots,v_5\rbrace$, $\lbrace t_1,\dots,t_n\rbrace$.

**Counts.** For a good drawing $D$ of $W_6+D_n$ let $P=\sum_{i<j}\operatorname{cr}_D(T^i,T^j)$, $S=\sum_k\operatorname{cr}_D(S_h,T^k)$, let $x$ be the number of crossings in which a rim edge takes part, and $b$ the number of crossings between a spoke and a rim edge. The spokes are pairwise adjacent, and the edges of one star are pairwise adjacent, so every crossing is of exactly one of the three kinds counted, and

```math
\operatorname{cr}_D=P+S+x,\qquad\text{and } P+S \text{ is the number of crossings of the induced drawing of } K_{1,6,n}. \tag{3.1}
```

**Distances on $\mathbb Z_6$.** $\delta(s,t)=\min((s-t)\bmod 6,(t-s)\bmod 6)$. For an arc index $a$ and a vertex index $l$ put $d_v(a,l)=\min(\delta(a,l-1),\delta(a,l))$ (the vertex $v_l$ is a common end of the arcs $A_{l-1}$ and $A_l$). For a star $R$ with its centre in the interior of a closed disc $\Delta$ with boundary $C$ and with its six edges in $\Delta$, the *sector* $s$ of $R$ is the closed region of $\Delta$ bounded by the edges to $v_s$ and $v_{s+1}$ and the arc $A_s$.

**Numbers.** $r=\lfloor n/2\rfloor$ and $\tau(n)=T(n)-T(n-1)$. Elementary algebra gives

```math
T(n)=9Z(n)+6\lfloor n/2\rfloor+\lceil n/2\rceil, \tag{3.2}
```

```math
T(n)-T(n-2)=9(n-2)+7\quad(n\ge 2), \tag{3.3}
```

```math
\tau(n)=9r-3 \text{ if } n=2r,\qquad \tau(n)=9r+1 \text{ if } n=2r+1. \tag{3.4}
```

(COMPUTED: `programs/check_lemmas.py`, item 1 for (3.2) in an equivalent form, items 6 and 7 for (3.3) and (3.4).)

**Rotations.** $\operatorname{rot}(t)$ is the cyclic order of the edges at $t$, written as the cyclic order of their other ends. For $s\in\mathbb Z_6$ put $\rho_s=(v_0,\dots,v_s,h,v_{s+1},\dots,v_5)$. $Q(X,Y)$ is the least number of swaps of two cyclically adjacent elements that turn the cyclic order $X$ into the reverse of $Y$.

## 4. Cited inputs and two bipartite reductions

- **C1** (Zarankiewicz's formula for $K_{7,k}$; CITED). $\operatorname{cr}(K_{7,k})=9Z(k)$; only the lower bound is used. Classical cases $k\le 10$: $k\le 6$ by Kleitman [Kle70]; $K_{7,7}$ and $K_{7,9}$ by Woodall [Woo93]; $K_{7,8}$ and $K_{7,10}$ by the deletion step for an even part [Woo93, Theorem 1 and Corollary 1.1]: the deletion of each vertex of the $k$-part counts every crossing $k-2$ times, so $\operatorname{cr}(K_{7,k})\ge\frac{k}{k-2}\operatorname{cr}(K_{7,k-1})$. All $k$: the OpenAI preprint [OA26], Theorem 1.1, with a Lean formalization; it covers ordinary crossing numbers of drawings with simple arcs and proper crossings, for all positive part sizes. Schaefer and Štefankovič [SS26], Theorem 2, give a written proof of $\operatorname{iocr}(K_{m,n})=\operatorname{cr}(K_{m,n})=Z(m)Z(n)$ for all $m,n\ge 1$ in the framework of [OA26]. Salazar [Sal26] is an exposition of the companion proof for complete graphs; its version 2 (25 November 2026), Section 11, records that the method of [SS26] establishes Zarankiewicz's conjecture. Balogh et al. [BLLPSSV26] describe both OpenAI results as “claimed” and state the knowledge before those publications. We did not audit these proofs or rebuild the formalization. **For $n\ge 9$ our lower bound is conditional on C1.**
- **C3** (Kleitman [Kle70]; CITED). $\operatorname{cr}(K_{3,7})=9$.
- **C4** (Woodall [Woo93], Section 3, Theorem 5, with the antidistance defined on page 661; CITED). In a good drawing, if $T^i$ and $T^j$ are two stars with the same seven leaves, then $\operatorname{cr}_D(T^i,T^j)\ge Q(\operatorname{rot}(t_i),\operatorname{rot}(t_j))$. (The restriction of $D$ to the two stars is a good drawing of $K_{2,7}$. [Woo93] counts crossing pairs of edges; in a good drawing this is the number of crossing points.) We also use [Woo93], Theorem 3(c): the swap distance from a cyclic order of seven elements to its reverse is $Z(7)=9$.
- **Topology.** The Jordan curve theorem. A *cross-cut* of a closed disc $\Delta$ is an arc with both ends on $\partial\Delta$ and its interior in the interior of $\Delta$; it divides $\Delta$ into two closed discs that meet exactly in the cross-cut, and each of them contains one of the two open arcs of $\partial\Delta$ between the ends.

The bound $\operatorname{cr}(K_{1,6,n})\ge 9Z(n)+6\lfloor n/2\rfloor$ was used in [ZW13] with a reference to Huang and Zhao, and it follows from C1 and the inequalities of Ho [Ho08] (which we read in [YLCY22], Section 1, equations (6) and (7)). We do not use these sources: Lemma 4.1 proves the case $m=6$ of Ho's inequalities, and Proposition 4.2 derives the bound from it and C1.

**Lemma 4.1 (the case $m=6$ of Ho's inequalities).**
PROVED. For every $n\ge 0$: (a) $\operatorname{cr}(K_{7,n+2})+\operatorname{cr}(K_{7,n})\le 2\operatorname{cr}(K_{1,6,n})+3n+6$; (b) $\operatorname{cr}(K_{7,n+1})\le\operatorname{cr}(K_{1,6,n})+\lfloor 3n/2\rfloor$.

*Proof.* (The argument was proposed by an AI referee of version 1.) Let $D$ be an optimal good drawing of $K_{1,6,n}$. With $P$ and $S$ as in Section 3 (the star $T^k$ of $K_{1,6,n}$ is the set of edges at $t_k$), $\operatorname{cr}_D=P+S$, and the stars alone form a drawing of $K_{7,n}$, so $\operatorname{cr}(K_{7,n})\le P$.

Choose a small closed disc $B$ around $h$ that meets only the $6+n$ edges at $h$, each in one initial segment, and contains no crossing. Deform it into a rectangle with $h$ on its horizontal midline and with all $6+n$ edge ports on the top and the bottom side, in the cyclic order $\operatorname{rot}(h)$. Cut $\operatorname{rot}(h)$ into two intervals that contain three spokes each, and put one interval on the top side and the other on the bottom side. Inside $B$ the edges at $h$ are straight segments from $h$ to their ports.

Put two new vertices $L$ and $R$ on the midline, $L$ to the left of $h$ and $R$ to the right, and join both to $h$ along the midline. Replace each spoke $hv_l$ outside $B$ by two parallel copies in a thin strip along the spoke, from two adjacent ports $p_l^L$ and $p_l^R$ at the old port to $v_l$; on both sides of the rectangle the labels are chosen so that $p_l^L$ is the left one and $p_l^R$ the right one in the horizontal order. (The spoke crosses no edge at $h$, since these edges are adjacent to it, so neither copy does.) Inside $B$ draw straight segments from $L$ to every $p_l^L$ and from $R$ to every $p_l^R$, and keep the segments from $h$ to the apex ports. Perturb into general position.

The result is a drawing of $K_{7,n+2}$ with the parts $\lbrace h,v_0,\dots,v_5\rbrace$ and $\lbrace t_1,\dots,t_n,L,R\rbrace$. Its crossings:

- Outside $B$: the crossings among the stars ($P$), and each copy of a spoke crosses exactly the star edges that the spoke crossed ($2S$). Copies of one spoke are parallel; copies of different spokes do not meet, because the spokes did not cross (they are adjacent).
- Inside $B$: on one side of the midline, two straight segments from the midline to that side cross if and only if their ends are in opposite orders on the two lines. Hence the $L$-fan and the $R$-fan cross once for each pair of spoke groups on a common side (the segments $Lp_a^L$ and $Rp_b^R$ cross if and only if group $a$ is to the right of group $b$), which gives $2\binom 32=6$ crossings. A segment from $h$ to an apex port $q$ crosses, for each spoke group on the side of $q$, exactly one of its two strands (the $R$-strand if the group is to the left of $q$, the $L$-strand if it is to the right), and no strand on the other side: $3n$ crossings in total. The segments $Lh$ and $Rh$ lie on the midline and have no crossings.

So $\operatorname{cr}(K_{7,n+2})\le P+2S+6+3n$, and with $\operatorname{cr}(K_{7,n})\le P$ this gives (a). For (b), the $3n$ crossings with segments at $h$ are divided between the $L$-fan and the $R$-fan, so one of the two fans has at most $\lfloor 3n/2\rfloor$ of them. Delete the other new vertex with its edges; the fan–fan crossings disappear. This gives a drawing of $K_{7,n+1}$ with at most $P+S+\lfloor 3n/2\rfloor$ crossings. ∎

**Proposition 4.2.**
PROVED from Lemma 4.1 and C1 for $K_{7,k}$, $k\in\lbrace n,n+1,n+2\rbrace$: $\operatorname{cr}(K_{1,6,n})\ge 9Z(n)+6\lfloor n/2\rfloor$ for every $n\ge 0$.

*Proof.* For $n=0$ there is nothing to prove. For $n=2r\ge 2$, Lemma 4.1(b) gives $\operatorname{cr}(K_{1,6,n})\ge 9Z(2r+1)-3r=9r^2-3r=9Z(2r)+6r$. For $n=2r+1$, Lemma 4.1(a) gives $2\operatorname{cr}(K_{1,6,n})\ge 9Z(2r+3)+9Z(2r+1)-3(2r+1)-6=9(r+1)^2+9r^2-6r-9=18r^2+12r$, so $\operatorname{cr}(K_{1,6,n})\ge 9r^2+6r=9Z(2r+1)+6r$. (COMPUTED: `programs/check_lemmas.py`, item 5.) ∎

For even $n$ this uses $k=n+1$, for odd $n$ it uses $k=n$ and $k=n+2$. The matching upper bound is not needed.

## 5. The upper bound

**Theorem 5.1.**
PROVED. $\operatorname{cr}(W_6+D_n)\le T(n)$ for every $n\ge 0$.
<!-- end -->

The idea of the construction is in [BS20, Section 1], where the authors state that their optimal drawing of $W_5+D_n$ generalizes to $W_m+D_n$; [ZW13], Figure 2, gives a drawing for $m=6$. We give the construction with explicit coordinates.

*The base drawing $D_0$ of $W_6+D_2$ with 7 crossings.* Let $H$ be the hexagon with the corners $v_0,\dots,v_5=(20,0),(10,20),(-10,20),(-20,0),(-10,-20),(10,-20)$ (an affine image of a regular hexagon). Take two copies of $H$ and glue them along the boundary; the result is a sphere, and the boundary of $H$ is the rim $C$. The first copy is the inner disc $\Delta$, the second the outer disc $\Delta'$. In $\Delta$ put $h=(0,0)$ and $t_{\mathrm{in}}=(2,1)$, and let $M=(-15,-10)$ be the midpoint of the side $A_3=v_3v_4$. Draw the six spokes, the six edges to the rim of $t_{\mathrm{in}}$ and its hub edge as straight segments in $\Delta$. The line through $h$ and $t_{\mathrm{in}}$ separates the corners three and three. For two corners on the same side of this line, the two corners and the points $h$, $t_{\mathrm{in}}$ form a convex quadrilateral whose diagonals cross once; corners on different sides give no crossing. The proper crossings in $\Delta$ are exactly those of the spoke $e_l$ with the edge $t_{\mathrm{in}}v_k$ for $(l,k)\in\lbrace(0,4),(0,5),(1,2),(1,3),(2,3),(5,4)\rbrace$, which is $3+3=6=Z(6)$. The segment $Mh$ meets no other edge except at $h$. (The point $t_{\mathrm{in}}$ is not on the ray from $h$ opposite to $M$; the point $(3,2)$ on that ray works as well. Only the listed properties are used.) In $\Delta'$ put $t_{\mathrm{out}}=(0,0)$ and draw straight segments from $t_{\mathrm{out}}$ to the six corners and to $M$. The hub edge of $t_{\mathrm{out}}$ is the segment $t_{\mathrm{out}}M$ in $\Delta'$ followed by the segment $Mh$ in $\Delta$; it crosses $C$ once, at $M$. There are no crossings in $\Delta'$. In total $D_0$ has $6+1=7=Z(6)+1$ crossings, and $\operatorname{cr}_{D_0}(T^{\mathrm{in}},T^{\mathrm{out}})=0$. (COMPUTED: `programs/check_upper.py`, part A.)

*Duplication.* Let $t$ be a vertex of degree $d$ in a good drawing, and $k\ge 0$. Choose a small disc $B$ around $t$ that meets only the $d$ edges at $t$, each in one initial segment, and no crossing. Outside $B$ replace each edge $tw$ by $k$ parallel copies in a thin strip along it, which end at $w$ (near $w$ the copies fan out within a small neighbourhood of $w$). Inside $B$, viewed as a rectangle, put the $k$ new centres on the horizontal midline, numbered from left to right, and let the $d$ groups of $k$ ports leave $B$ in the cyclic order $\operatorname{rot}(t)$, with $\lceil d/2\rceil$ groups on the top side and $\lfloor d/2\rfloor$ groups on the bottom side. Within each group, order the ports in the left-to-right order of the copies, and draw straight segments from each centre to its port in each group. Two copies $i<j$ cross once for each pair of distinct groups on a common side (the segment of $i$ to the right group and the segment of $j$ to the left group cross; the other two segments do not), and not at all inside a group or across sides. So any two copies cross exactly $\binom{\lceil d/2\rceil}2+\binom{\lfloor d/2\rfloor}2=Z(d)$ times. Outside $B$, each copy of an edge crosses exactly the unaffected edges that the original edge crossed. Copies of the edges of two vertices $t,t'$ whose stars did not cross do not cross each other. Zero copies means deletion. A generic perturbation makes all crossings proper and distinct.

*Count.* In $D_0$ replace $t_{\mathrm{in}}$ by $a=\lfloor n/2\rfloor$ copies and $t_{\mathrm{out}}$ by $c=\lceil n/2\rceil$ copies ($d=7$, $Z(7)=9$). Two copies of the same apex cross 9 times; copies of different apexes do not cross; each copy of $t_{\mathrm{in}}$ crosses the spokes 6 times; each copy of $t_{\mathrm{out}}$ crosses the rim once. So

```math
\operatorname{cr}=9\Bigl[\binom a2+\binom c2\Bigr]+6a+c=9Z(n)+6\lfloor n/2\rfloor+\lceil n/2\rceil=T(n),
```

because $\binom{\lfloor n/2\rfloor}2+\binom{\lceil n/2\rceil}2=Z(n)$, and by (3.2). For $n=0$ both apexes are deleted. This proves Theorem 5.1.

A separate COMPUTED check does not use the duplication argument: an explicit drawing with rational coordinates has exactly $T(n)$ crossings for $n=1,\dots,24$ (`programs/upper_family.py 24`). In each of the two discs every pair of segments that are not rim edges, adjacent edges included, was tested exactly; the rim crossings are added separately (`programs/check_upper.py 24`, part B). The crossing types for $n=2,\dots,10$ are printed by `programs/upper_breakdown.py`, whose pass flag tests only the total.

*Remark.* The same construction gives $\operatorname{cr}(W_m+D_n)\le Z(m+1)Z(n)+Z(m)\lfloor n/2\rfloor+\lceil n/2\rceil$, the conjectured value, for every $m$ for which a base drawing of $W_m+D_2$ of the same type with $Z(m)+1$ crossings exists. We checked this only for $m=6$.

## 6. Basic lemmas

**Lemma 6.1 (the rim does not cross itself).**
PROVED. In an optimal good drawing of $W_6+D_n$ no two rim edges cross.

*Proof.* (This is a case of Lemma 1 of [KPV17], with the same smoothing argument.) Suppose that the rim edges $e=v_iv_{i+1}$ and $f=v_jv_{j+1}$ cross at $z$ (they are not adjacent). The crossing is proper, so around $z$ the four half-edges alternate $e,f,e,f$, and each half of $e$ is next to both halves of $f$. Smooth $z$: join the half of $e$ towards $v_i$ to the half of $f$ towards $v_j$, and the half towards $v_{i+1}$ to the half towards $v_{j+1}$. Each new curve consists of two arcs that met only at $z$, so it is simple. With the other rim edges, the new curves $v_iv_j$ and $v_{i+1}v_{j+1}$ form the Hamiltonian cycle $v_iv_jv_{j-1}\dots v_{i+1}v_{j+1}\dots v_i$ on the rim vertices (a 2-opt move; $v_iv_j$ and $v_{i+1}v_{j+1}$ are not rim edges, because $e$ and $f$ are not adjacent). Every rim vertex is adjacent to $h$ and to all apexes, and to nothing else besides its two rim neighbours, so the new graph is isomorphic to $W_6+D_n$. The new drawing has one crossing fewer. It need not be good, but it is a drawing in the sense of Section 3, so its number of crossings is an upper bound for the crossing number. This contradicts optimality. ∎

**Lemma 6.2 (many rim crossings).**
PROVED from Proposition 4.2. For every good drawing $D$, $\operatorname{cr}_D\ge 9Z(n)+6\lfloor n/2\rfloor+x$. In particular, if $x\ge\lceil n/2\rceil$, then $\operatorname{cr}_D\ge T(n)$.

*Proof.* By (3.1), $\operatorname{cr}_D=(P+S)+x$, and $P+S\ge\operatorname{cr}(K_{1,6,n})$. Use Proposition 4.2 and (3.2). (The same reduction is in [ZW13], Case 2, page 14.) ∎

**Lemma 6.3 (separation in a disc).**
PROVED. Let $\Delta$ be a closed disc and $u_0,\dots,u_{k-1}$ ($k\ge 2$) points on $\partial\Delta$ in this cyclic order. Let $R$ be a star with centre $t$ in the interior of $\Delta$ and edges $tu_i$ that are arcs, pairwise disjoint except at $t$, with interiors in the interior of $\Delta$. Let $\alpha_i$ be the open arc of $\partial\Delta$ from $u_i$ to $u_{i+1}$ that contains no $u$'s (for $k=2$, choose one direction along $\partial\Delta$ to name the two arcs), and $\sigma_i$ the open sector of $R$ between $tu_i$, $tu_{i+1}$ and $\alpha_i$. Let $\gamma$ be an arc from a start point $\alpha$ to an end point $\omega$ with these properties:
- (H1) $\alpha$ lies in an open sector $\sigma_i$ or on an open boundary arc $\alpha_i$; we say that $\alpha$ has *position* $i$;
- (H2) $\omega$ lies on an open boundary arc $\alpha_a$, or $\omega$ is a leaf $u_l$;
- (H3) the interior of $\gamma$ lies in the interior of $\Delta$ and contains neither $t$ nor any $u_x$, and every common point of $\gamma$ and $R$ other than $\omega$ is a proper crossing of $\gamma$ with an edge of $R$ at an inner point of that edge.

Let $L_1,L_2$ be the sets of leaves strictly between position $i$ and $\omega$ in the two directions along $\partial\Delta$ (a leaf $\omega$ is in neither set). Then $\gamma$ crosses $R$ at least $\min(\lvert L_1\rvert,\lvert L_2\rvert)$ times. For $k=6$ and $u_x=v_x$ this is $\delta(i,a)$ if $\omega$ lies on the open arc $\alpha_a$ (the relative interior of $A_a$), and $d_v(i,l)$ if $\omega=v_l$. (COMPUTED check of these counts: `programs/check_round2.py`, item 6.)
<!-- end -->

*Proof.* If $L_1$ or $L_2$ is empty, there is nothing to prove. Let $x\in L_1$ and $y\in L_2$. The path $u_xtu_y$ is a cross-cut of $\Delta$; it divides $\Delta$ into two closed discs $\Delta_1,\Delta_2$ with $\Delta_1\cap\Delta_2=u_xtu_y$. The open arc $\alpha_i$ contains no leaf, so it lies in one of the two open arcs of $\partial\Delta$ between $u_x$ and $u_y$, say in $\Delta_1$. The open sector $\sigma_i$ is connected, disjoint from $R$, and has $\alpha_i$ in its closure, so it also lies in $\Delta_1$ minus the cross-cut. Hence $\alpha$ lies in $\Delta_1$ minus the cross-cut. By the choice of $x$ and $y$, $\omega$ lies on the other open arc between $u_x$ and $u_y$ ($\omega\ne u_x,u_y$), so $\omega$ lies in $\Delta_2$ minus the cross-cut. The arc $\gamma$ is connected, so it meets $u_xtu_y$. It does not meet it at $t$, $u_x$ or $u_y$ (H3), nor at $\alpha$ or $\omega$; so by (H3) it crosses $tu_x$ or $tu_y$ at an inner point. We have shown: for every $x\in L_1$ and every $y\in L_2$, $\gamma$ crosses $tu_x$ or $tu_y$. If there were an uncrossed edge to some $x\in L_1$ and an uncrossed edge to some $y\in L_2$, this pair would contradict the preceding conclusion. So $\gamma$ crosses all edges to $L_1$ or all edges to $L_2$. The edges of $R$ meet only at $t$, which $\gamma$ avoids, so crossings with different edges are different points. ∎

In this note $\gamma$ is always a subarc of an edge of a good drawing that is not an edge of $R$, between two *consecutive* points of that edge on $C\cup\lbrace\text{its ends}\rbrace$, chosen in the closed side of $C$ that contains $R$. Then (H3) holds, because edges do not pass through vertices, every common point of two edges that is not a common end is a proper crossing, and the interior of such a subarc does not meet $C$.

**Lemma 6.4 (pair lemma).**
PROVED. If $\operatorname{cr}_D(T^i,T^j)=0$, then $\operatorname{cr}_D(W_6,T^i\cup T^j)\ge Z(6)+1=7$.

*Proof.* (This is Lemma 1.2 of [ZW13]; we give our proof.) $T^i\cup T^j$ is a plane drawing of $K_{2,7}$ (edges of one star do not cross). Its seven paths $t_iyt_j$ ($y\in\lbrace h,v_0,\dots,v_5\rbrace$) leave $t_i$ in a cyclic order $\pi$. Let $a,b$ be leaves at cyclic distance $d$ in $\pi$. For leaves $c,c'$ strictly between $a$ and $b$ on the two different sides, the cycle $t_ict_jc't_i$ is a simple closed curve, and the edges $t_ia$ and $t_ib$ leave $t_i$ on different sides of it (the order at $t_i$ alternates $c,a,c',b$); since they do not meet the cycle again, $a$ and $b$ lie on different sides. An edge of $W_6$ from $a$ to $b$ passes through no vertex, so it crosses the path of $c$ or the path of $c'$. Hence it crosses all paths on one side of $a,b$ in $\pi$, which is at least $d-1$ crossings with $T^i\cup T^j$ (the paths meet only at $t_i$ and $t_j$). Every edge of $W_6$ joins two leaves. The spoke from $h$ to a leaf at distance $d$ contributes at least $d-1$; the distances from $h$ are $1,1,2,2,3,3$, which gives $0+0+1+1+2+2=6=Z(6)$. If every rim edge had distance 1, the rim 6-cycle would lie in the 7-cycle of $\pi$ minus $h$, which is a path; so some rim edge has distance at least 2 and contributes at least 1. Different edges of $W_6$ give different crossing points. (COMPUTED: the combinatorial minimum is $Z(m)+1$ for $m=3,\dots,8$, `programs/check_lemmas.py`, item 3.) ∎

**Lemma 6.5 (clean stars).**
PROVED from C4. Let the rim $C$ be a simple closed curve, and let $\Delta$ be its closed side that contains $h$. Call $T^k$ *clean* if no edge of $T^k$ crosses a rim edge. Then $t_k$ is in the interior of $\Delta$, all edges of $T^k$ lie in $\Delta$, and $\operatorname{rot}(t_k)=\rho_s$ (after a common choice of orientation), where the *slot* $s$ of $T^k$ is the sector of $R_k$ that contains $h$. For two clean stars with slots $s_i,s_j$, $\operatorname{cr}_D(T^i,T^j)\ge 9-\delta(s_i,s_j)$.

*Proof.* The hub edge joins $t_k$ to $h$, which is in the interior of $\Delta$, without a crossing with $C$, and $t_k\notin C$; so $t_k$ is in the interior of $\Delta$ and the hub edge lies in $\Delta$. Each edge to the rim $t_kv_l$ meets $C$ only at $v_l$, so it lies in $\Delta$. The six edges to the rim are arcs from $t_k$ to $v_0,\dots,v_5$ that meet only at $t_k$, so their order at $t_k$ is the boundary order of their ends, with the orientation that $\partial\Delta$ has as seen from the interior of $\Delta$; this is the same for all clean stars. We choose the orientation of the sphere in which this order is increasing (equivalently, reverse all rotations at the same time; this does not change $Q$). The hub edge does not cross $R_k$ (adjacent edges) nor $C$, so it lies in the sector of $R_k$ that contains $h$; hence $\operatorname{rot}(t_k)=\rho_s$. By C4, $\operatorname{cr}_D(T^i,T^j)\ge Q(\rho_{s_i},\rho_{s_j})$. Let $d$ be the swap distance on cyclic orders; then $Q(X,Y)=d(X,\operatorname{rev}Y)$, and reversal is an isometry of $d$. By [Woo93, Theorem 3(c)], $d(\rho_s,\operatorname{rev}\rho_s)=9$; $\rho_t$ arises from $\rho_s$ by moving $h$ past $\delta(s,t)$ rim labels, so $d(\operatorname{rev}\rho_s,\operatorname{rev}\rho_t)\le\delta(s,t)$, and the triangle inequality gives $Q(\rho_s,\rho_t)\ge 9-\delta(s,t)$. (COMPUTED: $Q(\rho_s,\rho_t)=9-\delta(s,t)$ for all $s,t$ by breadth-first search, `programs/q_slots.py 6` and `programs/check_round2.py`, item 1(a).) ∎

## 7. A minimal counterexample

**Theorem 7.1.**
PROVED from C1 (for $K_{7,n}$), C3, Proposition 4.2 and Lemmas 6.1 to 6.5. Let $n\ge 1$ be minimal with $\operatorname{cr}(W_6+D_n)<T(n)$, and let $D$ be an optimal good drawing. So $\operatorname{cr}_D\le T(n)-1$ and $\operatorname{cr}(W_6+D_k)\ge T(k)$ for $0\le k<n$ ($T(0)=0=\operatorname{cr}(W_6)$). Then:
- (a) the rim $C$ is a simple closed curve; let $\Delta$ be its closed side that contains $h$, and $\Delta'$ the other closed side;
- (b) $x\le\lceil n/2\rceil-1$;
- (c) $\operatorname{cr}_D(T^i,T^j)\ge 1$ for all $i\ne j$;
- (d) $b\ge 1$, that is, some spoke crosses a rim edge;
- (e) (deletion inequality) for every star $T^i$: $\sum_{k\ne i}\operatorname{cr}_D(T^i,T^k)+\operatorname{cr}_D(W_6,T^i)\le\tau(n)-1$.

*Proof.* (a) is Lemma 6.1, and (b) is Lemma 6.2.

(c) Suppose that $\operatorname{cr}_D(T^i,T^j)=0$. Delete $T^i$ and $T^j$: the rest is a drawing of $W_6+D_{n-2}$ with at least $T(n-2)$ crossings (by minimality; for $n=2$ this is $W_6$). For every other $k$, $T^i\cup T^j\cup T^k$ is a drawing of $K_{7,3}$, so $\operatorname{cr}_D(T^i\cup T^j,T^k)\ge 9$ (C3). By Lemma 6.4, $\operatorname{cr}_D(W_6,T^i\cup T^j)\ge 7$. These crossings are distinct from each other and from those of the rest, so $\operatorname{cr}_D\ge T(n-2)+9(n-2)+7=T(n)$ by (3.3). This is a contradiction. (This is Case 1 of [ZW13], page 13.)

(d) Let $I$ be the set of clean stars, $p=\lvert I\rvert$ and $q=n-p$. Every star that is not clean crosses the rim, and these crossings are distinct from each other and from the $b$ crossings between spokes and rim edges, so $q+b\le x\le\lceil n/2\rceil-1$, that is, $p\ge\lfloor n/2\rfloor+1+b$. Suppose that $b=0$. Then every spoke $e_l$ lies in $\Delta$. For $i\in I$, $h$ lies in the open sector $s_i$ of $R_i$ ($h\notin R_i$ in a good drawing), so Lemma 6.3 applies to $\gamma=e_l$ from $h$ to $v_l$ and gives at least $d_v(s_i,l)$ crossings with $R_i$; summed over $l$ this is $\sum_l d_v(s_i,l)=Z(6)=6$ (COMPUTED: `programs/check_round2.py`, item 2). By (3.1), C1 ($P\ge 9Z(n)$) and $x\ge q$: $\operatorname{cr}_D\ge 9Z(n)+6p+q=9Z(n)+n+5p\ge 9Z(n)+n+5\lfloor n/2\rfloor+5=T(n)+5$. This is a contradiction.

(e) The deletion of $T^i$ leaves a drawing of $W_6+D_{n-1}$ with at least $T(n-1)$ crossings, and the crossings in which $T^i$ takes part are exactly those counted on the left. So $T(n-1)+(\text{left side})\le\operatorname{cr}_D\le T(n)-1$. ∎

## 8. Classification of the stars

In this section $D$ is as in Theorem 7.1, so (a) to (e) hold.

**Lemma 8.1 (stars with one rim crossing).**
PROVED. If $T^k$ crosses the rim exactly once, then exactly one of these holds:
- ($\alpha$) $t_k$ is in the interior of $\Delta'$; the hub edge crosses $C$ once; the six edges to the rim lie in $\Delta'$ and do not cross $C$;
- ($\beta$) $t_k$ is in the interior of $\Delta$; the hub edge lies in $\Delta$ and does not cross $C$; one edge to the rim $t_kv_j$ crosses $C$ once, at an inner point $y$ of an arc $A_c$; the other five edges to the rim lie in $\Delta$.

*Proof.* $t_k\notin C$, and $h$ is in the interior of $\Delta$. All crossings are proper, so the hub edge crosses $C$ an odd number of times if $t_k$ is in the interior of $\Delta'$ and an even number of times if $t_k$ is in the interior of $\Delta$. In the first case the hub edge has the only rim crossing of $T^k$, and each edge to the rim, which starts in the interior of $\Delta'$ and meets $C$ only at its end, lies in $\Delta'$. In the second case the hub edge crosses $C$ an even number of times, hence not at all, and the only crossing is on an edge to the rim $t_kv_j$; the other edges to the rim lie in $\Delta$. ∎

Let $I$ be the set of clean stars, $p=\lvert I\rvert$, and $p_s$ the number of clean stars with slot $s$. Let $o$ and $q_\beta$ be the numbers of stars of type $\alpha$ and $\beta$, and $q_h$ the number of the other stars that are not clean (each crosses $C$ at least twice). Then $q=n-p=o+q_\beta+q_h$, and the rim crossings of different stars and the crossings between spokes and rim edges are distinct, so

```math
x\ge o+q_\beta+2q_h+b. \tag{8.1}
```

With Theorem 7.1(b) this gives $n-p+q_h+b\le\lceil n/2\rceil-1$, so with $c=p-r$ and Theorem 7.1(d),

```math
c\ge 1+b+q_h\ge 2+q_h. \tag{8.2}
```

In particular $p\ge r+2$, so $n\ge 3$ (for $n=1,2$, $p\ge r+2>n$ is impossible).

Put $D(s)=\sum_t p_t\,\delta(s,t)$ and $V_l=\sum_s p_s\,d_v(s,l)$ (the drawing $D$ and the function $D(\cdot)$ are told apart by the argument). Then $\sum_l V_l=6p$, because $\sum_l d_v(s,l)=6$ for every $s$.

**Lemma 8.2 (walk lemma).**
PROVED. Fix a spoke $e_l$. If $e_l$ does not cross $C$, put $O_l=0$ and $I_l(s)=d_v(s,l)$; every clean star with slot $s$ crosses $e_l$ at least $I_l(s)$ times (Lemma 6.3, as in Theorem 7.1(d)). Otherwise let $z_1,\dots,z_k$ ($k\ge 1$) be the crossings of $e_l$ with $C$ in the order from $h$, with $z_i$ an inner point of the arc $A_{a_i}$. They cut $e_l$ into the pieces $\pi_0=[h,z_1]$, $\pi_1=[z_1,z_2]$, …, $\pi_k=[z_k,v_l]$. Put $w_i=\delta(a_i,a_{i+1})$ for $1\le i<k$ and $w_k=d_v(a_k,l)$, and

```math
O_l=\sum_{i\ge 1,\ \pi_i\subset\Delta'}w_i,\qquad E_l=\sum_{i\ge 1,\ \pi_i\subset\Delta}w_i,\qquad I_l(s)=\delta(s,a_1)+E_l .
```

Then: (i) every clean star with slot $s$ crosses $e_l$ at least $I_l(s)$ times; (ii) every star of type $\alpha$ crosses $e_l$ at least $O_l$ times; (iii) $I_l(s)+O_l\ge d_v(s,l)$ for every $s$, and $I_l(s)\ge\delta(s,a_1)$.

*Proof.* The points $z_i$ are not vertices, and no edge of another star passes through $z_i$ (no three edges pass through one crossing). The crossings are proper, so the pieces lie alternately in $\Delta$ and $\Delta'$: $\pi_0,\pi_2,\dots$ in $\Delta$ and $\pi_1,\pi_3,\dots$ in $\Delta'$. Each $\pi_i$ ($i\ge 1$) has its interior in the interior of its disc and its two ends on $C$, except that the end of $\pi_k$ is the vertex $v_l$.

(i) Let $T^j$ be clean with slot $s$. By Lemma 6.5, $R_j$ is a star in $\Delta$ with centre in the interior of $\Delta$ and leaves $v_0,\dots,v_5$ on $\partial\Delta=C$. The piece $\pi_0$ starts at $h$, which lies in the open sector $s$ of $R_j$, and ends at $z_1\in A_{a_1}$; by Lemma 6.3 it crosses $R_j$ at least $\delta(s,a_1)$ times. A piece $\pi_i\subset\Delta$ with $i\ge 1$ starts at $z_i$ on the open arc of $A_{a_i}$ and ends at $z_{i+1}$ on the open arc of $A_{a_{i+1}}$, or at $v_l$ if $i=k$; by Lemma 6.3 it crosses $R_j$ at least $w_i$ times. (The hypotheses (H1) to (H3) hold by the remark after Lemma 6.3; the end $v_l$ is the common leaf of $e_l$ and $t_jv_l$, which do not cross.) Different pieces are disjoint except at the points $z_i$, which are not on $R_j$, so they give different crossings. Sum over $\pi_0$ and the pieces in $\Delta$.

(ii) Let $T^j$ be of type $\alpha$. By Lemma 8.1, $R_j$ is a star in $\Delta'$ with centre in the interior of $\Delta'$ and leaves $v_0,\dots,v_5$ on $\partial\Delta'=C$ (the cyclic order is the same up to orientation, and $\delta$, $d_v$ are symmetric). The argument of (i), applied in $\Delta'$ to the pieces in $\Delta'$, gives at least $w_i$ crossings for each such piece. (The hub edge of $T^j$ is adjacent to $e_l$ and is not used.)

(iii) $I_l(s)+O_l=\delta(s,a_1)+\delta(a_1,a_2)+\dots+\delta(a_{k-1},a_k)+d_v(a_k,l)$. By the triangle inequality for $\delta$, this is at least $\delta(s,a_k)+\min(\delta(a_k,l-1),\delta(a_k,l))\ge\min(\delta(s,l-1),\delta(s,l))=d_v(s,l)$. The second claim holds because $E_l\ge 0$. (COMPUTED for all $s$, $l$ and all arc sequences with $k\le 4$: `programs/check_round2.py`, item 3. In a good drawing $k\le 4$: $e_l$ is adjacent to the two rim edges at $v_l$ and crosses each of the other four at most once.) ∎

*Remark.* Lemma 8.2 covers spokes that leave $\Delta$ and enter it again any number of times. An earlier version of our proof compared only the first exit of a spoke with the outer stars; an AI referee showed that this comparison is not valid for spokes that enter $\Delta$ again. The present proof does not use it.

**Lemma 8.3 (stars of type $\beta$).**
PROVED. If $T^i$ is clean and $T^k$ is of type $\beta$, then $\operatorname{cr}_D(T^i,T^k)\ge 4$. (Lemma 8.4 uses only $\ge 3$.)

*Proof.* (The argument was proposed by an AI referee of an earlier version.) Let $t_kv_j$ be the edge to the rim of $T^k$ that crosses $C$. Let $R'_i$ be the star of the five edges $t_iv_x$, $x\ne j$; it lies in $\Delta$, with centre $t_i$ in the interior of $\Delta$ and five leaves on $\partial\Delta$. The centre $t_k$ lies in the interior of $\Delta$ (Lemma 8.1) and not on $R'_i$, so it lies in an open sector $\sigma$ of $R'_i$. For $x\ne j$, the edge $t_kv_x$ is an arc from $t_k$ to the leaf $v_x$ whose interior lies in the interior of $\Delta$ (it does not meet $C$, Lemma 8.1) and satisfies (H3). By Lemma 6.3 with five leaves, it crosses $R'_i$ at least $\min(\lvert L_1\rvert,\lvert L_2\rvert)$ times. Number the five leaves $u_0,\dots,u_4$ in cyclic order from a corner of $\sigma$, so that $\sigma$ lies between $u_4$ and $u_0$. For the ends $u_0,u_1,u_2,u_3,u_4$ the bounds are $0,1,2,1,0$. The five edges of $T^k$ are different and meet only at $t_k$, so $\operatorname{cr}_D(T^i,T^k)\ge 0+1+2+1+0=4$. No assumption on the route of the edge $t_kv_j$ is needed. (COMPUTED: `programs/check_round2.py`, item 6, five-leaf sums.) ∎

*Remark (rotation form; not needed).* Cut $t_kv_j$ at $y$. The five other edges to the rim and the segment $[t_k,y]$ are arcs in $\Delta$ from $t_k$ to boundary points, so their order at $t_k$ is the boundary order; $y$ lies on one of the four arcs that are not incident with $v_j$, and the hub edge lies in one of the six sectors. This gives at most 108 candidate rotations of $t_k$. The 114 orders obtained from some $\rho_t$ by moving one rim label to any position form a relaxation that contains these 108 orders and the 6 clean rotations. By breadth-first search, $\min Q(\rho_s,\cdot)\ge 4$ on both sets (`programs/check_round2.py`, items 1(b) and 1(c); the printed minimum is 4), and with C4 this gives Lemma 8.3 again.

**Lemma 8.4 (the gain of one spoke).**
PROVED. For a clean star with slot $s$ and a spoke $e_l$ put $\gamma_l(s)=d_v(s,l)-I_l(s)$ and $G_l=\sum_s p_s\gamma_l(s)$. Let

```math
K'=9(p-1)+o+3q_\beta+q_h-\tau(n)+1 .
```

Then: (i) $D(s)\ge K'$ for every slot $s$, occupied or not; (ii) if $e_l$ crosses $C$, then $G_l\le 5p/2-2K'$, and if it does not, $G_l=0$; (iii) if $O_l=0$, then $G_l\le 0$.

*Proof.* (i) Let $T^i$ be clean with an occupied slot $s$. In Theorem 7.1(e) use $\operatorname{cr}_D(W_6,T^i)\ge 0$; $\sum_{k\in I,k\ne i}\operatorname{cr}_D(T^i,T^k)\ge\sum_{k\in I}(9-\delta(s,s_k))-9=9(p-1)-D(s)$ (Lemma 6.5; the term $k=i$ has $\delta=0$); $\operatorname{cr}_D(T^i,T^k)\ge 1$ for the $o$ stars of type $\alpha$ and the $q_h$ other stars that are not clean (Theorem 7.1(c)); and $\operatorname{cr}_D(T^i,T^k)\ge 3$ for the $q_\beta$ stars of type $\beta$ (Lemma 8.3). So $9(p-1)-D(s)+o+3q_\beta+q_h\le\tau(n)-1$, that is, $D(s)\ge K'$ for every occupied $s$. The minimum of $D$ over $\mathbb Z_6$ is attained at an occupied slot: the second difference is $D(s-1)+D(s+1)-2D(s)=2(p_s-p_{s+3})$ (COMPUTED, `programs/check_round2.py`, item 2). At a minimizing slot $s$ it is at least 0. If $s$ is empty, it equals $-2p_{s+3}\le 0$, so it is 0 and $D(s-1)=D(s+1)=D(s)$: both neighbours also minimize. If no minimizer were occupied, this would spread to all six slots and give $p=0$; but $p\ge r+2\ge 1$. So $D\ge K'$ everywhere.

(ii) $\delta(s,t)+\delta(s+3,t)=3$ for all $s,t$, so $D(s)+D(s+3)=3p$, and by (i) $D(s)\le 3p-K'$ for all $s$. The numbers $\delta(s,l-1)$ and $\delta(s,l)$ differ by exactly 1 ($\mathbb Z_6$ has even length), so $d_v(s,l)=(\delta(s,l-1)+\delta(s,l)-1)/2$ and $2V_l=D(l-1)+D(l)-p$ (COMPUTED, item 2). Hence $V_l\le 5p/2-K'$. If $e_l$ crosses $C$, then $G_l=V_l-D(a_1)-pE_l$ exactly, and $G_l\le V_l-D(a_1)\le 5p/2-2K'$. If $e_l$ does not cross $C$, $I_l(s)=d_v(s,l)$ and $G_l=0$.

(iii) By Lemma 8.2(iii), $\gamma_l(s)\le O_l=0$ for every $s$. ∎

## 9. The end of the proof

**Proposition 9.1.**
PROVED. Under the hypotheses of Theorem 7.1, $\operatorname{cr}_D\ge T(n)+11$. This contradicts $\operatorname{cr}_D\le T(n)-1$, so no minimal counterexample exists.

*Proof.* *Step 1 (count).* By (3.1), C1 ($P\ge\operatorname{cr}(K_{7,n})=9Z(n)$), Lemma 8.2(i) and (ii), and (8.1):

```math
\operatorname{cr}_D\ge 9Z(n)+\sum_{k\in I}\sum_l I_l(s_k)+o\sum_l O_l+o+q_\beta+2q_h+b .
```

The spoke charges of clean stars and of stars of type $\alpha$ concern different stars and no rim edge, and the rim term counts $b$ once; so all counted crossings are distinct. Further $\sum_{k\in I}\sum_l I_l(s_k)=\sum_l\sum_s p_s(d_v(s,l)-\gamma_l(s))=6p-\sum_l G_l$. So

```math
\operatorname{cr}_D\ge 9Z(n)+6p+o+q_\beta+2q_h+b-\sum_l\bigl(G_l-o\,O_l\bigr). \tag{9.1}
```

*Step 2 (no spoke has a net gain).* We show $G_l-o\,O_l\le 0$ for every $l$. If $e_l$ does not cross $C$ or $O_l=0$, then $G_l\le 0$ by Lemma 8.4(ii) and (iii), and $o\,O_l\ge 0$. Otherwise $O_l\ge 1$ and, by Lemma 8.4(ii), $G_l-o\,O_l\le\Phi$ with $\Phi=5p/2-2K'-o$. Substitute $o=q-q_\beta-q_h$ and $p=r+c$:
- for $n=2r$: $q=2r-p$, $\tau(n)=9r-3$, $K'=8p-7r-5+2q_\beta$, and $\Phi=-12.5p+12r+10-3q_\beta+q_h=-0.5r-12.5c+10-3q_\beta+q_h$;
- for $n=2r+1$: $q=2r+1-p$, $\tau(n)=9r+1$, $K'=8p-7r-8+2q_\beta$, and $\Phi=-12.5p+12r+15-3q_\beta+q_h=-0.5r-12.5c+15-3q_\beta+q_h$.

By (8.2), $q_h\le c-2$. So $\Phi\le -0.5r-11.5c+8$ for even $n$ and $\Phi\le -0.5r-11.5c+13$ for odd $n$. With $c\ge 2$ and $r\ge 1$ ($n\ge 3$), $\Phi\le -21/2<0$ in both cases, also when $o=0$. (COMPUTED over all admissible $(n,p,b,q_h,q_\beta)$ with $3\le n\le 160$: `programs/check_round2.py`, item 4; the largest value of $\Phi$ is $-21/2$, at $n=3$.)

*Step 3 (contradiction).* By Step 2 and (9.1), with $o+q_\beta+q_h=n-p$,

```math
\operatorname{cr}_D\ge 9Z(n)+6p+(n-p)+q_h+b=9Z(n)+5p+n+q_h+b\ge 9Z(n)+5(r+2)+n+0+1=T(n)+11
```

by (8.2) and Theorem 7.1(d). (COMPUTED: item 4 also checks this final count.) ∎

*Proof of Theorem 1.1.* The upper bound is Theorem 5.1. For the lower bound, suppose that the formula fails for some $n$, and let $n\ge 1$ be minimal ($n=0$ holds: $W_6$ is planar and $T(0)=0$). Let $D$ be an optimal good drawing. Theorem 7.1 holds for $D$, and Proposition 9.1 gives a contradiction. For a bound $N$, the same argument applied to the least failure among $n\le N$ uses C1 only for $k\le N+2$ (Section 10). ∎

### 9.2 How the combined spoke contribution is controlled

This section explains the part of the proof that replaces the step of [ZW13] discussed in Section 2.

*What can go wrong.* A clean star with slot $s$ crosses the spokes at least $\sum_l d_v(s,l)=6$ times if no spoke leaves the inner disc $\Delta$ (Theorem 7.1(d)). If a spoke leaves $\Delta$, the clean stars can cross it less often: in Example 2.1 each clean star crosses the spokes only 4 times. So “six per clean star” is false in general, and a lower bound for the spoke crossings of the clean stars must be paid for by crossings elsewhere.

*Where the deficit goes.* Lemma 8.2 cuts each spoke $e_l$ at all its crossings with the rim. The pieces in $\Delta$ are charged to the clean stars and the pieces in $\Delta'$ to the stars of type $\alpha$, each piece by Lemma 6.3 with the hypotheses (H1) to (H3). This works for any number of exits and returns. By the triangle inequality (Lemma 8.2(iii)), the inner and outer charges of one spoke together are at least the value $d_v(s,l)$ that the spoke would cost a clean star with slot $s$ if it stayed in $\Delta$. The deficit of spoke $e_l$ for the clean stars is $G_l=\sum_s p_s(d_v(s,l)-I_l(s))$, and the outer stars pay $o\,O_l$ on the same spoke. Here $G_l$ and $O_l$ concern guaranteed charges: $G_l$ is a possible shortfall of the guaranteed counts $I_l(s)$, and the actual numbers of crossings can be larger than the charges. So the combined spoke contribution of the clean and the outer stars is at least $6p-\sum_l(G_l-o\,O_l)$, see (9.1); these are crossings of the drawing $D$ itself, and no minimum of a subgraph is subtracted.

*Why the deficit is small.* A large deficit $G_l$ needs many clean stars whose slots are near the arc where the spoke leaves $\Delta$; that is, it needs a concentration of slots, as in Example 2.1. Two clean stars with slots at distance $\delta$ cross at least $9-\delta$ times (Lemma 6.5), so a concentration of slots makes the stars cross each other often. In a minimal counterexample this is limited by the deletion inequality (Theorem 7.1(e)): no star takes part in more than $\tau(n)-1$ crossings. Lemma 8.4(i) turns this into the lower bound $D(s)\ge K'$ for the “spread” $D(s)=\sum_t p_t\delta(s,t)$ of the slots around every position $s$; the second-difference argument extends it from occupied slots to all slots. With $D(s)+D(s+3)=3p$ this gives an upper bound for the sum $V_l$ of the values $d_v(s,l)$, and hence, for a spoke that crosses $C$, $G_l\le 5p/2-2K'$ (Lemma 8.4(ii)). Three cases remain. A spoke that does not cross $C$ has $G_l=0$. A spoke with $O_l=0$ has $G_l\le 0$ (Lemma 8.4(iii)). Otherwise $O_l\ge 1$, and the algebra of Step 2 of Proposition 9.1 shows that $5p/2-2K'-o<0$ under the constraint (8.2), which comes from the bound on the rim crossings. So $G_l-o\,O_l\le 0$ for every spoke: no spoke has a net gain, whatever its route.

*The difference from [ZW13].* The step of [ZW13] tries to bound the spoke crossings of the clean stars alone, by a subtraction of two graph minima. Our proof bounds a combination (the spoke crossings of the clean stars, those of the outer stars, and, through the deletion inequality, the crossings among the clean stars), and each part of it is a count in the drawing $D$. The deletion inequality limits the total number of crossings in which one star takes part. It does not exclude every surplus of crossings among the stars, but it excludes the concentration of slots that a profitable deficit needs; in Example 2.1 one star takes part in $22$ crossings, but a minimal counterexample with $n=3$ allows at most $9$.

## 10. Dependencies and scope

- **C1.** Used for $K_{7,n}$ in Theorem 7.1(d) and in Proposition 9.1, Step 1, and through Proposition 4.2 (Lemma 6.2) for $K_{7,n+1}$ ($n$ even) and $K_{7,n}$, $K_{7,n+2}$ ($n$ odd); through minimality also for all smaller $n$. *Coarse bound:* the proof of the formula for all $n\le N$ uses $\operatorname{cr}(K_{7,k})\ge 9Z(k)$ only for $k\le N+2$. *Parity refinement:* for $N\ge 1$ the largest index that is needed is $N+1$ if $N$ is even and $N+2$ if $N$ is odd (an even $n$ needs $k\le n+1$, an odd $n$ needs $k\le n+2$). So $N=8$ needs only $k\le 9$ (Kleitman, Woodall, deletion step), although the coarse bound gives $k\le 10$. The first instance beyond the classical range $k\le 10$ is $k=11$, at $n=9$.
- **C3** ($K_{3,7}$) in Theorem 7.1(c). **C4** (Woodall's rotation bound and his Theorem 3(c)) in Lemma 6.5 only.
- **Topology.** The Jordan curve theorem and cross-cuts of a disc (Lemmas 6.3 and 6.4).
- **Computation.** No computation of ours is needed for the proof; the cited classical results of Woodall [Woo93] for $K_{7,7}$ and $K_{7,9}$ were obtained by computer. The programs of Section 11 check finite instances of identities and inequalities that the text proves by hand, the explicit upper-bound drawings, and Example 2.1.

*General $m$.* The arguments of Lemmas 6.1, 6.3, 6.4 and 8.2 do not use $m=6$ (with $\mathbb Z_m$ in place of $\mathbb Z_6$). Lemma 6.2 and Theorem 7.1(b) to (d) need the corresponding formulas for $\operatorname{cr}(K_{m+1,k})$ and $\operatorname{cr}(K_{1,m,n})$. The identities $D(s)+D(s+m/2)=(m/2)p$ and $2V_l=D(l-1)+D(l)-p$ hold only for even $m$. The constants of Lemmas 8.3 and 8.4 and of Proposition 9.1 were checked for $m=6$ only. **This note does not prove the conjecture of [BS20] for any $m\ne 6$.**

## 11. Computational checks

From the root of the repository (Python 3.9 or later, standard library only):

```
nice -n 15 python3 -I programs/run_all.py
```

This takes about 100 seconds on one core and writes one log per check to `programs/logs/`, and the aggregate flag to `programs/logs/run_all.log`. Each program prints `ALL OK: True` and exits with code 0 only if every asserted item passes. Some programs also print statistics that are not asserted (for example the crossing types of `upper_breakdown.py`); the file `programs/README.md` lists what each program asserts.

<!-- tex-cols: |p{0.33\textwidth}|p{0.6\textwidth}| -->
| Program and argument | What it checks |
|---|---|
| `check_lemmas.py` | (3.2) to (3.4) in an equivalent form; the sector sum $\sum_l d_v=Z(m)$; the minimum in Lemma 6.4 for $m=3,\dots,8$; the count of Theorem 7.1(d); the substitution of Proposition 4.2 |
| `q_slots.py 6` | $Q(\rho_s,\rho_t)=9-\delta(s,t)$ (Lemma 6.5) |
| `check_upper.py 24` | the base drawing $D_0$ with the coordinates of Section 5; all pairs of non-rim segments in each disc of the explicit family, $n\le 24$ |
| `upper_family.py 24` | the explicit family has exactly $T(n)$ crossings, $n\le 24$ |
| `upper_breakdown.py 2 ... 10` | the total for $n=2,\dots,10$ (asserted); the crossing types (printed) |
| `check_round2.py 80`, `160` | items 1 to 6: rotations (36 clean pairs; 114 and 108 orders, minimum at least 4), identities on $\mathbb Z_6$, the walk inequality, the algebra of Steps 2 and 3 of Proposition 9.1 for $n\le 80$ and $n\le 160$, random checks of Lemma 8.4 (seed 1; not used by the proof), the counts of Lemma 6.3 |
| `stress_test.py` | Example 2.1: the four inner crossings in exact arithmetic; the counts $P=27$, $S=12$, $x=b=1$ for the three copies by the duplication count of Section 5, not by a geometric check of the three-copy drawing; the violated inequalities |

## References

- **[BS20]** Š. Berežný, M. Staš, On the crossing number of join of the wheel on six vertices with the discrete graph, Carpathian J. Math. 36 (2020), no. 3, 381–390. doi:10.37193/CJM.2020.03.06.
- **[BS25]** Š. Berežný, M. Staš, Conjectures about wheels without one edge, Carpathian J. Math. 41 (2025), no. 1, 45–55. doi:10.37193/CJM.2025.01.04.
- **[BLLPSSV26]** J. Balogh, N. Layman, B. Lidický, F. Pfender, G. Salazar, S. Spiro, J. Volec, Crossing numbers of complete bipartite graphs, arXiv:2610.25204 (2026).
- **[Ho08]** P. T. Ho, The crossing number of $K_{1,m,n}$, Discrete Math. 308 (2008) 5996–6002. doi:10.1016/j.disc.2007.11.023.
- **[Kle70]** D. J. Kleitman, The crossing number of $K_{5,n}$, J. Combin. Theory 9 (1970) 315–323.
- **[KPV17]** M. Klešč, J. Petrillová, M. Valo, On the crossing numbers of Cartesian products of wheels and trees, Discuss. Math. Graph Theory 37 (2017) 399–413. doi:10.7151/dmgt.1957.
- **[KS11]** M. Klešč, Š. Schrötter, The crossing numbers of join products of paths with graphs of order four, Discuss. Math. Graph Theory 31 (2011) 321–331. doi:10.7151/dmgt.1548.
- **[MC08]** Z. Ma, J. Cai, The crossing number of $W_5\times S_n$, Acta Math. Appl. Sinica 31 (2008), no. 4, 615–623 (in Chinese; as cited in [BS20]; not read).
- **[OA26]** OpenAI, The crossing number of complete bipartite graphs, preprint dated 2026-09-23, <https://github.com/openai/math>, Lean formalization: item 165.
- **[Sal26]** G. Salazar, The proof of the Harary–Hill conjecture: a detailed exposition and an extension to rotation systems, arXiv:2611.03515v2 (25 November 2026).
- **[SS26]** M. Schaefer, D. Štefankovič, Crossing numbers of complete graphs: the independent odd crossing number, arXiv:2611.21516 (2026).
- **[Sta20]** M. Staš, On the crossing number of the join of the wheel on five vertices with the discrete graph, Bull. Aust. Math. Soc. 101 (2020) 353–361. doi:10.1017/S0004972719001199.
- **[Woo93]** D. R. Woodall, Cyclic-order graphs and Zarankiewicz's crossing number conjecture, J. Graph Theory 17 (1993) 657–671.
- **[YLCY22]** X. Yang, N. Lu, X. Chen, Y. Yang, The crossing number of the complete 4-partite graph $K_{1,1,m,n}$, arXiv:2201.09465 (2022), Section 1, equations (6) and (7).
- **[ZW13]** Zhou Zhidong, Wang Jing, On the crossing numbers of $W_6\times S_n$ (in Chinese), Operations Research Transactions 17 (2013), no. 2, 10–18. <https://www.ort.shu.edu.cn/EN/abstract/abstract180.shtml>.
