# Counting rivals of polynomially bounded height on a family of curves

## Statement and geometric inputs

Let $T=(T_1,\ldots,T_n)$ be independent rational coordinates. Let $X/\mathbb Q(T)$ be a smooth projective geometrically integral curve of genus at least two, $U\subset X$ a nonempty open and $P\in U(\mathbb Q(T))$ a supplied point. Assume

1. the Jacobian is geometrically simple and its principally polarized isomorphism class varies with $T$,
2. $U(\mathbb Q(T))=\{P\}$ and the geometric gonality is $\Gamma\ge4$, and
3. $g:X\to\mathbb P^1$ is any fixed rational function over $\mathbb Q(T)$ of positive degree $D$.

Use the smooth model and these data over a sufficiently small fixed dense open of the parameter space. Write $H(a/b)=\max(|a|,b)$ for primitive integers $a,b$ with $b>0$ and $H(\infty)=1$.

|Sampling space of distinct generating tuples|Size up to constant factors|$h$|
|---|---:|---:|
|Integers $\lvert T_i\rvert\le B$|$B^n$|1|
|Common projective height $H([1:T_1:\cdots:T_n])\le B$|$B^{n+1}$|1|
|Rational coordinates of separate heights $H(T_i)\le B$|$B^{2n}$|2|

The size estimates follow by counting primitive representatives. A fixed proper algebraic subset costs a proportion $O(B^{-h})$ by the polynomial zero bound in these coordinates. For separate heights, apply that bound to the grid of distinct fractions.

**Theorem.** Fix $L>0$ and $\epsilon>0$. Put
$$
\gamma=\frac32\sqrt{\frac{hL}{D}}.
$$
If $\gamma<h/2$, equivalently $L<hD/9$, the proportion of tuples which admit a rational point $Q\in U_T(\mathbb Q)\setminus\{P_T\}$ with $H(g_T(Q))\le B^L$ is
$$
\ll_{\epsilon,L} B^{-h/2}+B^{2\gamma-h+\epsilon}.
$$
For integral finite $g_T(Q)$ one can replace $L$ by $L/2$ in $\gamma$, giving $L<2hD/9$. For $h=1$ and integral finite targets the triangular variant in Section 4 further improves this to $\gamma=\sqrt{L/D}$ and $L<D/4$. Constants may depend on the fixed geometric data.

