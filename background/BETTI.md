# A height inequality on marked powers

This proposed argument is independent of the good-reduction theorem of Dogra. It uses the geometric inputs from the previous study, the extra infinitesimal check below, and Tangli Ge, [Intersecting subvarieties of abelian schemes with group subschemes I](https://web.math.princeton.edu/~tg1476/articles/IntersectionI.pdf), especially Theorems 5.7, 8.3, the proof of Theorem 9.4, Corollaries 6.11 and 6.14 and the proof of Proposition 7.5. We specify the local modification to that proof.

## 1. Statement

Use the smooth proper curve family over an open S of the six-dimensional normalized row space. After shrinking, take a rational boundary section O and sections $D_1,\ldots,D_d$ representing a basis of the Mordell–Weil group tensored with the rationals. Here d is its generic rank. For a mark P put $u(P)=[P-O]$. Choose a symmetric relatively ample rigidified line bundle on the Jacobian, write $\widehat h$ for its fibrewise canonical height and fix an ample logarithmic base height $h_S\ge1$ using a projective embedding.

**Proposition.** For $1\le m\le315$ and fixed $C>0$ there are a dense open in the m-th relative power and constants $c>0$, $H_0$ such that on this open, for algebraic points over $b$ satisfying
$$
 h_S(b)\ge H_0,\qquad \widehat h(u(P_i))\le C h_S(b)\quad(1\le i\le m),
$$
the Néron–Tate Gram matrix of
$$
 (D_1(b),\ldots,D_d(b),u(P_1),\ldots,u(P_m))
$$
has least eigenvalue at least $c h_S(b)$. We normalize the pairing by $\langle v,v\rangle=\widehat h(v)$. The constants and open may depend on C and m. The proposition makes no uniform assertion as C tends to infinity.

The generic rank is unchanged on restoring the three independent projective frame variables. Indeed an abelian variety gains no points upon adjoining an independent variable, since a rational map from a projective line extends and is constant. Repeat three times. Similarly the observed-root and labelled boundary construction descends to the normalized shape chart by choosing a rational frame and transporting the labelled points. One may use any one smooth labelled centre.

## 2. A contraction and the Betti differential

In the previous period calculation the matrices $M_i$ represent the differential of the period map as symmetric bilinear forms by the Kodaira–Spencer map and duality. With $e_0$ the first basis vector of that computation, the leading six-by-six minor in the array of vectors $M_i e_0$ for $0\le i\le5$ has determinant 83944 modulo 100003. The script contraction.py recomputes the matrices, the projective symmetries and the minor. All operations lift on the same localization as the earlier certificate. Since the last three distinct labels fix a projective frame, these six derivatives give coordinates on the tangent space to S. Passing to a normalized period basis acts by congruence, up to a common scalar, and a change of base coordinates acts invertibly on the six columns. Hence on a general complex chart, with normalized period matrix $\tau$ and derivatives $\tau_i$, there is a vector $v$ such that
$$
 \tau_1 v,\ldots,\tau_6 v
$$
are independent. The dimension of the Jacobian is 321. These calculations also give maximal variation.

Fix a nonzero real row of coefficients for the sections and marks. For the moment discard marks with coefficient zero, retaining $k$ marks. View the resulting relative power as a subvariety of $J^{d+k}$ by the sections and Abel maps. It is a closed immersion over S, using the relative Abel embedding for each mark. We claim positive geometric top self-intersection for the real pullback of the chosen symmetric line bundle under this row. Real rows act through the quadratic extension of pullback in Ge. Analytically their Betti forms are computed by taking the same real linear combination of local abelian logarithms, by continuity from rational rows.

For $k>0$ write $z$ for that linear combination of local logarithms, with periods $I,\tau$. The second half of its real Betti coordinates is $b_2=(\tau-\bar\tau)^{-1}(z-\bar z)$. The complex differential matrix controlling the pulled-back positive form is
$$
 dz-(d\tau)b_2.
$$
Indeed writing $z=b_1+\tau b_2$ gives $db_1+\tau db_2$ and the positive Hermitian form on this target is the one from the polarization. For the principal polarization its matrix is proportional to $(\operatorname{Im}\tau)^{-1}$. One can fix a multiple of that polarization throughout. The k vertical columns are nonzero scalar multiples of evaluations of canonical differentials at the marks. Only the six horizontal columns depend on $b_2$.

Suppose all maximal minors vanish identically. In local holomorphic coordinates complexify the real-analytic identities by replacing the conjugate variables with independent conjugate-chart variables. This is valid by uniqueness of the power series on the real diagonal. Keep the holomorphic variables and the conjugate base fixed, initially at a general point and its conjugate. Continue one conjugate mark around arbitrary loops of the fixed conjugate curve. The logarithm changes by its nonzero coefficient times periods. The Abel map induces the full homology lattice, so the shifts include the coefficient times every integral vector from the normalized A-periods. The identities continue on the conjugate universal cover. The holomorphic columns remain unchanged apart from their indicated dependence on $b_2$. Thus $b_2$ ranges over a translate of an invertible complex linear image of the integer lattice of rank 321, Zariski dense in complex 321-space by successive univariate interpolation.

All minors therefore vanish as polynomials in $b_2$. Their degree-six parts say that the six columns $\tau_i v$ and the k vertical columns are dependent for every v. Choose v as above. Since the canonical image spans the entire space, general evaluations span k independent directions modulo this six-dimensional space whenever $k\le315$. This contradicts the polynomial identities. The nonzero top Betti volume gives positive geometric intersection by Ge, Corollary 6.14.

For $k=0$ only the sections are involved, so $d>0$. The smallest connected group up to multiplication containing the section tuple is $J^d$, using geometric simplicity, geometric endomorphism ring $\mathbb Z$ and independence of the sections modulo torsion. Any proper abelian subgroup would give a nonzero integral row killing a multiple of the tuple, by complete reducibility. The proof of Ge's Theorem 9.4 gives optimal nondegeneracy of this section image, since each nonzero simple factor has maximal variation and dimension at least six. Ge's Theorem 8.3 gives the same positivity for every nonzero real row to J, a surjective real homomorphism in his terminology.

## 3. From local positivity to one open set

Fix a unit row and its retained coordinates. There is a compact neighbourhood of this row within that coordinate space where the geometric top intersection is bounded below by a positive constant by continuity. The mixed intersections in Ge's equation (7.3) are bounded above there, again by continuity of the intersection polynomials. Therefore for every rational row a in that neighbourhood there is a dense open of the retained power on which
$$
 \widehat h(a\cdot V)\ge \alpha h_S(b)-\beta
$$
with uniform positive constants, where V is the retained tuple. To be explicit, use Ge's proof of Proposition 7.5, equations (7.3)–(7.7), with these local upper and lower bounds. If the retained power has dimension l, choose rational $\beta>0$ and $0<\alpha<c_3\beta/[l(c_1+l c_2\beta)]$ for his intersection bounds, enlarging the positive upper constants if needed. The same Siu–Yuan estimate makes the indicated difference big for each rational row and gives the displayed inequality after comparison of total and base heights. His total height may include the base height plus the nonnegative sum of canonical heights, by Corollary 6.11. Rational rows and their associated heights use division by the square of a cleared denominator. This argument uses the proof locally. The hypothesis of the global proposition on every surjection of the full marked power would in general fail when a mark is dropped.

Section heights are $O(h_S)$ by comparison of total heights and functoriality for the section maps, shrinking S if necessary. In coordinates this also follows from the Silverman–Tate height comparison in Ge §6 and height bounds for fixed rational maps. On our height-capped set we therefore have
$$
 \sqrt{\widehat h(w\cdot V_{\rm full})}\le C'\|w\|\sqrt{h_S(b)}
$$
for every real row w by the triangle and Cauchy–Schwarz inequalities. This uses the height seminorm on the real span of the finitely many specialized points. Choose a single rational approximant a in the retained coordinates so close to the original row that their distance times $C'$ is less than one quarter of $\sqrt{\alpha/2}$. Pull its open back under the projection forgetting discarded marks. At sufficiently large base height the lower bound for a is at least $\alpha h_S/2$. By the reverse triangle inequality it gives a positive lower bound proportional to $h_S$ throughout a small ball about the original row in the full coefficient space, including directions with new nonzero coefficients. Cover the full unit sphere by finitely many such balls, intersect the dense opens and take the minimum lower constant. This proves the proposition. Complex exceptional subvarieties can be replaced for rational points by proper rational closures by coefficient descent as in GOOD_REDUCTION.md.

## 4. Rational consequences and polynomial-height shifts

For two marks the low-rank pairs under the two height caps above are supported on a proper closed subset, including the finitely many rational shapes of bounded base height by Northcott. The projected exception on T is thin by the earlier uniqueness argument in GOOD_REDUCTION.md §2. This is a single thin set for each fixed cap constant, independent of the prime.

**Quantitative corollary.** Fix $L>0$. In any of the three sampling models, the proportion of generating tuples with a distinct rational regular rival, finite projection values, $H(s)\le B^L$ and $R_b(P,Q)\le d+1$ is
$$
 O_L(B^{-1/2}\log(2B)).
$$
The same holds if the competitor is a pole of f. This conclusion uses no p-adic non-density theorem.

Here are the height comparisons. Each input coordinate has logarithmic height $O(\log B)$, and so do the observed row and $f(P)$ on the fixed charts. The logarithmic height of $f(Q)$ is at most $O_L(\log B)$ by addition. An infinite target value has projective logarithmic height zero. Over a smaller observation open the relative map to the product of the observation base and the projective line is finite, by properness and generic finiteness on every fibre after shrinking. It follows that each marked point has canonical height $O_L(\log B)$. For detail, cover the target by finitely many affine charts. Coordinates on their finite inverse images satisfy monic equations with regular coefficients on the target, hence have logarithmic heights bounded linearly in the height of the row and target by the elementary root height bound. The frame change and Abel map are fixed morphisms on a finite cover by charts, and their projective coordinates have the same height bound. Use the Silverman–Tate comparison for the canonical height. Omitted base loci or a pole at P cost a proper set of generating tuples.

The base height may be taken as the logarithmic projective height of the six normalized row coordinates together with 1, increased by 1. One of these is a nonconstant rational function of T. If $h_S<(\log B)/4$, that coordinate admits $O(B^{1/2})$ rational values. Each fibre costs proportion $O(B^{-h})$ by the polynomial zero count in HEIGHT.md. Thus the small-shape exception has proportion $O(B^{-1/2})$. Else both marks satisfy the height cap with a fixed constant depending on L. The thin exception above costs $O_L(B^{-1/2}\log(2B))$ by the theorem of Cohen in Serre, Theorem 3.4.4, applied to the integer representatives as in GOOD_REDUCTION.md §3. This proves the corollary. The bound on L cannot be removed by taking a countable union.
