# Counting the curves left by the surface determinant

All statements below are over the rationals. Constants in big-O notation may depend on the fixed family, charts, degrees declared fixed, and the positive exponent loss. Heights of fractions are multiplicative. Sections 1 and 2 also give a standalone estimate for the contribution of a fixed thin set. Section 3 is the geometric reason that low-degree multisections do not need to be counted separately for each auxiliary equation.

## 1. One projected coordinate

Use either integers of size at most $B$ with $h=1$, or reduced fractions of height at most $B$ with $h=2$. Consider an absolutely irreducible plane polynomial $F(t,z)$ of bounded degree over $\mathbb Q$, of $z$-degree $e>0$. Suppose its primitive coefficients are at most $B^C$. Take an integer $\Delta\ne0$ such that for $p\nmid\Delta$ the bihomogeneous closure preserves its bidegree and is geometrically integral modulo $p$. Such a certificate of size $B^{O(1)}$ is available by a finite list of integral polynomials in the coefficients. Indeed reducibility in each fixed bidegree is a finite union of closed images of products of projective spaces under multiplication. Include leading coefficients for degree preservation. Pick one of the finitely many defining equations of the bad locus that is nonzero at the chosen coefficients.

Put
$$
 W(\Delta)=\exp\left(\sum_{p\mid\Delta}\frac{\log p}{p}\right).
$$
The number of distinct allowed $t$ for which $F(t,z)=0$ has a rational solution is
$$
 \ll B^{h/e}W(\Delta). \tag{1}
$$
Here and below all implied constants are uniform in the coefficients under the stated conditions. When $|\Delta|\le B^{O(1)}$, the weight is at most $(\log(2B))^{O(1)}$, by splitting the prime sum at $\log(2B)$ and using the elementary prime sum estimates.

Here is the argument, including the normalization of the exponents. Select one solution per $t$. Its second coordinate has height $B^{O(1)}$ by the rational-root test. No specialization can make the polynomial identically zero in $z$ since $F$ is absolutely irreducible and depends on $z$. Use the $m=e(N+1)$ bihomogeneous monomials of bidegree $(N,e-1)$ on primitive coordinate pairs. A nonzero determinant $L$ on $m$ rows satisfies
$$
 \log |L|\le \frac{h m^2}{2e}\log B+O(m\log B+m\log m).
$$
For integral $t$ one sums its individual exponents from $0$ through $N$. For fractional $t$ each column uses the bound $B^N$.

At a good prime, partition rows by residue point $R$ with class size $a_R$ and curve multiplicity $\mu_R$. The sum of multiplicities over all rational residue points is $\le p+O(\sqrt p)$ by the Weil bound on the normalization and the bounded number and multiplicity of singularities in fixed degree. For detail on the local determinant, work in an affine chart and translate by a lift of the centre. Homogeneous row scaling uses only units. Evaluation modulo $p^r$ factors through the local equation quotient truncated at total degree $r$. Modulo $p$ the multiples of the equation by monomials of degree below $r-\mu_R$ are independent by their lowest terms. The truncated quotient therefore needs at most $\mu_R r$ generators by Nakayama. The same bound holds for the evaluation image and its submodules over $\mathbb Z/p^r$ by the invariant factor theorem. In any full row-block minor at most $\mu_R r$ invariant factors have valuation below $r$. The minor valuation is at least
$$
 \sum_{r\ge1}\max(0,a_R-\mu_Rr)\ge a_R^2/(2\mu_R)-a_R/2.
$$
Expanding by row blocks and applying Cauchy–Schwarz gives
$$
 v_p(L)\ge \frac{m^2}{2(p+O(\sqrt p))}-\frac m2.
$$
Summing over good primes through $m$ gives
$$
 \log|L|\ge \frac{m^2}{2}\big(\log m-\log W(\Delta)-O(1)\big).
$$
This uses $\sum_{p\le x}\log(p)/p=\log x+O(1)$ and $\sum_{p\le x}\log p=O(x)$. With $m$ the first multiple of $e$ above a sufficiently large constant times $B^{h/e} W(\Delta)$ the bounds contradict one another. Thus there are fewer than $m$ points or a nonzero auxiliary equation of bidegree $(N,e-1)$ vanishes on them. The latter cannot contain the given curve by its second degree. Bézout gives $O(m)$ intersections, proving (1). This is the curve argument of the earlier note on growing shifts, following the weighted global determinant method [1].

