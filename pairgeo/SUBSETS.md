# Rational shifts and factor degrees in a degree-49 pencil

This corollary controls entire finite étale fibres of the pencil. It treats transitivity and certain invariant subsets. It gives neither the full permutation group nor independence among different targets.

## 1. Data and statement

Use the original observation field $K=\mathbb Q(x_0,\ldots,x_8)$ and the generating field $E=K(X)=\mathbb Q(T)$. Here $X/K$ is the complete curve of genus 321, and $P$ is its generic point. Fix either of the simply branched maps $f:X\to\mathbb P^1$ of degree 49 over $K$. The previous inputs are the 738 distinct simple branch values and geometric group $S_{49}$, gonality 49, geometric simplicity and nonzero period variation of the Jacobian $J$ of $X$, and the generic-point description $X(E)=X(K)\sqcup\{P\}$. These are the geometric and arithmetic inputs of *Gonality, Rigidity and Rational Points for Ordered Difference Chains* and *The First Moving Competitor for Ordered Difference Chains*, including Section 8 of the latter. We specify the role of its finiteness theorem below.

At a sampled tuple take the **unshifted** target $a=f_T(P_T)+s$ with $s\in\mathbb Q$, $H(s)\le B^L$. We remove the proper parameter locus where this notation or the fibre models fail. Only discuss $a$ for which the 49 geometric points are distinct. An invariant $k$-subset means an unordered subset of exactly $k$ of these points fixed as a set by the absolute Galois group of $\mathbb Q$. Equivalently, it is a union of whole closed points of total degree $k$.

For each $2\le k\le24$ there is a fixed finite set $\mathcal A_k\subset\mathbb P^1(K)$ of exceptional **unshifted** targets. It is independent of the sampling height. Its elements specialize as functions of the nine observations. The set is defined intrinsically in Section 2 and is not numerically enumerated. With the same $h$ and boxes as in **SURFACE.md**, put
$$
 D_k=\binom{49}{k},\qquad
 \gamma_k=\frac32\sqrt{hL/D_k}.
$$
Fix $0<L<hD_k/9$. Outside a proportion
$$
 \ll_{\epsilon,L} B^{-h/2}+ B^{\gamma_k-h/2+\epsilon}
 \tag{1}
$$
of generating tuples, **no** such shift with $a\notin\mathcal A_k(T)$ admits an invariant $k$-subset. Here and below a set of targets is evaluated on the underlying observation row. This is simultaneous in all shifts in the given range.

Two consequences illustrate the different height scales.

* For $L<1176h/9=392h/3$, outside a density-zero set of tuples, every such fibre with $a$ outside $\bigcup_{k=2}^{24}\mathcal A_k(T)$ is either irreducible or a rational point together with a single closed point of degree 48. Indeed $D_2=1176$ is the least of these degrees. Any other decomposition has a union of orbits of size between 2 and 24, since two singletons already give such a union. The joint exceptional proportion is $\ll_{\epsilon,L} B^{-h/2}+B^{2\gamma_2-h+\epsilon}$.
* For $L<49h/9$, outside a density-zero set of tuples, all these fibres are irreducible if in addition $s\ne0$ and $a\notin f(X(K))(T)$. The latter additional exclusion uses the finite set of generic boundary values. For the joint statement the exceptional proportion is
$$
 \ll_{\epsilon,L} B^{-h/2}+B^{2\gamma_1-h+\epsilon},\qquad
 \gamma_1=\frac32\sqrt{hL/49}.
$$
An irreducible fibre here is one closed point of degree 49. None of the conclusions says that every specialized fibre at an excluded target actually splits.

## 2. Subset curves and the exceptional targets

On the complement of the branch values, take the finite étale scheme of unordered $k$-element subsets of the fibre of $f$. Its smooth projective completion $Y_k$ is geometrically integral by transitivity of $S_{49}$ on subsets. Write $g_k:Y_k\to\mathbb P^1$ for the resulting map of degree $D_k$. This construction over $K$ specializes on an open by taking ordered distinct tuples in the étale fibre product and quotienting by permutations, then spreading out the completion. A rational invariant subset over a good target thus gives a rational point on the specialized $Y_k$.

A transposition moves precisely $2\binom{47}{k-1}$ subsets, those containing exactly one of its two labels. It therefore contributes $\binom{47}{k-1}$ to the ramification divisor. Riemann–Hurwitz gives
$$
 g(Y_k)=1-D_k+369\binom{47}{k-1}
 =1+D_k\left(\frac{369 k(49-k)}{49\cdot48}-1\right).
$$
At $k=2$ this is $16168$. Both $D_k$ and $k(49-k)$ increase for $2\le k\le24$, so all these genera exceed 321. At $k=1$ the same formula gives 321, as a check.

For $2\le k\le24$ a point of $Y_k(E)$ is a rational map $X\dashrightarrow Y_k$ over $K$. It extends on the complete smooth source and must be constant by Riemann–Hurwitz. Its value is $K$-rational since $K$ is algebraically closed in $K(X)$. Thus $Y_k(E)=Y_k(K)$. Define
$$
 \mathcal A_k=\{a\in\mathbb P^1(K): f^{-1}(a)
 \text{ is étale and has an invariant } k\text{-subset over }K\}.
$$
This is the image under $g_k$ of the $K$-points over the étale locus. To verify finiteness using only the earlier arithmetic input, each such subset consists of closed points of $X/K$ of degrees at most $k\le24$. Theorem 3 of the preceding degree-48 study states that the collection of closed points of degrees at most 48 is finite over $K$. Thus there are only finitely many possible targets. No additional finiteness assertion for specialized curves is used.

