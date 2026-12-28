# A direct test on the bottom differences

This internal replication concerns three different fibres modulo 1000003. The witness data were produced by the previous FLINT-based implementation, included in the earlier sequence-arithmetic archive, published as *Arithmetic Identifiability of Ordered Rational Difference Chains*, v1.0.0 ([GitHub](https://github.com/gabrielguimaraessani/sequence-arithmetic); Zenodo version DOI [10.5281/zenodo.25724338](https://doi.org/10.5281/zenodo.25724338), concept DOI [10.5281/zenodo.25724337](https://doi.org/10.5281/zenodo.25724337)). The new verifier uses Python's standard library, starts with the candidate polynomials and treats their mathematical claims as untrusted. It does not rebuild the eliminant. The upper bound still uses the separate proof and rank calculation. Code diversity is not external peer review.

Run on a little-endian Python 3.12 host with 64-bit unsigned long long:

    python -ISB residual.py

## Arithmetic and what is verified

Each monic degree-278 polynomial $G$ defines $R=\mathbb F_p[t]/G$. A Euclidean gcd with its derivative proves that it has 278 distinct geometric roots. In each record $B_1=t$ makes the resulting parameter tuples distinct. The products are integer convolutions with 64-bit digit spacing before reduction: each coefficient is at most $280(p-1)^2<2^{64}$. Polynomial remainders use reversed division, checked by subtraction and degree. Every inverse is checked by multiplication. The Frobenius matrix acts on coefficient vectors, with the same bound excluding carry. On the remaining polynomial, successively taking the gcd with $t^{p^d}-t$ extracts the product of irreducibles of degree exactly $d$, since all smaller degrees were removed.

Apply all three layers **downward** to the ten fixed observations and append the proposed eleventh observation as a separate consistency check. Check every forward denominator, every inverse denominator, the quadratic exclusions for both inputs and the output, the constant and all three seeds. A product which is a unit in this reduced algebra certifies every factor at every geometric point. All eight bottom entries equal the nonzero supplied constant. Only the first seven are used for the derivative test.

Hold the observed ten entries fixed. Let $\theta=(A_1,B_1,A_2,B_2,A_3,B_3)$. At one edge write $d=1+Ax+Bxz$ and $w=(z-x)/d$. Then
$$
 d\,\mathrm dw=\mathrm dz-\mathrm dx-w\{(A+Bz)\mathrm dx+Bx\,\mathrm dz+x\,\mathrm dA+xz\,\mathrm dB\}.
$$
Take the six consecutive differences among the seven bottom entries and their derivatives in $\theta$. A subset expansion computes the determinant without pivot choices or divisions. Its gcd with $G$ is one in all three cases. In a neighbourhood where the charts are valid, these six equations describe the fibre exactly. Seeds and the terminal constant are rationally read from the rows. Thus the points are simple, independently of the previous ten-variable forward Jacobian test. Hensel lifting and subsequent formal perturbation yield 278 characteristic-zero sheets. Frobenius permutes them with the certified cycles.

| Tenth entry | Factor degrees | Rational residue points | Sign |
|---|---|---:|---|
|29 |1,2,3,272|1|even|
|37 |1,3,13,63,198|1|odd|
|47 |2,6,11,14,61,88,96|0|odd|

These are 834 geometric points distributed over three prefixes. The upper result $299-21=278$ uses NUMRANK.md and BOUNDARY.md. The direct verifier alone is a lower certificate. With the upper result the cycle types exhaust the generic cover. For the fixed nine-entry characteristic-zero pencil the same lifting is valid: over the generic last coordinate there are at least 278 distinct regular simple lifts. The weighted rank minor and the nine distinct boundary centres with the stated open conditions also hold there by the modular chart checks of the earlier audit in the background archive.

## Group argument for the alternative rows

The lists of proper orbit sizes at most 139 must be common subset sums. For row one the possibilities are 1 through 6. For row two the surviving possibilities are 1, 3, 4. Row three has none of these sums. Thus the group is transitive. The only possible proper nontrivial block sizes are 2 and 139. The first element fixes a point, so it cannot exchange two 139-blocks. Its 272-cycle cannot fit within one such block. Its 272nd power is a single 3-cycle, which cannot preserve a partition into pairs. This proves primitivity.

For clarity, the conjugate triples of the 3-cycle form a connected hypergraph since its components would form blocks. Starting with one triple, an intersecting triple with two old vertices enlarges the alternating group by one vertex, by conjugation and taking inverses. For a triple with only one old vertex, conjugation replaces that vertex by another old one. Multiplying the original by the inverse of that conjugate first gives a triple with two old vertices. Repeat. Thus the group contains the alternating group, and the second row has odd sign. The arithmetic group is symmetric. Opposite signs at the same prime exclude a constant sign extension, giving geometric symmetry by normality. One can see this without a global integral primitive polynomial: take the determinant of the trace pairing on the function field, up to squares. At each specialization the 278 distinct simple lifts over a common unramified extension of the prime-adic field split the generic cover over the fraction field of the independent perturbations. Frobenius on that constant extension has the indicated sign. A square class from the rational constants has the same character at both points, a contradiction.

The standalone tests in replay.log are the earlier NumPy rank and integer boundary implementations, rerun in this study. The second prime in residual.log uses no external arithmetic dependency. The new descent for all depths needs none of these group computations.