One variant will be useful. For bounded total degree one need not assume coefficient bounds if only points with $H(z)\le B^C$ are counted. If there are more points than the square of the total degree, evaluation of polynomials up to that degree has one-dimensional kernel by Bézout. Clearing the rows and taking maximal minors produces defining coefficients of size $B^{O(1)}$. Otherwise the desired estimate is immediate.

## 2. Fixed thin sets in three boxes

For any **fixed** thin subset of rational affine $n$-space, its proportion in these boxes is
$$
 \ll B^{-h/2}. \tag{2}
$$
Use $h=1$ for integers and common projective height and $h=2$ for independently bounded rational coordinates. The projective model uses primitive homogeneous representatives with positive denominator. Its claim follows from the integer case in $n+1$ variables since adjoining the common denominator is a purely transcendental extension and preserves each cover degree. Primitive representatives have positive limiting proportion. The other two cases are products of coordinate sets of cardinality comparable with $B^h$.

Here a thin set is contained in a finite union of proper subvarieties and images of rational points under dominant generically finite maps of integral varieties of degree at least two. Proper subvarieties cost $O(B^{-h})$ by the polynomial zero count. To treat a cover, induct on $n$ and write its function field as $L$ finite of degree $e\ge2$ over $F(t)$, where $F=\mathbb Q(w)$ is the field of the other coordinates. If the relative algebraic closure $F'$ of $F$ in $L$ exceeds $F$, the cover factors rationally through a cover of the frozen space of degree $[F':F]\ge2$. Away from the proper image closure of its indeterminacy set, a rational lift gives a rational lift of $w$ to this cover. Apply induction. In dimension zero a nontrivial finite field extension has no rational point.

Otherwise $L/F$ is regular in characteristic zero. A primitive equation $F_0(t,z)$ over $F$, made primitive in $t$, is absolutely irreducible over $\overline F$ of $z$-degree $e$. Indeed geometric integrality over the frozen field follows from regularity. Outside a proper subset of the input space a rational lift supplies a rational solution. A fixed nonzero certificate polynomial in $w$ guarantees the good bidegree and irreducibility conditions after specialization. Use the preceding closed-locus construction with the rational-function coefficients cleared, and include denominators. Its zero set costs $O(B^{-h})$. For frozen rational coordinates use primitive pairs, so the specialized certificate is an integer polynomial in those pairs of size $B^{O(1)}$.