Delete the branch fibres and the fibres over $\mathcal A_k$ from $Y_k$. The resulting open over $E$ has **no** $E$-point. The observable to use on this curve is $g_k-f(P)$, still of degree $D_k$. The excluded list concerns $g_k$ itself, and is not a list of constant numerical shifts.

For $k=1$ use $Y_1=X$. Deleting the fibres over $f(X(K))$ and $f(P)$ leaves no $E$-point by the generic-point description. The latter deletion corresponds to $s=0$. One may apply **SURFACE.md** directly to the open $X_E\setminus X(K)$, retaining $P$, and then restrict the conclusion to these targets. Here $X(K)$ is the fixed finite set of rational points on the generic curve, not the set of points of a numerical fibre.

## 3. Why the determinant applies without a simplicity claim for the subset Jacobian

Over the étale locus the subset is an effective divisor $D$ on $X$. The map
$$
 Y_k\longrightarrow J,\qquad D\longmapsto[D-kO]
$$
uses any fixed $K$-rational boundary point $O$ and extends across the missing points by properness. It is nonconstant because distinct effective divisors of degree $k<49$ cannot be linearly equivalent, by gonality. After freezing all but a generating coordinate along which $J$ varies as in **SURFACE.md**, the same morphism is nonconstant on the geometric generic curve. In particular no constant curve over the algebraic closure of the frozen parameter field can map nontrivially to this $Y_k$. Otherwise composition would give a nonzero homomorphism from a constant Jacobian to the simple varying $J$, excluded by the argument in Section 3 of **curves.md**.

Use the surface construction of **SURFACE.md**, Sections 1–2, with this degree-$D_k$ map and the indicated open without a rational section. Those sections of the proof require only a smooth geometrically integral curve, a varying coordinate and the finite map. With $M=B^{\gamma_k+\eta}$, they give either $O(M^2)$ selected points per frozen line or curves of total degree $O(M)$ carrying the selected points. The counting argument in **curves.md**, Section 4, handles large-degree, nonrational and vertical components unchanged. For bounded-degree components make just the following two choices.

* For degree $e=1$ over the varying coordinate, the parameter argument of Section 3 of **curves.md** applies. A positive-dimensional family of bounded-degree sections would give a nonconstant map from a constant curve to $Y_k$, which we just excluded. The resulting proper incidence projects to a fixed thin set because the indicated open has no generic $E$-point. In the common-denominator model a purely transcendental extension preserves that absence by specialization.
* For every $e\ge2$ use the one-coordinate determinant estimate directly, costing $O_\eta(B^{h/2+\eta})$ per bounded-degree component. No assumption about geometric simplicity or gonality of $Y_k$ is needed at this step.

Consequently the proportion is
$$
 \ll_\eta B^{-h/2}+B^{-h+\eta}(M^2+M B^{h/2}).
$$
Since $\gamma_k<h/2$, choosing $\eta$ sufficiently small gives (1). 
### A stronger estimate for the joint statements

For every $e$ with $ek<49$, the same rigidity argument applies to bounded-degree multisections of degree $e$. Indeed, if their parameter scheme over the frozen base had positive-dimensional geometric generic fibre, a constant curve would map nontrivially into $\operatorname{Sym}^e Y_k$, generically with all entries on the indicated étale open. Sum the $e$ unordered divisors of degree $k$ to obtain an effective divisor of degree $ek$ on $X$. The resulting map to $\operatorname{Sym}^{ek}X$ is still nonconstant. A fixed sum admits only finitely many decompositions into $e$ effective divisors of degree $k$, and in the étale locus each summand specifies its point of $Y_k$ uniquely. This works even when some supports overlap. By gonality the degree-$ek$ Abel map is injective on geometric points, so the composite into $J$ after translation by $-ekO$ is nonconstant. This is impossible for a constant curve as before.

For $2\le k\le16$ this treats all $e\le3$. Use $B^{h/4}$ instead of $B^{h/2}$ inside the parentheses above for the remaining components. The estimate becomes $\ll_{\epsilon,L} B^{-h/2}+B^{2\gamma_k-h+\epsilon}$ by the final calculation in Section 3 of **SURFACE.md** with threshold four. For $17\le k\le24$ rigidity still treats $e\le2$, leaving the factor $B^{h/3}$. In the joint range $L<hD_2/9$,
$$
 \gamma_k\le\gamma_3<\frac h2\sqrt{D_2/D_3}
 =\frac h2\sqrt{3/47}<\frac h6.
$$
Both remaining terms are then absorbed by $B^{-h/2}$ for sufficiently small $\eta$. Taking the finite union therefore gives the first joint bound. For $k=1$ use the stronger theorem in **SURFACE.md** and $\gamma_1>\gamma_2$ to obtain the second.

## 4. A version independent of the earlier arithmetic finiteness theorem

For fixed $L$ and a fixed exponent loss one can instead use just the bounded-degree incidence constructed in the last argument. Each of its finitely many components dominant over the generating space has degree at least two, or gives an $E$-rational section. For $k\ge2$ the latter sections are $K$-constant as maps from $X$, by the genus calculation. Delete their finitely many target functions and the proper loci of failures of specialization. All other components give a fixed thin set as before. This proves the same bounds with a possibly cutoff-dependent finite list, without invoking the finiteness theorem for all low-degree points. For $k=1$ keep the earlier generic-point description. The main version gives an intrinsic list independent of the exponent and the auxiliary construction.

