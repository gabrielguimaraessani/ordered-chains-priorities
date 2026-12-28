# Simultaneous arithmetic control of growing sets of shifts

This note derives an unconditional density statement relative to the geometric and monodromy inputs of the preceding study. Constants may be very large. No numerical crossover or effective height bound on an arbitrary competitor is claimed.

## Statement

Take rational generating coordinates $T=(T_1,\ldots,T_n)$ on the regular open, with $n=10$ for three layers. Denote the supplied explanation by $P$. Keep the nine observations fixed when comparing $P$ with another point $Q$ of the same smooth curve $X$. Use one of the simply branched degree-49 projections $f$ of the preceding study. For finite projection values put

$$
s=f(Q)-f(P).
$$

For a fraction $a/b$ in lowest terms with $b>0$, let $H(a/b)=\max(|a|,b)$. For $B\ge2$ use one of these sampling spaces and count distinct generating tuples.

| Input model | Total order | $h$ |
|---|---:|---:|
| Integers with $|T_i|\le B$ | $B^n$ | 1 |
| Rationals of common projective height $H([1:T_1:\ldots:T_n])\le B$ | $B^{n+1}$ | 1 |
| Rationals with $H(T_i)\le B$ separately for every $i$ | $B^{2n}$ | 2 |

The table follows by primitive lattice counting. Removing any fixed proper algebraic subset costs a proportion $O(B^{-h})$. For the third model one applies the polynomial zero bound directly to the set of distinct fractions of size comparable with $B^2$ in each coordinate. For the middle model use the primitive homogeneous coordinates.

**Theorem.** For $1\le Y\le B$, the proportion of tuples admitting a distinct rational $Q$ with finite projection values and $H(s)\le Y$ satisfies

$$
\boxed{\quad \ll B^{-47h/48}+Y^2 B^{-48h/49}.\quad}
$$

The implied constant depends only on the fixed algebraic family and the chosen charts. In fact outside a set of this same size all the degree-49 fibres for $0<H(s)\le Y$, $s\ne0$, and the residual degree-48 fibre at zero are individually étale and their permutation groups contain the respective alternating groups. This assertion about nonzero shifts prescribes every rational value of bounded height in advance. It does not assert independence of the specialized groups.

Consequently one obtains simultaneous density-one exclusion for $Y=o(B^{24h/49})$. For $Y=B^{24h/49-\epsilon}$ the second term is $B^{-2\epsilon}$. For example, in the third sampling space the excluded proportion for $Y=B^{19/20}$ is $O(B^{-29/490})$. If only **integer** shifts $|s|\le Y$ are tested, replace $Y^2$ by $Y$, allowing $Y$ up to any fixed power of $B$ with the constant also depending on this power.

The exponent 49 here comes from the degree of a cover, not the degree of the equations in the parameters. The conclusion depends on the height convention. It does not prove thinness, or density zero for competitors with unrestricted shift.

### Infinity and the choice of projection

If the projection is already fixed, the statement above is for finite values. The locus $f(P)=\infty$ costs a proper subset. To include competitors with $f(Q)=\infty$ as well, one can choose the target coordinate once as follows. Normalize the first three observations projectively and let $f_0$ be a projection over the field of the six normalized row parameters. The given observations recover from these parameters and three independent original frame coordinates, for example $x_0,x_1,x_2$. By projective transport the generic generating field equals the normalized curve field with these three independent variables adjoined. Use

$$
f=1/(f_0-x_0).
$$

Infinity is unbranched. The equation $f(Q)=\infty$ becomes $f_0(Q)=x_0$ with an independent target variable. Its geometric group over the generating coordinates is $S_{49}$, since the original cover has this geometric group and extending its constant field to include the independent supplied point and other two frame coordinates leaves it unchanged. The fixed-cover estimate proved below absorbs these competitors. All statements about shift height then refer to this particular coordinate. The choice does not bound the height of the shift in terms of the input.

## 1. A line carrying the full geometric group

Take $s$ first as a transcendental variable. The geometric group after adjoining $s$ to the constants, over $\overline{\mathbb Q(s)}(T)$, is $S_{49}$. This follows from the nonconstant target theorem of the preceding study, or from its independence proof applied after extending the constants of the generic curve. The same is true for each fixed nonzero rational shift individually. At zero use the residual $S_{48}$ cover. Write $d=49$ or $48$ accordingly.

