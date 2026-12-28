# A signed-edge proof of the 21 boundary conditions

The object audited here is the **ten-observation** rank argument at three layers, Sections 3–6 of *Arithmetic Identifiability of Rational Difference Chains at Depths Two and Three*. Run `python -B boundary.py` from this directory. The script only uses the Python standard library. The identities and rank upper bounds use integer polynomial arithmetic throughout. Modular arithmetic is confined to proving open conditions on the nine centres.

## The identity space

For an edge label i in {0,…,7} put

    U_i = (X + Y(x_i+x_{i+1}) + Z x_i x_{i+1})/(x_{i+1}−x_i)   (0 ≤ i ≤ 8),
    h_i = a + b(U_i+U_{i+1}) + c U_i U_{i+1},     e_i = U_{i+1}−U_i.
    [ij] = h_i e_j − h_j e_i.

For each d = 3,4 use all products of d brackets with i<j in each bracket and both index lists weakly increasing. In a block with fixed multiset of all labels, take the kernel obtained by replacing [ij] by t^i−t^j. These relations vanish on a projective orbit because the label-dependent rescaling is common within a block. The matrix rows at the second axis are the degree-four relations and the degree-three relations multiplied by a,b,c.

The script constructs each full kernel over the rationals. It appends an identity matrix to the coefficient rows of products in t and performs integer elimination from left to right. Each dependence recorded has nonzero coefficient on its newly processed word and uses only earlier words otherwise. The remaining pivot rows are independent. This gives a basis of 20 cubic and 578 quartic relations in total. Different bases over the rationals give the same span of evaluated equations.

## Collapse to signed variables

A code ijk denotes the point U_i=U_j=U_k=r of the first coefficient plane. Translate the nine entries by −r to W, replacing the second coefficients by a'=a+2br+cr², b'=b+cr and c'=c. This leaves h and e unchanged. Restrict a'=0 and write B=b', C=c'. A homogeneous edge pair (h_i,e_i) then has one of four forms up to rescaling.

| W_i | W_{i+1} | Pair |
|---|---|---|
| 0 | 0 | (0,0) |
| 0 | nonzero | (B,1) |
| nonzero | 0 | (−B,1) |
| other entries | distinct from each other | (z_i,1) |

Here z_i = [B(W_i+W_{i+1})+C W_i W_{i+1}]/(W_{i+1}−W_i) is linear in B,C. A zero homogeneous pair kills its entire block if its label occurs. All other rescalings are common to each block, so they do not change the rank. Treat the z_i as independent formal variables before substituting the linear forms. This is a stronger polynomial check and eliminates the original six entry variables. Any exceptional zero denominator of a free edge is covered by taking polynomial minors of the original matrix before specialization. A rank upper bound on the dense open extends to the closure.

The script expands differences of signed variables by multiplying sparse polynomials with integer coefficients. It checks the following conditions on the full bases.

| Centres | Condition on all relations | Rank bound on binary quartics | Dual conditions per centre |
|---|---|---|---|
| 135, 357 | B divides every form | 4 | 1 |
| 146, 247, 246 | B² divides every form | 3 | 2 |
| 147 | common cubic G₁ | 2 | 3 |
| 345 | common cubic G₂ | 2 | 3 |
| 234, 456 | zero cubics and only two surviving basis quartics | 2 | 3 |

The explicit factors are

    G₁ = B²(z₂−z₅),
    G₂ = (z₀−z₁)(B²−z₆z₇) + (z₆−z₇)(z₀z₁−B²).

For each factor G, every cubic lies in its scalar span. Every quartic lies in the span of BG and the z_i G. Membership is tested by reading coefficients of private monomials with coefficient ±1 and subtracting the resulting linear combination in full. After substitution, multiples of G by linear forms in B,C span a space of dimension at most two. The same bound applies to all cubic multiples in the graded calculation since a,b,c restrict to linear forms on a'=0. The binary quartics have dimension five. The resulting lower bound for independent evaluations is 2+6+12=20.

## One extra first derivative

At centre 246 let U₂−U₄=U₆−U₄=s in the affine first-axis chart and translate by −U₄ throughout the path. Use (a',b',c')=(0,0,1). At the centre all adjacent e_i are units. The affine edge list h_i/e_i modulo s² becomes

    (u(s),−s,s,0,0,−s,s,v(s)).

The local computation uses W s/(s−W)=−s modulo s² for a unit W, with opposite sign when the entries are exchanged. The script substitutes independent u,v and checks divisibility by s² of every relation. Hence substitution of the actual two endpoint series preserves the identity. All scalar multipliers, denominator factors and coefficient polynomials preserve this double vanishing.

The directional derivative of the full evaluation therefore annihilates the equations. It is independent of the evaluations since (U₂−U₄)c⁴ vanishes at the centre and has derivative one. One can prescribe values independently at the other finitely many first points and prescribe a first jet at this one by interpolation. For sufficiently large graded degree this applies to every quartic coefficient after dehomogenizing, then restoring powers of the chart coordinate.

The script checks finiteness, transversality and distinctness of the nine centres via cross products at the four original test rows modulo 100003 and the three alternate test rows modulo 1000003. It also checks the unit assumptions at 246. Each nonvanishing test certifies the corresponding generic open condition. The coordinates are normalized on Z=1 in the first case and X=1 in the second.

## Scope

This proves the existence of at least 21 independent boundary functionals in large degrees. True generic chains have pairwise distinct lower entries and distinct first axes by the lower recovery argument of the earlier note. Thus their evaluations are separate from the nine centres. Given the independent full and infinity rank bounds 906 and 180 in degree three, the earlier graded argument gives D₃ ≤ 1205−906−21 = 278. Equality additionally requires the certificate of 278 regular solutions. Identification of the arithmetic group additionally requires good specialization and the cycle-type calculation. No assertion about rational recovery from nine observations is used in this subtraction.
