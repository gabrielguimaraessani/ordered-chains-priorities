# Infinitesimal audit of the nine-term input

The numerical tests below use the published rank-57 preprint v1.0.0, *The generic Mordell–Weil group of an ordered difference chain* ([GitHub](https://github.com/gabrielguimaraessani/rank-57); Zenodo version DOI [10.5281/zenodo.25727710](https://doi.org/10.5281/zenodo.25727710), concept DOI [10.5281/zenodo.25727709](https://doi.org/10.5281/zenodo.25727709)), included as `background/rank-57.zip`, and its plane-model and lifting inputs. The two calculations test different identities from the tests in that preprint. They do not reprove the characteristic-zero geometry. An alternative descent starting with the six-term cubic can dispense with the nine-term input entirely.

## 1. Endpoint variation without endomorphism or rank hypotheses

Let $X$ be the smooth projective normalization of the first-axis plane curve $F(u,v)=0$ over $K=\mathbb Q(x_0,\ldots,x_8)$. The geometric inputs needed here are in the published *Nine-term rigidity* preprint v1.0.0, *Gonality, Rigidity and Rational Points for Ordered Difference Chains* ([GitHub](https://github.com/gabrielguimaraessani/nine-term-rigidity); Zenodo version DOI [10.5281/zenodo.25724452](https://doi.org/10.5281/zenodo.25724452), concept DOI [10.5281/zenodo.25724451](https://doi.org/10.5281/zenodo.25724451)), whose archive is included under `background/` inside `background/rank-57.zip`, in particular `depth/audit/AUDIT.md`, `focus/sections/ADJOINTS.md` and `focus/othertriples/TRIPLES.md`. They give genus 321, a lifted adjoint basis, 750 simple smooth critical points of $u$ and two further simple ramification points on cusp branches. The endpoint claim is that the Kodaira–Spencer class in the direction $\partial/\partial x_i$ is nonzero for $i=0$ and $8$, keeping the other eight independent entries fixed. In fact the cup product has rank 321 in each of the nine coordinate directions.

Here are details of a check retaining the cusp terms explicitly. For adjoints $G,H$ take $\omega_G=G\,du/F_v$ and similarly for $H$. Up to a single overall sign the pairing is
$$
-\sum_{R} \dot u(R)\operatorname{Res}_R(\omega_G\omega_H/du).
$$
Indeed at a branch with $u=a+\tau^2$, the difference of the derivation lifts fixing $\tau$ and $u$ is $\dot a\,\partial_\tau/(2\tau)$ up to sign. Serre duality gives the displayed pairing. This agrees with the residue expression in D. Korotkin and V. Shramchenko, [Riemann–Hilbert problem for Hurwitz Frobenius manifolds, §3.1, (3.1)](https://arxiv.org/pdf/0909.0543#page=11). The particular basis need not have normalized periods.

At a smooth critical point use $v$ as a parameter. The term in the signed matrix is $\dot u GH/(F_uF_{vv})$. At a cusp centre $(a,b)$ write
$$
F(a+x,b+xZ)=x^3(f(Z)+x h(Z)+\cdots),\qquad
G(a+x,b+xZ)=x^2(g(Z)+O(x)).
$$
The double root $z$ of $f$ satisfies $f''(z)h(z)\ne0$. On the cusp branch, $x=\tau^2$, $Z=z+\alpha\tau+O(\tau^2)$ and $\alpha^2=-2h(z)/f''(z)$. Then $\omega_G=(2g(z)/(f''(z)\alpha)+O(\tau))\,d\tau$. Writing $g_H$ for the leading form of the other adjoint, the cusp term in the signed matrix is
$$
 \dot a\frac{g(z)g_H(z)}{f''(z)h(z)}.
$$
This expression is independent of the choice of sign of $\alpha$.

At prime 100003 the first diagonal entries in the chosen lifted basis are as follows. Entries are residues and the totals use modular addition.

|Direction|750 smooth terms|Two cusps|Total|Matrix rank|
|---|---:|---:|---:|---:|
|First observation|87600|19211|6808|321|
|Last observation|21463|23603|45066|321|

The script `variation.py` verifies equality of all nine matrices with the previous calculation freezing the cusp values by an affine infinitesimal change of $u$. It also checks the three projective symmetries and rank six of the variation. The same discriminant separation, unit adjoint pivots and critical minors as in `rank/period/NOTES.md` are used. At each cusp $f''(z)$ and $h(z)$ are units. Thus nonzero minors lift to characteristic zero under the cited geometric inputs. A nonzero single entry already proves nontrivial deformation of the curve. Extension of the constant field to the algebraic closure of the other eight variables preserves nonvanishing. This argument uses neither the endomorphism theorem nor a Mordell–Weil rank.

## 2. A test with known principal divisors

A full-rank witness alone might miss sign errors in the formula for moving divisors. For a check with prescribed cancellation take $l=v-su-\beta$ on $X$, where $s$ is constant and $\beta$ may move with the observations. At each unramified zero $R$ of $l$ on the normalization, the signed residue of $-(\delta l/l)\omega_G$ for the lift fixing $u$ is
$$
 \operatorname{ord}_R(l)\,\dot u(R)(\omega_G/du)(R).
$$
There is no contribution from the unramified pole fibre. At every smooth critical point disjoint from the line, the signed residue is
$$
 \dot u(R)G(R)/(F_{vv}(R)l(R)).
$$
At a cusp away from the line the extra term is zero since $v$ has zero first derivative in $\tau$. For a transverse line through the cusp centre, $l=\tau^2(z-s+\alpha\tau+\cdots)$. Writing $\omega_G=w(\tau)d\tau$, the term becomes
$$
 \dot a\left(w'(0)+\frac{g(z)}{f''(z)(z-s)}\right).
$$
The first summand is twice the cusp column of the rank test. The second is its nuisance column with a prescribed coefficient. At a tacnode the two branches contribute separately with multiplicity one each.

The sum of all terms must be zero. The script `lines.py` tries the two horizontal lines $v=1,2$ and a line of slope 117 through each of the 28 labelled centres. It verifies degree 56, transverse contact after removing the centre, separability of each residual intersection and every denominator. The residual intersection is differentiated by following the maximal minor along the moving line, using the derivative in the direction $(1,s)$ in the denominator. The old labelled columns are used unchanged. All 30 identities pass for all 321 adjoints and all nine observation derivatives, or 86,670 scalar equalities in the finite field. These are correlated checks of the formulas and implementation. They do not imply column independence on their own.

## 3. What the ranks can imply under specialization

The draft combines three separate steps. The regular total-space chart has trivial Picard group because the choices $q(x_0)=r(U_0)=1$ and a unit denominator for the terminal projectivity at $z_0$ identify it with an open of affine space. Its generic-fibre Picard group vanishes by taking closures of divisors before restricting. The upper bound then requires the exhaustion of the deleted points, including normalization branches. The second step tests a lower bound by infinitesimal residues. The third, integral, step uses a different orbit minor of determinant one. Full rank of a modular matrix would not prove saturation. No contradiction to these steps was found. The checks above target the second step and the variation input, without an independent replay of the entire boundary enumeration.

An unconditional improvement *relative to the draft's geometric inputs* is available for the old group of sections using F. Barroero, L. Capuano, T. Ge and F. Tropeano, [Degeneracy loci and unlikely intersections in abelian schemes](https://web.math.princeton.edu/~tg1476/articles/BCGT.pdf), preprint dated 5 October 2026, Proposition 7.5. Work over the six-dimensional space $S$ of normalized rows after shrinking. The geometric generic Jacobian is simple by the prior scalar endomorphism calculation. The variation has rank six by §1 and $321>6$. For any fixed finitely generated subgroup of old sections, the specialization is injective at **all algebraic shapes outside one proper closed set**. For the 62 generators one first extends constants to include $\sqrt5$ and any auxiliary constants required in the cited preprint. The union of finitely many conjugates suffices for descent. The parameters here are shapes, before adjoining variable marks. The same proposition applies over a generically finite dominant cover of $S$ to a fixed finite set of independent sections acquired there, since maximal variation persists.

The same preprint's Theorem 1.2 does **not** yield the corresponding unrestricted assertion for pairs with two freely moving marks. In $J^{59}$ take the 57 old sections and two Abel images. A single integral relation cuts out a flat subgroup of relative dimension $58\cdot321=18618$. To include this subgroup one needs $t\ge18619$. Through every point of the marked image, vary just the last point on the fixed curve. Its relative weakly special closure lies in a translate of the last copy of $J$, since over a fixed base point the entire abelian variety is constant. Its vertical defect is at most $321-1=320$. Thus the whole image is $t$-degenerate for the required value. Likewise the moduli map on the base with two freely adjoined marks has positive-dimensional fibres. The hypothesis of Proposition 7.5 fails on that base. No assertion about the frequency of independent rational rivals follows.

## 4. Reproduction

With the rank-57 project extracted, its pinned Python dependencies installed, and assertions enabled, run the following from the directory of this note. The first argument is the path to the folder containing `common.py` and `rank/`. The attached logs are from recomputing the defining form directly.

```bash
python -B lines.py /path/to/rank-57
python -B variation.py /path/to/rank-57
```
