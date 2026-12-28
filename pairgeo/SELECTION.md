# A minimum-height rule that uses only nine observations

This is a further deduction from SURFACE.md and the earlier geometric inputs, separate from a claim that all rational rivals disappear. It is aimed at selecting hypotheses. Heights are multiplicative with $H(0)=1$.

## 1. The original coefficient functions have degree 56

In the earlier nine-term manuscript, Sections 1 and 1.1, the first axis on the generic plane curve is $[a:b:c]$ with field $q(w)=a+2bw+cw^2$. The original first ordered pair is
$$
 A_1=2b/a,\qquad B_1=c/a.
$$
The plane curve over the field of nine observations is geometrically integral of degree 56. Neither $[0:0:1]$ nor $[0:1:0]$ belongs to this generic curve. Here is an argument that also handles any fixed centre over algebraically closed constants.

Suppose a fixed centre belonged to the generic curve. A simultaneous constant projectivity of the observations gives another generic row. The associated plane curve is transported projectively by pushing forward the first quadratic field, as follows on the dense chain locus and hence on the closure. Thus the entire inverse orbit of the fixed centre would belong to the original generic curve. There are two orbits of nonzero projective quadratic fields over algebraically closed constants, according as their two projective zeros are distinct or equal. The first orbit is open in the plane and the second is the conic of double roots. Neither can be contained in a geometrically integral plane curve of degree 56. This proves the assertion. The argument uses fixed projectivities over an infinite field, whose orbit is dense also after extension of scalars.

Projection from either indicated centre is therefore a base-point-free pencil of lines on the normalization, of degree 56 by Bézout. This proves the degree for each original coefficient, without an assumption about simple branching of either pencil. The same degree persists over the generating field. The degree is computed on the complete curve. The original functions are finite on the regular parameter open.

## 2. A gap between the supplied coefficients and every rival

Use the three samples of SURFACE.md and write $P$ for the supplied tuple. Each of its ten rational coordinates has height at most $B$. For every fixed $0<L<56h/9$ the proposed exceptional fraction is
$$
 \ll_{L,\epsilon} B^{-h/2}+B^{-h+3\sqrt{hL/56}+\epsilon}.
$$
Outside that exception, **every** regular rational rival $Q\ne P$ matching the nine observations simultaneously satisfies
$$
 H(A_1(Q))> B^L,\qquad H(B_1(Q))> B^L.
$$
Indeed each failure imposes a height cap for one of the two degree-56 observables. Take the union of the two bounds. There is no restriction on the other parameters of a rival. For $h=1$ one may take $L=6$, and for $h=2$ one may take $L=12$. These exponents leave only a small power saving. At the more conservative choice $L=1$, the second term with a small positive loss is absorbed by the first for both values of $h$.

## 3. Consequence for hypothesis selection

On nine exact observations known to be generated at depth three, select a regular rational chain by minimizing $H(A_1)$, returning all ties. Outside a fraction $O(B^{-h/2})$ of generating tuples, the unique returned chain is $P$. The statement is identical if one minimizes $H(B_1)$, the maximum of these two heights, or the maximum of the heights of the ten coordinates. For each choice the supplied score is at most $B$, and any rival beating or tying it must have one of the two indicated heights at most $B$. The algorithm itself does not use $B$ or need to know the sampling model.

This is an identification rule with a specified preference for smaller rational coefficients. The result holds in the stated sampling models and is sensitive to the chosen coordinates. On individual inputs a large true coefficient could lose to a smaller competing one. It would be incorrect to infer that an arbitrary generated row has a single rational explanation.

## 4. Finite search on the good open

1. Enumerate the primitive fractions $a/b$ with $b>0$ in shells $\max(|a|,b)=1,2,\ldots$, completing an entire shell before stopping. Fix $A_1=a/b$.
2. Compute all three rows of differences symbolically on the nine observations. The bottom row has length six. Impose the five consecutive equalities, with unknowns $B_1,A_2,B_2,A_3,B_3$. Keep all required denominators, nonzero constant and quadratic conditions by localization. Equivalently adjoin a variable $u$ and one equation $uD=1$ for the product of their cleared nonvanishing factors. Do not discard valid points by imposing a distinctness assumption that is not part of regularity.
3. Solve the resulting finite rational system exactly. Read the seeds from the leftmost entries and verify by regeneration. Return all validated chains in the first nonempty shell.

After shrinking the observation base, the smooth projective family has a finite map to the relative projective line extending $A_1$, of degree 56. Indeed the generic morphism spreads out by finite presentation and its positive-dimensional fibre locus has proper image on the base by properness. The regular explanation open also spreads. Thus at a fixed coefficient there are at most 56 geometric chains on the good open. The search does not need a precomputed plane equation. Zero-dimensional elimination may use lexicographic triangular equations and rational roots, rejecting nonrational coordinates before continuing. If the dimension check fails, report an exceptional row. For a generated good row the algorithm terminates by the height of the actual first coefficient even if the minimum is attained by a different tuple. The number of coefficient tests through height $H$ is $O(H^2)$. This is not a polynomial bound in the bit length of $H$ and gives no speed guarantee. No termination claim is made for rows without a rational explanation.
