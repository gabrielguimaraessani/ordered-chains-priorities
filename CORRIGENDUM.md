# Corrigendum for the uniform curve count

**Gabriel Magalhães Nunes Guimarães** · ORCID [0000-0001-6289-2233](https://orcid.org/0000-0001-6289-2233)

*Rational identification and height selection for ordered difference chains*, version 1.0.1, 29 December 2026.

This corrigendum corrects §4 of [newheight/curves.md](newheight/curves.md) in v1.0.0 (DOI [10.5281/zenodo.25728779](https://doi.org/10.5281/zenodo.25728779)). Concept DOI (all versions): [10.5281/zenodo.25728778](https://doi.org/10.5281/zenodo.25728778).

## Error in v1.0.0

Version 1.0.0 relied on a separate-coordinate reading of the plane-curve bound of Binyamini, Cluckers and Novikov. Such a reading does not justify the claimed estimate. On the irreducible conic $xy=1$, every pair of coprime positive integers $a,b\le H$ gives a distinct point $(a/b,b/a)$ whose two coordinate heights are at most $H$. There are $\asymp H^2$ such points, whereas applying a degree-quadratic bound with separate coordinate heights to this conic would give only $O(H(\log H)^\kappa)$ for some fixed $\kappa$. The projective height of $[1:a/b:b/a]$ is $\max(ab,a^2,b^2)$ and can be as large as $H^2$.

The elementary example is reproduced by running `python -B audit/height_counterexample.py` from the repository root; its output is recorded in [audit/height_counterexample.csv](audit/height_counterexample.csv).

## Corrected argument

For each remaining geometrically integral curve in the fixed affine embedding, take its ordinary projective closure. If $x_i=p_i/q_i$ are reduced fractions, multiplying $[1:x_1:\cdots:x_N]$ by $\prod_i q_i$ gives integer coordinates whose absolute values are at most $\prod_i H(x_i)$. Thus, when all coordinate heights are at most $B^C$ in a fixed dimension,

$$
H([1:x_1:\cdots:x_N])\le\prod_{i=1}^N H(x_i)\le B^{C'}.
$$

Theorem 1 of Binyamini, Cluckers and Kato, over $\mathbb Q$, bounds the number of rational points of projective height at most $H$ on an irreducible curve by $c\,\delta^2 H^{2/\delta}(\log H)^{12}$. The constant depends only on the field and the fixed ambient dimension, and is independent of the curve and its coefficients. This gives

$$
O(\delta^2 B^{2C'/\delta}(\log(2B))^{12}),
$$

where $\delta$ is the degree. Bounded ranges of the height are absorbed into the constants.

For fixed $\epsilon>0$, choose a fixed cutoff $K>4C'/\epsilon$. For every $\delta>K$, the exponent $2C'/\delta$ is less than $\epsilon/2$, and $(\log(2B))^{12}$ is absorbed by the remaining $B^{\epsilon/2}$. If the total degree of the curves is $O(M)$, then

$$
\sum_j\delta_j^2\le\left(\sum_j\delta_j\right)^2=O(M^2).
$$

Hence the curves of degree greater than $K$ contribute $O_\epsilon(M^2B^\epsilon)$. The remaining components have degree at most $K$, and Section 3 of `newheight/curves.md` applies directly at this fixed cutoff.

## Scope

The nine-term brief and its source cite the replacement theorem. The surface argument already uses ordinary projective coordinates and names the replacement theorem in this release. The minimum-height rule, prediction estimates and selection exponents depend on the resulting curve count and remain as stated. The rational-identification note has only a version and date update in this release. No optional logarithmic refinement was added.

This correction preserves the conditional scope of the proposed arguments. It does not establish unrestricted rational uniqueness, and the proofs still await independent mathematical review. The original release is preserved under the tag `v1.0.0`.

## Reference

G. Binyamini, R. Cluckers and F. Kato, [Sharp bounds for the number of rational points on algebraic curves and dimension growth, over all global fields](https://arxiv.org/abs/2401.03982), Theorem 1.