Let $k$ be the algebraic closure of the constant field in this description. A discriminant for the degree-$d$ permutation representation is nonsquare in $k(T)$ since its sign character is nontrivial. Some irreducible factor with odd valuation depends on a coordinate $t=T_i$. After passing to $\overline{k(T_j:j\ne i)}(t)$ the discriminant is still nonsquare. Indeed distinct irreducibles depending on $t$ are coprime over the fraction field by Gauss's lemma, and the chosen polynomial is separable in $t$ in characteristic zero. The resulting geometric Galois subgroup is normal in $S_d$ and contains an odd permutation. For $d\ge5$ it must be all of $S_d$. Thus we can vary just one original coordinate. No change mixing independently bounded fractions is needed.

For rational-root exclusion it suffices to work with the sheet cover itself. For the stronger group statement use the finitely many intermediate covers of the splitting cover given by subgroups $J<S_d$ not containing $A_d$. Each has degree $D=[S_d:J]\ge d$. Indeed a smaller coset action would kill the simple alternating group by comparing orders. Their restrictions to the chosen geometric line are irreducible, since the group on that line is all of $S_d$. Over the open of étale specialization a group contained in a conjugate of $J$ fixes a coset, giving a rational point in that intermediate cover. All arguments concern a fixed finite set of covers for each family. No claim is made that the constants are small.

## 2. Polynomial preparation and exceptional sets

Choose a primitive element for a cover under consideration and a defining polynomial $F(t,z)$ over the field of the remaining parameters, clearing denominators and removing content in $t$. It has $z$-degree $D$, and is absolutely irreducible as a plane polynomial over that parameter field by Section 1. Over a suitable nonempty open of the base a rational point of the cover gives a rational solution of $F(t,z)=0$. Indeed the rational function defining the primitive element is regular on an open of the cover. After restricting to a finite étale model one can remove the closed image of its complement. Include in the removed set the branch loci, leading coefficient failures, and along the original family all failures of the charts. For zero use the residual off the diagonal. This operation leaves a finite collection of fixed nonzero base polynomials to track.

In the common-denominator model write $T_j=a_j/b$ and use the integer variable $a_i$ in place of $t$. Freeze $b$ as well as $a_j$ for $j\ne i$. This is a linear change of the variable over the enlarged parameter field, preserving the geometric line argument. In the independent-fraction model clear the denominators of the other coordinates only. Write a rational shift as a primitive pair $(u,v)$ with $s=u/v$. All coefficients after clearing the frozen parameters are polynomials over the integers, of bounded degree and of size $B^{O(1)}$ in the stated ranges.

There is a nonzero polynomial in the frozen variables whose nonvanishing ensures that the specialization of $F$ preserves its bidegree and is absolutely irreducible, and whose being a unit modulo $p$ ensures the same conclusion in reduction. To see this, bihomogenize in $(t,z)$ to that bidegree. Over an integral base, decomposable bihomogeneous forms of each possible nontrivial bidegree splitting form the closed image of a product of projective coefficient spaces by multiplication. Take their finite union. The generic coefficient point lies outside this closed set. Pull back a polynomial that vanishes on the closed set and is nonzero at the generic point, including an integer factor for any excluded residue characteristics. Include also nonzero coefficients ensuring full bidegree. Write the resulting polynomial as $\Delta$.

In the intrinsic frozen coordinates, before substituting the primitive pairs, $\Delta$ is a polynomial after clearing denominators. One may first obtain the certificate there and then include all denominators in the integral version. For the common-denominator substitution include $b$ so that the linear change in $t$ remains invertible modulo good primes. Thus the exceptional sets are controlled by polynomials in the original frozen coordinates, or their homogeneous integer versions in the common-denominator case.

Except at finitely many rational shifts, these base polynomials and the certificate are nonzero polynomials in the tuple variables at the chosen shift. Indeed some nonzero coefficient in those variables is a nonzero rational function of $s$. At each of the finitely many exceptional nonzero shifts redo the preparation for that single fixed cover using its own coordinate from Section 1. One may work directly with the original specialization family there. Full geometric group is known for each such shift. This only changes the implied constant.

For each shift, the excised base tuples cost a proportion $O(B^{-h})$ by the polynomial zero bound. Frozen specializations with $\Delta=0$ cost the same proportion, even after allowing every possible value of the varying coordinate. In the independent-fraction model apply the zero bound to the actual frozen fractions, not their separate numerators and denominators. This distinction gives a saving $B^{-2}$ there. In every model this error fits the desired estimate.