For the nine-term chain problem, the geometric inputs are precisely the generic regular uniqueness theorem of *Nine-term rigidity*, published as *Gonality, Rigidity and Rational Points for Ordered Difference Chains*, v1.0.0 ([GitHub](https://github.com/gabrielguimaraessani/nine-term-rigidity); Zenodo version DOI [10.5281/zenodo.25724452](https://doi.org/10.5281/zenodo.25724452), concept DOI [10.5281/zenodo.25724451](https://doi.org/10.5281/zenodo.25724451)) (Section 1 of **What generic identification means in this problem**), the geometric simplicity and positive variation of the Jacobian from the period calculation, and the degree-49 pencil and gonality theorem on the genus-321 curve. One can use $g=f-f(P)$ on the locus where $f(P)$ is finite. The resulting exponents for rational shifts are any $L<49/9$ and $L<98/9$ respectively for $h=1$ and $h=2$. The same theorem applies directly to $g=f$, with its own height convention. Changing a target coordinate depending on $T$ may change a numerical height substantially.

The estimate alone does not determine the full specialized Galois group, prove thinness of the full exception set or exclude rivals at unrestricted heights. The bound measures a single rational observable. All inverses of fixed degree-raising changes of observable need to be accounted for before comparing two cutoffs.

## 1. Freezing all but one generating coordinate

Some original coordinate $T_i$ has non-isotrivial generic line. Indeed a nonconstant rational function on the principally polarized Jacobian moduli image pulls back to a nonconstant function of $T$ which must depend on at least one coordinate in characteristic zero. Freeze the others, denoted $W$, and write $t=T_i$. For common projective height, write $T_j=a_j/b$, freeze $b$ as well as all $a_j$ for $j\ne i$, and use $t=a_i$. Over $\mathbb Q(W)$ this is a linear change of the varying coordinate with an extra transcendental $b$. A curve of genus at least two acquires no new rational point under a purely transcendental extension. For one variable a new point would give a nonconstant rational map from the projective line to that curve, contrary to Riemann–Hurwitz. This also follows by specializing any putative second regular section away from the proper closed set where it fails to be distinct and regular.

For simplicity work on the finite $s=g_T(Q)$ chart first. The chart $s=1/g_T(Q)$ covers infinity with exactly the same heights for nonzero values. In the integer version only finite integral target values need be considered.

Shrink the parameter space once so that the family is smooth and proper with geometrically integral fibres, $U$ is its specified relative open, $P$ is a section, and $g$ is a finite morphism of degree $D$ on the family to the relative projective line. These conditions follow by spreading out the generic curve, its finite map and the open, and deleting the nonfinite or bad loci using properness. One can also spread the finite locally free algebra of the generic finite map on the two standard target charts, including the gluing. Take the remaining parameter set principal, given by $\delta(W,t)\ne0$.

After freezing $W$ the inverse image of the affine target chart is an affine surface
$$
Y_W \longrightarrow (\mathbb A^1_t\setminus V(\delta(W,t)))\times\mathbb A^1_s
$$
finite over the displayed base. It is smooth and geometrically integral whenever the line meets our parameter open. Smoothness follows from smoothness over the line, and every component dominates the line since smooth morphisms are open. Geometric integrality then follows from that of the generic fibre. We use an affine embedding with coordinates $t,s,\delta^{-1},z_1,\ldots,z_k$ and the finite algebra generators $z_i$. All defining equations have bounded degree independent of the frozen values. The projective closure in an ordinary projective space has bounded degree by Bézout.

Choose a constant rational linear combination $z$ of the generators that generates the function field over $\mathbb Q(W,t,s)$. Such combinations exist by separability, avoiding the finitely many hyperplanes of failure to distinguish two embeddings. Its primitive equation $F(W;t,s,z)$ is obtained by clearing denominators and dividing out content in $(t,s)$ over $\mathbb Q(W)$. It has $z$-degree $D$. The surface is geometrically integral over $\mathbb Q(W)$, so its function field remains of degree $D$ over $\overline{\mathbb Q(W)}(t,s)$, with the same primitive element. Primitivity of the polynomial also persists under algebraic constant extension, for a new common factor would give a common divisor by taking all its conjugates. Thus $F$ is absolutely irreducible over the frozen parameter field.

Homogenize $F$ separately in the three variables. After shrinking the frozen open, the following hold.

* The trihomogeneous equation has the same multidegree and is absolutely irreducible. It vanishes on $Y_W$ in the chosen coordinates. In particular $z$ has degree $D$ over $\mathbb Q(t,s)$ on every such surface, since $(t,s)$ are dominant.
* The same absolute irreducibility and multidegree hold modulo every prime $p\nmid A(W)$ for a nonzero integer certificate $A(W)$ after clearing frozen denominators. Here $1\le |A(W)|\le B^{C_0}$ uniformly.

Indeed the set of reducible forms of a fixed multidegree is a finite union of closed images of products of projective coefficient spaces by multiplication. This construction works over the integers. Use a polynomial condition detecting the complement at our generic point, and also nonzero coefficients for preservation of multidegree. Clear all denominators, including any fixed exceptional residue characteristics. Frozen values removed by these finitely many nonvanishing conditions cost proportion $O(B^{-h})$. In the separate-height model these conditions are first imposed on the actual fractions before clearing denominators.

Choose at most one rival for each $t$ for this $W$. Each resulting affine point, viewed as a point in ordinary projective space with first coordinate $1$, has height at most $B^C$ for a fixed $C$. Indeed each $z_i$ is integral over the coordinate ring of the displayed base before freezing, after localization in $W$ if necessary. Evaluating a fixed monic equation and clearing denominators bounds the heights of all its rational roots by $B^{O(1)}$ by the rational-root theorem, including after zero roots are removed. The same bound holds for $\delta^{-1}$ and for $z$. A common denominator over these finitely many coordinates changes only $C$.

## 2. A two-variable determinant

Set $a=h/2$ and $b=L$ for rational targets, or $b=L/2$ for integral targets. Fix $\eta>0$. Choose integers $u,v\asymp B^{\gamma+\eta}$ with $u/v\to b/a$. Let
$$
m=D(u+1)(v+1),\qquad
\gamma=\frac{3}{2\sqrt 2}\,2\sqrt{\frac{ab}{D}}.
$$
Use the $m$ monomials $t^i s^j z^\ell$ for $0\le i\le u$, $0\le j\le v$, $0\le\ell<D$, homogenized separately to multidegree $(u,v,D-1)$. Their restrictions to $Y_W$ are linearly independent by the degree of $z$ over $\mathbb Q(t,s)$.

Choose $m$ selected points, if that many exist. Evaluate the monomials in primitive homogeneous coordinates, obtaining an integer determinant $E$. If nonzero, its absolute size satisfies
$$
\begin{aligned}
\log |E| &\le m(au+bv+O(1))\log B+O(m\log m)\\
 &\le m^{3/2}\left(2\sqrt{ab/D}+o(1)\right)\log B.
\end{aligned}
$$
For integer $t$ the exponent in a column is $i$, averaging to $u/2$, while for rational $t$ every column costs at most $u$. For the target the budget is $jL$ for integral values and $vL$ in the rational case. The exponent coming from $z$ is bounded independently of $u,v$.

### Divisibility at a good prime

Use the absolutely irreducible trihomogeneous surface $F=0$ in $(\mathbb P^1)^3$ modulo $p\nmid A(W)$. At each of its rational points $R$, let $\mu_R$ be its multiplicity. Then
$$
\sum_R \mu_R \le p^2+O(p^{3/2}).
$$
Indeed Lang–Weil in the Segre embedding applies uniformly by bounded degree [1]. The singular locus has dimension at most one and bounded degree, by intersecting in each chart with a nonzero partial derivative. Such a derivative exists by geometric integrality over the perfect residue field. Thus the singular points add $O(p)$ to the ordinary count, as multiplicities are bounded.

Group the rows by reduction $R$. For $q$ rows in one group every $q\times q$ minor on them has valuation at least
$$
\frac{2\sqrt2}{3}\frac{q^{3/2}}{\sqrt{\mu_R}}-O(q).
$$
Here are details for the multiprojective chart, in the spirit of [2, Lemma 3.5]. Divide each row by the relevant homogeneous unit powers and center the three affine coordinates at an arbitrary integral lift of $R$. All point coordinates in this chart now belong to $p\mathbb Z_p$. For the translated local equation $G$, evaluation modulo $p^r$ factors through
$$
\mathbb Z_p[x_1,x_2,x_3]/(G,(x_1,x_2,x_3)^r).
$$
This finite module has a generating set of size at most
$$
c_r=\binom{r+2}{3}-\binom{\max(r-\mu_R,0)+2}{3}
\ \le\ \frac{\mu_R}{2}r^2+O(r).
$$
For this, reduce modulo $p$ and use Nakayama's lemma. The multiples of the reduced $G$ by monomials of degrees less than $r-\mu_R$ are independent modulo the indicated power, by taking the lowest nonzero homogeneous term. The constants are uniform since all the multiplicities are bounded.

The column module of the minor modulo $p^r$ is contained in the image of the evaluation module. A submodule of a module generated by $c_r$ elements over $\mathbb Z_p$ needs at most $c_r$ generators, by lifting to a free module. Thus at most $c_r$ Smith valuations of the minor are less than $r$. Summing over $r$ gives a lower bound $\sum_{r\ge1}\max(0,q-c_r)$ for its valuation. Summing up to $\lfloor\sqrt{2q/\mu_R}\rfloor$ yields the asserted constant, also when some rows coincide.

Writing $q_R$ for the row counts and expanding along the groups, Hölder's inequality gives
$$
\begin{aligned}
v_p(E)&\ge\frac{2\sqrt 2}{3}\sum_R\frac{q_R^{3/2}}{\sqrt{\mu_R}}-O(m)\\
&\ge \frac{2\sqrt 2}{3}\frac{m^{3/2}}{(\sum_R\mu_R)^{1/2}}-O(m)\\
&\ge \frac{2\sqrt 2}{3}m^{3/2}(p^{-1}-O(p^{-3/2}))-O(m).
\end{aligned}
$$

### Summing and cutting the surface

Sum over good primes $p\le\sqrt m$ with weights $\log p$. The elementary prime sums are $\sum_{p\le x}\log p=O(x)$ and $\sum_{p\le x}(\log p)/p=\log x+O(1)$. For completeness the first follows by bounding the primes between $n$ and $2n$ by the central binomial coefficient and summing dyadically. The second follows by expanding $\log(n!)$ in prime powers. The floors contribute $O(n)$ by the first bound, the terms at prime powers of exponent at least two are $O(n)$ by convergence of $\sum_p(\log p)/(p(p-1))$, and $\log(n!)=n\log n+O(n)$. For the bad primes,
$$
\sum_{p\mid A(W)}\frac{\log p}{p}
\le \sum_{p\le \log B}\frac{\log p}{p}
+\frac{\log|A(W)|}{\log B}=O(1+\log\log B).
$$
Hence for a nonzero determinant,
$$
\log |E|\ge
\frac{2\sqrt2}{3}m^{3/2}
\left(\tfrac12\log m-O(1+\log\log B)\right).
$$
Since $\tfrac12\log m=(\gamma+\eta)\log B+O(1)$, this contradicts the archimedean bound for all sufficiently large $B$, uniformly in the frozen values.

Put $M=B^{\gamma+\eta}$. If fewer than $m$ points were available, they contribute $O(M^2)$ on this line. Otherwise all maximal minors vanish, giving a nonzero rational auxiliary form. Dehomogenize and substitute the fixed linear combination defining $z$. The resulting polynomial of degree $O(M)$ does not vanish identically on the original surface $Y_W$, by linear independence. Its intersection with the projective closure of $Y_W$ has geometric curve components of total ordinary degree $O(M)$ by Bézout. Every selected point is on one of them. Using the original surface here keeps the coordinates of the rival, even when the primitive-element model is singular or identifies distinct points.

## 3. Finishing the count

Restrict to $Y_W^\circ=Y_W\cap(U\setminus P)$, where $P$ denotes the image of the section. Every curve component carrying a selected point meets this open in a dense open. Components lying entirely over boundary points or the supplied section carry no selected point. Apply the companion curve argument in **curves.md** with the ordinary projective embedding, height bound $B^C$, gonality $\Gamma$ and the varying Jacobian line from Section 1. To recall the division of work, the large-degree curves cost $O_\eta(M^2B^\eta)$ by the quadratic dependence on the degree in the uniform projective-height curve bound (Binyamini–Cluckers–Kato, arXiv:2401.03982, Theorem 1). For the bounded-degree curves, the degree $e$ of their projection to $t$ matters. Vertical curves give at most one selected point each. A nonvertical multisection with $1\le e<\Gamma$ gives a point on the $e$-th symmetric power of the generic line fibre. Bounded-degree multisections of this kind vary in a finite-type parameter scheme with zero-dimensional geometric generic fibre over $W$, by geometric simplicity and nonconstant variation. Consequently their rational competitors project to one fixed thin set in the generating coordinates. The remaining bounded-degree curves contribute $O_\eta(M B^{h/\Gamma+\eta})$ by the one-coordinate determinant. These assertions, including the uniformity in $W$ and the thin-set count, are proved in the companion argument.

There are $O(B^{-h})$ times the total sample size many frozen tuples, by the table. For the common projective-height sample this counts all possible frozen integer representatives, including ones which admit no primitive completion. Summation and the thin-set estimate therefore give the proportion
$$
\ll_\eta B^{-h/2}
 + B^{-h+\eta}(M^2+M B^{h/\Gamma}).
$$
If $\gamma\ge h/4$, then $M B^{h/\Gamma}\le M^2$ by $\Gamma\ge4$. Take $3\eta<\epsilon$. If $\gamma<h/4$, additionally take $2\eta<h/4-\gamma$. Then the second term above is $O(B^{-h/2})$. This proves the stated estimate.

## 4. Integral target and integral varying coordinate

When $h=1$ the varying variable is integral, including the numerator used for common projective height. If the target is also integral one can use a triangular set of exponents. Take $N\asymp B^{\gamma+\eta}$ with $\gamma=\sqrt{L/D}$, and use
$$
i,j\ge0,\quad i+Lj\le N,\qquad 0\le \ell<D.
$$
Homogenize in the three coordinates to the common multidegree $(N,\lfloor N/L\rfloor,D-1)$. The first two denominators are $1$, so each column costs $i+Lj+O(1)$ in powers of $B$. Summing by rows of the triangle gives
$$
m=DN^2/(2L)+O(N),\qquad
m^{-1}\sum_{i,j,\ell}(i+Lj)=2N/3+O(1).
$$
Thus the coefficient of $m^{3/2}\log B$ in the archimedean upper bound is at most $\tfrac23\sqrt{2L/D}+o(1)$. The local lower bound is unchanged, with leading coefficient $\tfrac{2\sqrt2}{3}(\gamma+\eta)$. The strict gap proves the auxiliary equation of degree $O(N)$, and Section 3 applies without change. In particular for the degree-49 function the integral-target range at $h=1$ is $L<49/4$.

## References for the surface step

1. M. Mustaţă, [Zeta functions in algebraic geometry](https://public.websites.umich.edu/~mmustata/zeta_book.pdf), Theorem 6.1. This gives the uniform Lang–Weil estimate in fixed dimension and degree.
2. T. Buggenhout, R. Cluckers, P. Salberger, T. Santens and F. Vermeulen, [Serre's question on thin sets in projective space](https://arxiv.org/pdf/2506.13471), Lemmas 3.5–3.6. The determinant above adapts the multiplicity method to two independently bounded coordinates. The factors $1/2$ in the integral height budgets and the loss from two primitive denominators are included explicitly.