The average of $W(R(w))$ for any fixed nonzero integer polynomial $R$ on integer boxes, omitting zero values, is bounded uniformly in $B$. Indeed primes beyond $c\log B$ contribute at most $\log|R(w)|/(c\log B)=O(1)$ to its logarithm. For $c>0$ small the primorial through $c\log B$ is at most each side length. Enlarge to complete residue boxes at bounded cost. The Chinese remainder theorem bounds the mean contribution of the small primes by a constant times
$$
 \prod_{p\le c\log B}\left(1+(p^{1/p}-1)
 \frac{\#\{w\bmod p:R(w)=0\}}{p^{\dim w}}\right).
$$
The local fraction is $O(1/p)$ aside from finitely many primes, so the product is bounded. For separate fractions enlarge the primitive pairs to their full boxes at bounded cost. In (1), summing over the frozen data now gives a proportion $O(B^{-h+h/e})$, proving (2). A cover need not retain its full degree on the geometric line when the constant extension is nontrivial. The induction step handles that case.

## 3. Rigidity of bounded-degree multisections

Let $T=(w,t)$ denote the generating coordinates on an open of affine $n$-space. Let $Y\to T$ parametrize distinct regular competitors on an open of their complete smooth curve $X$ over $\mathbb Q(T)$. Use an affine chart with coordinates $(t,z_1,\ldots,z_r)$ in the frozen fibre $Y_w$. Take $k=\overline{\mathbb Q(w)}$. Assume the following geometric inputs.

* The complete curve over $k(t)$ has geometric gonality $\Gamma\ge 4$ and geometrically simple Jacobian $J$.
* The Jacobian varies along $t$ with nonzero period differential. In the application one may choose such an original coordinate since the total variation has rank six.
* There is no distinct regular competitor over $\mathbb Q(T)$. The pair space is integral of dimension $n+1$ on the open in use.

**Lemma.** For every fixed $K$, all geometric integral curves in the frozen surfaces meeting the given chart, with projective degree $\le K$ and dominant projection of degree $1\le e<\Gamma$ to $t$, are contained on that chart in a single proper closed subset of $Y$, after possibly excluding a proper locus of frozen parameters. This assertion concerns their union as $w$ varies. In particular its rational points project into one fixed thin set of generating tuples.

**Proof.** First there is no nonzero map from a constant abelian variety to $J$ over $k(t)$. Such a map would be surjective by geometric simplicity. Spread over an open of the $t$-line and embed $k$ into $\mathbb C$. Pullback then embeds the first rational cohomology of the varying fibres into a constant variation of Hodge structures. The image is locally constant as a rational subspace, and its Hodge filtration is its intersection with the constant filtration by strictness, equivalently by the direct decomposition into types $(1,0)$ and $(0,1)$. This forces zero period derivative. The same argument works on finite covers of the line.

Here are details giving uniformity in the moving auxiliary curves. For such a curve $C$, its generic fibre over $t$ gives an unordered tuple of $e$ distinct geometric points $z^{(j)}$. Encode them by
$$
 G(t,U,V)=\prod_{j=1}^e\left(V+\sum_{i=1}^r U_i z_i^{(j)}\right).
$$
The coefficients in $U,V$ are rational functions of $t$ over the algebraically closed frozen field. Each has degree at most $eK$. In fact on the normalization of the projective closure the coordinate poles are bounded by the hyperplane divisor at infinity of degree $\le K$. Over each place $a$ of the $t$-line the possible pole order of a coefficient is bounded by $e$ times the sum of the multiplicities of this divisor above $a$, using the extension valuations divided by their ramification indices. Summing proves the claim including infinity.

Normalize the coprime numerator and denominator of each coefficient with monic denominator. These bounded lists lie in finitely many parameter charts over the frozen base. The condition that for generic $t$ the form factors into $e$ distinct normalized factors with coordinates in $Y_{w,t}$ is constructible. Indeed first allow $t$ and the coordinates to vary, impose the polynomial equalities and open conditions, and eliminate the coordinates by Chevalley. In a finite disjunction of locally closed conditions the generic-$t$ criterion amounts to vanishing of all coefficients of required identities and nonvanishing of at least one coefficient of each required inequation.

If a resulting parameter space had a positive-dimensional geometric generic fibre, choose an integral curve in it, taking its smooth completion $D$ over $k$. Its generic form gives a nonconstant rational map
$$
 D_{k(t)}\dashrightarrow \operatorname{Sym}^e X .
$$
The tuple descends as an unordered divisor by uniqueness of the normalized factorization. Nonconstancy follows from the unique normalized coefficient representation. Compose with the degree-$e$ Abel map to $\operatorname{Pic}^e X$. This map separates geometric points since two different equivalent effective divisors would yield a pencil of degree at most $e<\Gamma$ after removing their common part. Subtract the image of any constant base point of $D$ after extending the composite by properness. The universal property of the Jacobian gives a nonzero homomorphism from the constant Jacobian of $D$, a contradiction. Hence each geometric generic parameter fibre is finite.

After removing a proper locus of $w$, the parameter spaces are therefore quasi-finite over the frozen space. Take the incidence of the normalized factors only at $t$ where every denominator is nonzero and the factors are distinct and in the indicated open. Each such $t$ gives at most $e$ factors, so the incidence contributes at most one further dimension. Take its closure in $Y$ to retain all points on the indicated curves, including special fibres where the list has poles. Its dimension is at most $(n-1)+1=n$, as required. This construction is over $\mathbb Q$ and only the finite parameters of bounded degree are involved. A component projecting dominantly onto $T$ has degree at least two by the no-second-section hypothesis. The other components have proper image closure. This proves the lemma. For the common-denominator model the substitution $t=a/b$ is a linear rescaling with $b$ frozen. It preserves both degrees. Apply the geometric assertion in the original $T$ coordinates. $\square$

The lemma uses no uniform rational-point bound on the individual numerical curves. Its rigidity argument requires geometric simplicity and variation, in addition to the gonality input. For $e=1$ alone finiteness over $k(t)$ would also follow directly by the Manin–Grauert theorem [3].

## 4. Counting after the surface cut

Suppose for each frozen choice that the selected rational points have affine coordinate heights $\le B^C$, with one selected point per allowed $t$. Assume that they are covered by geometric irreducible curves of total degree $O(M)$ on the surface, with $M\ge1$. In the common-denominator model count the integral coordinate $a=bt$ and include its rescaling in the chart. For each $\epsilon>0$, **outside a single fixed thin set**, the number of selected points on each frozen slice is
$$
 \ll_\epsilon B^\epsilon\big(M^2+M B^{h/\Gamma}\big). \tag{3}
$$
A curve vertical over $t$ contributes at most one point. A geometric component not defined over $\mathbb Q$ contains rational points only in its intersection with a distinct conjugate. Its contribution is at most the square of its degree by Bézout. These costs sum to $O(M^2)$.

For a remaining curve of degree $\delta$ project to each plane $(t,z_i)$. Each image curve has degree $b_i\le\delta$. If some $b_i\ge K_0$ for a sufficiently large **fixed** $K_0=K_0(C,\epsilon)$, use Binyamini–Cluckers–Novikov [2, Theorem 1] on the corresponding geometrically integral plane curve. The selected points have distinct $t$, so no factor for the projection degree is needed. Their count is at most
$$
 \ll b_i^2 B^{2C/b_i}(\log(2B))^{O(1)}
 \ll_\epsilon \delta^2 B^\epsilon ,
$$
enlarging $C$ once to bound all coordinates including $t$. This is where quadratic dependence on the degree matters. If every $b_i<K_0$, then $\delta\le K_0^r$. Indeed the $r$ separate plane equations have finite generic fibre over $t$, and a dominant curve is a component of their common zero set. Apply the degree bound for intersection of hypersurfaces. In particular a large extension obtained by combining many small extensions causes no problem since $r$ is fixed.

For these bounded-degree components with $e<\Gamma$ apply Section 3 once at $K=K_0^r$. Their entire contribution is in the stated thin set. If $e\ge\Gamma$, choose a small integral linear combination $z$ of the $z_i$ separating the $e$ geometric generic points. For each pair of points the forbidden coefficients form one hyperplane. A grid with side length greater than $\binom e2$ suffices. This plane projection has $z$-degree $e$ in the defining equation and bounded total degree. Coordinate heights remain $B^{O(1)}$. The coefficient-free variant of (1) gives $O_\epsilon(B^{h/\Gamma+\epsilon})$ points on each such component. Summing proves (3).

When $M=B^{\gamma+o(1)}$, division by the slice cardinality scale $B^h$ and summation give an exceptional proportion outside the fixed thin set of
$$
 \ll_\epsilon B^{-h+\epsilon}\left(B^{2\gamma}+B^{\gamma+h/\Gamma}\right).
$$
For primitive homogeneous tuples one uses the upper bound on the count of all frozen representatives and divides by the total number of primitive tuples. No lower bound on an individual primitive slice is needed. Including the thin set via (2), the proportion is
$$
 \ll_\epsilon B^{-h/2}+B^{-h+2\gamma+\epsilon}. \tag{4}
$$
For $\Gamma>4$ this follows from $M B^{h/\Gamma}\le (M^2+B^{2h/\Gamma})/2$ with loss chosen small enough in the second term. At $\Gamma=4$ and fixed $\gamma<h/4$ absorb a small loss into the strict gap $h/4-\gamma$. For $\gamma\ge h/4$ absorb the mixed term in $B^{2\gamma+\epsilon}$. The thin set in (3) may depend on $\epsilon$ and the chart, and is independent of $B$.

## References

1. T. Buggenhout, R. Cluckers, P. Salberger, T. Santens and F. Vermeulen, [Serre's question on thin sets in projective space](https://arxiv.org/pdf/2506.13471), §§3.1–3.2. The fixed-cover slicing and averaging in Sections 1–2 above are given explicitly for the present boxes.
2. G. Binyamini, R. Cluckers and D. Novikov, [Bounds for rational points on algebraic curves, optimal in the degree, and dimension growth](https://arxiv.org/pdf/2302.04209), Theorem 1. This theorem uses the separate heights of the two affine coordinates.
3. P. Samuel, [Lectures on Old and New Results on Algebraic Curves](https://mathweb.tifr.res.in/Documents/Publications/Lectures/tifr36.pdf), Tata Institute, 1966, Introduction, theorem of Manin and Grauert. Used only for comparison.