## 3. Counting rational points on one projected curve

Here we give the determinant estimate used below, including the dependence on bad primes. This is a form of the global determinant method. See Buggenhout, Cluckers, Salberger, Santens and Vermeulen [1], especially Sections 3.1 and 3.2, for related determinant and multiplicity estimates. We include a direct argument because we need a varying cover and a bound on just one coordinate.

For fixed frozen data with $\Delta\ne0$, set

$$
W(\Delta)=\exp\left(\sum_{p\mid\Delta}\frac{\log p}{p}\right).
$$

We claim that the number of distinct allowed $t$ for which $F(t,z)=0$ has a rational solution is

$$
\ll B^{h/D} W(\Delta).
$$

Select one solution for each such $t$. Its second coordinate has height at most $B^{C}$ for a fixed $C$. Indeed substituting $t$ and clearing denominators gives a nonzero integer polynomial of coefficient size $B^{O(1)}$, to which the rational-root test applies after removing a possible factor of $z$. It cannot vanish identically in $z$ because $F$ is irreducible and has positive $z$-degree.

Take $m=D(N+1)$ and the $m$ monomials of bidegree $(N,D-1)$ in primitive homogeneous coordinates of $t,z$. For an integral $t$ the coordinates are $(t,1)$. In a determinant $L$ on $m$ selected points, the $t$-part of column $(i,j)$ is bounded by $B^i$ in the integral case and by $B^N$ in the rational case. The $z$-part is at most $B^{C(D-1)}$. Thus, for nonzero $L$,

$$
\log |L|\le \frac{h m^2}{2D}\log B+O(m\log B+m\log m).
$$

### The lower bound at all good primes

Let $p\nmid\Delta$. Group rows by their reduction $R$ in $\mathbb P^1\times\mathbb P^1$. Write $a_R$ for the number of rows in the class and $\mu_R$ for the multiplicity of the reduced curve there. The sum of multiplicities over rational residue points satisfies

$$
\sum_R\mu_R\le p+C_1\sqrt p.
$$

Indeed the Lang–Weil bound [2] applies with uniformly bounded degree in the Segre embedding. The number of singularities is bounded in terms of the bidegree, by applying the plane Bézout bound in each chart with a nonzero partial derivative. Multiplicities are bounded as well.

For clarity, in the class $R$ choose an affine chart and translate the centre to a lift of $R$. Write $x,y$ for the local coordinates. Normalizing the homogeneous rows divides only by units. Let $G$ be the local equation. For each $r\ge1$ the evaluation of polynomials at the points of the class modulo $p^r$ factors through

$$
\mathbb Z_p[x,y]/(G,(x,y)^r).
$$

This is a finite module generated by at most $\mu_R r$ elements. Indeed after reducing modulo $p$ and truncating at total degree $r$, the multiples of the equation by the monomials of degree below $r-\mu_R$ are linearly independent by their lowest-degree terms. Subtracting this count from the triangular number of monomials gives the bound, also when $r\le\mu_R$. Apply Nakayama's lemma. Consequently at most $\mu_R r$ invariant factors of any square row-block minor have valuation below $r$. For this last inference one uses that a submodule of a finite abelian $p$-group needs no more generators than the group, as follows by counting its $p$-torsion. Thus each full row-block minor has valuation at least

$$
\sum_{r\ge1}\max(0,a_R-\mu_Rr)\ge\frac{a_R^2}{2\mu_R}-\frac{a_R}{2}.
$$

Laplace expansion along the row blocks and Cauchy–Schwarz give

$$
v_p(L)\ge\frac{m^2}{2(p+C_1\sqrt p)}-\frac m2.
$$

Sum over good primes at most $m$. The elementary estimates $\sum_{p\le m}\log p=O(m)$ and $\sum_{p\le m}(\log p)/p\ge\log m-O(1)$ suffice. The former follows by the central binomial coefficient and dyadic summation. The latter follows from $\log(m!)\le m\sum_{p\le m}\log p/(p-1)$ and Stirling's estimate. The series $\sum_p (\log p)/p^{3/2}$ converges. We obtain

$$
\log |L|\ge\frac{m^2}{2}\big(\log m-\log W(\Delta)-O(1)\big).
$$

