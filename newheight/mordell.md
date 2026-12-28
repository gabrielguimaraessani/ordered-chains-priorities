# From a uniform height inequality to a single thin exception for low-rank rivals

## Logical status

This deduction has two distinct inputs. The first consists of the previous geometric, rank and marked-height arguments for ordered difference chains, still subject to independent review. The second is a uniform bound on rational-point heights in this particular curve family. **We treat that bound as a separate hypothesis.** A published conditional route and a recent formal statement that would each suffice are specified below. The quantitative result for any fixed polynomial cutoff in Section 4 does not require this second input.

## 1. Family and previous inputs

Work on a nonempty rational open $S$ in the space of six normalized observation coordinates. A fixed rational projective frame for the first three observations removes the three redundant coordinates. Let $\mathcal X\to S$ be the smooth proper model of the genus-321 curve, with Jacobian $J$, boundary section $O$ and Abel map $u(P)=[P-O]$. Use a symmetric relatively ample rigidified line bundle on $J$ and the pairing whose diagonal equals the canonical height $\widehat h$. Write
$$
 h_S(b)=1+\log H([1:b_1:\ldots:b_6]).
$$
Fix sections $D_1,\dots,D_d$ giving a basis modulo torsion over the rationals in the generic Mordell–Weil group. The earlier rank computation, published as *The generic Mordell–Weil group of an ordered difference chain*, v1.0.0 ([GitHub](https://github.com/gabrielguimaraessani/rank-57); Zenodo version DOI [10.5281/zenodo.25727710](https://doi.org/10.5281/zenodo.25727710), concept DOI [10.5281/zenodo.25727709](https://doi.org/10.5281/zenodo.25727709)), gives $d=57$ over $\mathbb Q(S)$, unchanged on restoring the three independent frame coordinates. If the exact-rank computation changes, all statements still apply with the actual $d$ under the corresponding marked-height hypothesis.

Use these two earlier inputs.

1. **The capped marked-height inequality.** For $1\le m\le315$ and each fixed $C>0$, the marked-power argument in the previous note *A height inequality on marked powers* (§§1–3 of `BETTI.md`) gives a dense open in $\mathcal X^m_S$ and constants $c,H_0>0$. On it, when $h_S(b)\ge H_0$ and $\widehat h(u(P_i))\le C h_S(b)$ for all marks, the least eigenvalue of the Néron–Tate Gram matrix of
   $$
   V=(D_1(b),\ldots,D_d(b),u(P_1),\ldots,u(P_m))
   $$
   is at least $c h_S(b)$. The note uses Tangli Ge [1], the calculated period variation and a local positivity argument for rows with dropped marks. This precise family-specific statement is an input here, not a theorem quoted directly from [1].
2. **No second section.** The regular generating chart $T$ is rational of dimension ten. Its generic point gives the only regular explanation over $\mathbb Q(T)$. On the observation open the space of two distinct regular explanations has dimension eleven and is geometrically integral. This is the earlier *Nine-term rigidity* argument in `depth/section/IDENTIFICATION.md`, §§1–2, published as *Gonality, Rigidity and Rational Points for Ordered Difference Chains*, v1.0.0 ([GitHub](https://github.com/gabrielguimaraessani/nine-term-rigidity); Zenodo version DOI [10.5281/zenodo.25724452](https://doi.org/10.5281/zenodo.25724452), concept DOI [10.5281/zenodo.25724451](https://doi.org/10.5281/zenodo.25724451)).

No good-reduction prime will be fixed.

## 2. The uniform bound that suffices

The following weak form is enough, with no requested effectivity.

**Hypothesis H.** For the fixed family, after shrinking $S$, there is a single $C>0$ such that
$$
 \widehat h(u(P))\le C h_S(b)
 \qquad(b\in S(\mathbb Q),\ P\in\mathcal X_b(\mathbb Q)).
$$

**Route A, conditional on Vojta.** Ascher and Javanpeykar [2, Theorem 1.1] prove uniformity assuming their Conjecture 3.3. Use an ordinary projective compactification of the base and take the closure of the total family in its product with a projective space, after a relative projective embedding and shrinking the base. One may include the graph of the Abel map in projective coordinates of the Jacobian. The resulting proper surjection of schemes agrees with the smooth curve family over the chosen open. All fibres over that open are smooth hyperbolic curves. The discriminant term in [2] vanishes for these rational points of schemes. The theorem therefore bounds the chosen projective coordinate height by $O(h_S)$. The usual comparison of canonical and total heights for an abelian scheme, as used in [1, §6], gives H. In particular a theorem about a single fixed curve with constants depending arbitrarily on its coefficients would not suffice.

**Route B, conditional on the classical interpretation of an explicit formula.** Consider the following classical assertion. For every geometrically integral affine plane curve over $\mathbb Q$ of degree at most 56 whose smooth completion has geometric genus at least two, assume that for an equation with all coefficient logarithmic heights at most $H_c$ each rational affine coordinate satisfies
$$
 h(x)\le 840^{2\cdot10^8}H_c+840^{10^{15}},
 \qquad h(x)=\log H(x). \tag{5}
$$
This is the specialization $\delta=56$, $K=\mathbb Q$ of the intended `mordell_effective` statement displayed on Sutherland's verification page [3]. Its application needs the version allowing singular plane models. Sutherland reports successful checks of the Lean statements and explicitly distinguishes these checks from the match between formal definitions and textbook notions. We have not audited that match. We use (5) only as a sufficient hypothesis. Neither the huge exponents nor the explicit constant are essential. A linear bound in $H_c+1$ with any fixed coefficient for the present family suffices.

To verify the reduction, use the degree-56 first-axis plane model in a fixed normalized frame and its three standard affine charts. After shrinking $S$, the plane equations specialize to geometrically integral models birational to the smooth fibres. Indeed the finite normalization map of the generic projective curve spreads to a finite map on an open of the base by spreading the finite algebra, or by properness and exclusion of the non-quasi-finite locus. Its generic birational inverse also spreads over a relative open meeting every remaining fibre. The model coefficients are fixed rational expressions in $b$ of logarithmic height $O(h_S(b))$. For each point choose a chart containing its plane image. Formula (5) bounds both coordinates by $O(h_S(b))$. This also applies to images at singularities. On a finite affine cover of the plane family, coordinates of the inverse images under the finite morphism satisfy fixed monic equations. Evaluation followed by the elementary root height bound gives the same order for the normalization coordinates. Evaluating the Abel morphism on a finite chart cover and using the canonical-height comparison gives H. This argument does not evaluate a rational inverse at a singular point.

## 3. Consequences under H

**Conditional proposition.** For each $1\le m\le315$ there is one proper closed subset of the marked power, defined over $\mathbb Q$, outside which every rational tuple satisfies
$$
 c_m h_S(b)I_{d+m}\ \preceq\ \operatorname{Gram}(V)\ \preceq\ C_m h_S(b)I_{d+m}. \tag{6}
$$
The constants depend on the family, the choice of sections, polarization and $m$. The ordering is the positive-semidefinite ordering on real symmetric matrices.

Indeed choose the single constant of H in the capped inequality and take the complement of its dense open. Northcott's theorem leaves just finitely many rational base points below $H_0$. Their fibres may be added to the closed exceptional locus. If a vanishing equation is initially given over the complex numbers, expand its finitely many coefficients in a basis over $\mathbb Q$ of their span. At rational points each coordinate equation vanishes and at least one is nonzero on the chart. This gives a proper rational closed exceptional locus. The upper bound follows from the trace, since the fixed sections have height $O(h_S)$ by fixed-coordinate estimates and canonical-height comparison.

For $m=2$ restore the projective frame and restrict to the distinct regular pair chart. Its dimension is eleven, so every proper integral subvariety either projects into a proper subset of $T$ or is generically finite over $T$. Degree one in the second case would give a second regular point over $\mathbb Q(T)$, excluded by input 2. Consequently the rational exceptions project into **a single fixed thin set** $E\subset T(\mathbb Q)$. Base and frame exceptions are proper, and a proper omitted pair restriction can be handled by the same argument. For every $T\notin E$, every distinct rational regular competitor $Q$, with no height restriction, satisfies (6) for the pair $(P,Q)$ after normalization.

For $d=57$ the resulting group has rank 59. More quantitatively, writing $a\in\mathbb Z^{59}$,
$$
 c_2 h_S(b)\|a\|_2^2\le\widehat h(a\cdot V)
 \le C_2 h_S(b)\|a\|_2^2,
 \quad
 (c_2 h_S(b))^{59}\le\det\operatorname{Gram}(V)
 \le(C_2 h_S(b))^{59}.
$$
The determinant is for the **displayed subgroup**. The index in its saturation is uncontrolled. No lower bound on the regulator of the whole specialized Mordell–Weil group is inferred. Using the canonical point $[(2g-2)P-K]$ in place of $[P-O]$ leaves the ranks unchanged because the correction class comes from an old section.

Section 2 of `curves.md` bounds the proportion of $E$ by $O(B^{-h/2})$ for integers or common projective height ($h=1$) and separately bounded fractions ($h=2$). This statement controls rank-deficient rivals. A pair contributing two independent classes may exist outside $E$. Higher marked powers give proper algebraic exceptional loci on those powers and do not imply thinness on the one-mark generating chart.

## 4. A quantitative corollary independent of H

Keep the two earlier inputs and fix any $L>0$. In all three boxes the proportion of generating tuples with a rational regular rival at observable height $H(g_T(Q))\le B^L$ and rank at most $d+1$ is
$$
 O_L(B^{-h/2}). \tag{7}
$$
Here $g$ is any fixed nonconstant rational function on the generic competitor curve. Use projective height at its poles. The previous capped result gave $O_L(B^{-1/2}\log(2B))$ by a general integer-box thin-set bound.

To prove (7), over a smaller generating open the map to the product of the base and the target projective line is finite. The coordinate argument of Section 2 now gives $\widehat h(u(Q))=O_L(\log B)$, including poles. The supplied point has the same bound by its fixed formulas. To replace $\log B$ with the normalized base height, choose any nonconstant normalized coordinate. The condition $h_S(b)<(h/4)\log B$ allows $O(B^{h/2})$ rational values of that coordinate. Each fibre costs a proportion $O(B^{-h})$ uniformly by the polynomial zero bound. Thus the low-height base costs $O(B^{-h/2})$. Else both marks satisfy the previous cap with one constant depending on $L$. Its exceptional pairs project to a fixed thin set as before. Apply (2) of `curves.md`. This proves (7) without a uniform bound on all rational-point heights.

Taking a countable union of (7) over $L$ cannot replace H. Even H yields no estimate placing its height exponent in the shorter range of the two-dimensional determinant theorem. In particular this argument gives no unconditional Hilbert-generic uniqueness theorem for all nine-term inputs.

## References

1. T. Ge, [Intersecting subvarieties of abelian schemes with group subschemes I](https://arxiv.org/pdf/2411.16108), §§6–9. See the previous marked-power note for the additional period calculation and local modification of the positivity argument.
2. K. Ascher and A. Javanpeykar, [Bounding heights uniformly in families of hyperbolic varieties](https://nyjm.albany.edu/j/2017/23-80v.pdf), *New York Journal of Mathematics* 23 (2017), Theorem 1.1 and the following remark for schemes. The hypothesis is their Conjecture 3.3.
3. A. V. Sutherland, [Verification files for shorter Lean proofs of Alpöge–Anonymous–Claude results by Sernau](https://math.mit.edu/~drew/abc-lean/index.html), introductory scope caveat and `src/Theorems/Mordell.lean`, statement `mordell_effective`, commit `6b1a33c1a329`, page dated 20 December 2026. Used to identify one explicit sufficient assertion.
