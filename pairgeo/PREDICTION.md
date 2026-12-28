# The next observation as the bounded quantity

Write $K=\mathbb Q(x_0,\dots,x_8)$, $X/K$ for the smooth projective nine-term explanation curve, and $P$ for its generic point. Write $E=K(X)$ for the ten-parameter generating field. Let $p$ be the rational function on $X$ predicting the tenth observation $x_9$. It extends to a morphism $X\to\mathbb P^1$. With the degree calculation in the companion audit,
$$
 \deg p=[K(X):K(p)]=[\mathbb Q(T):\mathbb Q(x_0,\ldots,x_9)]=278.
$$
The first equality is the definition of map degree. The second uses the smooth model of the generic fibre of the first nine entries. Geometric integrality ensures that this map still has degree 278 after extending scalars from $K$ to $E$. No independence of different predictions is needed. Translation by a finite $p(P)$ also preserves the degree.

Use the original regular open of explanations. After restricting the base, this is a relative open of the smooth model by the argument in the nine-term study, 'What generic identification means in this problem', Section 1. The prediction morphism includes poles with projective height one. If a coordinate formula happens to be indeterminate on a proper chart of the pair space, a fixed proper closed restriction on rivals projects to a thin set by that study, Section 2, provided it is off the diagonal. This convention avoids losing legitimate nine-entry rivals at exceptional charts.

## Conditional dependencies

These are proposed deductions from the determinant and curve estimates, assuming the preceding project results on the smooth curve, gonality 49, geometric simplicity and variation, and the absence of a second regular point over $E$. The degree 278 is additionally used for the prediction rows only. Neither the rank 57 nor a conjectural height bound on all rational points enters this estimate.

For $B\ge2$ sample the actual generating tuples in the three boxes of SURFACE.md. In the first two boxes $h=1$, in the separate rational height box $h=2$. For one fixed observable $g$ let $R_g(B,L)$ be the fraction having at least one distinct regular rational explanation $Q$ with $H(g(Q))\le B^L$. For reduced fractions the multiplicative height is the maximum of numerator magnitude and positive denominator. For $D=\deg g$, $0<L<hD/9$ and every $\epsilon>0$, the proposed estimate is
$$
 R_g(B,L)\ll_{g,L,\epsilon} B^{-h/2}+B^{-h+3\sqrt{hL/D}+\epsilon}.
$$

| Observable measured on the rival | D | L for h = 1 | L for h = 2 |
|---|---:|---:|---:|
| $f(Q)-f(P)$, a degree-49 pencil | 49 | $<49/9$ | $<98/9$ |
| $p(Q)$, the tenth value predicted by $Q$ | 278 | $<278/9$ | $<556/9$ |
| $p(Q)-p(P)$, the prediction gap | 278 | $<278/9$ | $<556/9$ |

One may take a fixed finite union. In particular for $h=1$ the exception is $O(B^{-1/2})$ if **any** of the following holds for a rival:
$$
 H(f(Q)-f(P))\le B,\qquad H(p(Q))\le B^7,\qquad H(p(Q)-p(P))\le B^7.
$$
Indeed $3/\sqrt{49}<1/2$ and $3\sqrt{7/278}<1/2$, leaving a strict margin for $\epsilon$. For $h=2$ the same argument with exponents 2, 14, 14 gives $O(B^{-1})$.

## When the ninth term is the last observed term

The unknown $p(Q)$ is a value a proposed hypothesis would generate. The input has only nine observed terms. There is no restriction here on matching an externally supplied tenth value. A cap on the height of this prediction is different from a cap on coefficient heights. In particular the degree-278 bound cannot be used as a bound for a degree-49 shift.

For rational shifts only, the previous fixed-shift union bound supplied density one for $L<24h/49$. The new suggested range $L<49h/9$ multiplies that exponent by $2401/216$. The estimate is asymptotic with non-effective constants for this application. Neither a specific numerical success probability nor a sharp threshold follows. A possible competitor may have enormous height, and density zero under any one polynomial cutoff does not imply thinness without a cutoff.