Take the least multiple $m$ of $D$ above $C_2 B^{h/D}W(\Delta)$ with $C_2$ sufficiently large. The upper and lower bounds are incompatible, since $(\log B+\log m)/m$ is bounded uniformly in this range. Every such determinant vanishes. If there were fewer than $m$ points the estimate already holds. Otherwise the evaluation matrix has a nonzero kernel vector, hence an auxiliary equation of bidegree $(N,D-1)$. It cannot contain the irreducible curve, whose second degree is $D$. Bézout bounds the intersection by $O(m)$ points. This proves the claim.

## 4. Averaging the bad primes

Here is an elementary averaging argument. For a fixed nonzero integer polynomial $R(w)$ and a box of integer arguments of side lengths comparable with $B^{\theta_j}$, all $\theta_j$ between two fixed positive constants, one has

$$
\sum_{w,\ R(w)\ne0} W(R(w))\ll \#\{w\}.
$$

The polynomial values have size at most $B^{O(1)}$. The primes larger than $L=c\log B$ contribute only a bounded factor to $W$, since their logarithmic contribution is at most $\log |R(w)|/L$. Take $c>0$ small enough that the product of primes up to $L$ is at most the smallest side length, by the prime sum bound above. The average of the remaining nonnegative weight is bounded by a fixed multiple of its average on the full residue box modulo that product. By the Chinese remainder theorem the latter is

$$
\prod_{p\le L}\left(1+(p^{1/p}-1)\frac{\#\{w\bmod p:R(w)=0\}}{p^{\dim w}}\right).
$$

Except for finitely many primes the fraction is $O(1/p)$ by the polynomial zero bound. This product is bounded because $\sum_p(\log p)/p^2$ converges. One can first enlarge the sets of primitive pairs to the entire boxes for this upper bound. Their cardinalities differ by bounded factors.

Apply the average to $\Delta$ in the frozen integer arguments and the shift pairs. If $Y\ge B^{1/10000}$ all side lengths meet the stated conditions. In the nonzero shift family, the number of frozen data per shift is comparable to the total input size divided by $B^h$. The estimate from Section 3 averaged over the at most $O(Y^2)$ shifts therefore gives a proportion $O(Y^2 B^{-48h/49})$. For a fixed exceptional shift use the same proof without the shift variables. For zero use $D\ge48$ instead of $D\ge49$, giving $O(B^{-47h/48})$.

For $Y<B^{1/10000}$ enlarge the shift range to this cutoff. The second term at the cutoff is absorbed by the zero-shift term since $48/49-47/48=1/2352>2/10000$. This proves the stated bound for all $Y$. The integer-shift variant has one shift coordinate in the averaging step and the same argument applies.

## Consequences and scope

For any $\eta>0$ the rational shifts of height at most $B^{24h/49-\eta}$ are excluded outside a set of relative size $O(B^{-47h/48}+B^{-2\eta})$, when the shift cutoff is at least one. With the same method, replacing the alternating-group containment conclusion by full symmetric groups costs a weaker exponent. Include the sign cover of degree two, which is geometrically irreducible on the same coordinate line. The proportion then is $O((1+Y^2) B^{-h/2})$. This controls the individual groups. A union bound over different shifts does not by itself give their independence.

Neither bound rules out a rational competitor at larger height. Nor can a density estimate, even a strong one, be substituted for thinness. For example a countable union of singleton subsets may exhaust all rational tuples. Achieving unrestricted uniqueness would require new information on shifts of arbitrary height or an argument avoiding the height cutoff.

## Sources and method

1. T. Buggenhout, R. Cluckers, P. Salberger, T. Santens and F. Vermeulen, [Serre's question on thin sets in projective space](https://arxiv.org/pdf/2506.13471), especially Lemmas 3.5–3.6 and Proposition 3.9. The use of global determinants and multiplicity weights follows this general method. Their Theorem 1.1 for a fixed projective cover has a constant depending on that cover, so summing it without a uniformity argument would not give the assertion here.
2. M. Mustaţă, [Zeta functions in algebraic geometry](https://public.websites.umich.edu/~mmustata/zeta_book.pdf), Theorem 6.1, Lang–Weil uniformly in bounded ambient dimension and degree.
3. M. Paredes and R. Sasyk, [Effective Hilbert's Irreducibility Theorem for Global Fields](https://arxiv.org/pdf/2202.10420), Theorem 1.2, for comparison. It gives a direct alternative with a logarithmic factor for one varying integral coordinate after conversion to a monic equation. The argument above treats independently bounded rational coordinates too.
