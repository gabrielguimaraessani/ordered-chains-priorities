# Descent of a deck transformation under a moving projection

This lemma handles a possible escape of a competing lower row as the projection centre degenerates. Its proof uses the inverse transformation at a varying centre. It only requires a marked cover of the lower row variety. In particular, it does not require the row to recover its mark birationally.

## Setup

Let $K$ be an algebraically closed field of characteristic zero, $M\ge3$, and $Y$ an integral $K$-variety with rational row coordinates
$$
t=(t_0,\ldots,t_M).
$$
The coordinates may come from a generically finite marked cover $Y\dashrightarrow V\subset\mathbb A^{M+1}$. Assume that deleting the two ends gives a dominant generically finite map
$$
p_0:Y\dashrightarrow\mathbb A^{M-1},\qquad y\mapsto(t_1,\ldots,t_{M-1}).
$$
Write $y$ for the generic point and $F=K(Y)$. Shrink the target to an open over which a dense open of $Y$ is finite étale and the row coordinates are regular. One way to make this choice is to use the normalization in the finite separable extension $F/K(p_0)$, remove the branch locus, and remove the finite images of the complement of a common isomorphism open and of the row poles.

For an indeterminate $c$, let $C(c)_j=c^j$ and $D(c)_j=c^{M-j}$, with $0\le j\le M$. Use the following concrete projection with kernel $E(c)=\operatorname{span}(C(c),D(c))$:
$$
  \pi_c(w)_j=(1+c^2)w_j-c(w_{j-1}+w_{j+1}),\qquad 1\le j\le M-1.
$$
At $c=0$ this is exactly deletion of the two ends. The kernel assertion follows by substitution and the nonzero interior minor at zero. Set $p_c=\pi_c\circ t$. Its differential is invertible at the generic point, since this is true at $c=0$.

**Lemma.** Suppose there is a nonidentity rational deck transformation $\sigma_c$ of $p_c$ over $K(c)$. Then at least one of the following holds.

1. The marked map $p_0$ has a nonidentity rational deck transformation over $K$.
2. Through the generic mark there is an $F$-rational path in $Y$ on which $p_0$ moves along a nonconstant affine line in its two extreme coordinates and is fixed in the remaining coordinates.

It suffices to have a rational self-map preserving $p_c$. It is dominant because $p_c$ is dominant and the dimensions agree. The induced injection of $F(c)$ is linear over $K(c)(p_c)$, a field over which $F(c)$ is finite-dimensional, so it is an automorphism.

## Proof in the case of poles

Put $y'=\sigma_c(y)$. In $F(c)^{M+1}$ write
$$
 t(y')=t(y)+A(c) C(c)+B(c)D(c).
$$
Let $r=\max(-\operatorname{ord}_0 A,-\operatorname{ord}_0 B)$ and suppose $r>0$. Denote by $a,b$ the respective residues of $c^r A,c^r B$. They are not both zero. Introduce an independent parameter $s$ and set
$$
 c'=c+s c^r,\qquad z(c,s)=\sigma_{c'}^{-1}(y').
$$
This is a rational path over $F(c)$, regular at $s=0$ with value $y$. Indeed at $s=0$ the composition is taken at the generic point of the birational map and its inverse. Its projection is known exactly:
$$
\begin{aligned}
p_{c'}(z(c,s))_j
 &= \pi_{c'}(t(y'))_j \\
 &= p_{c'}(y)_j
    -s(1-cc')\left(c^r A(c)c^{j-1}+c^r B(c)c^{M-j-1}\right).
\end{aligned}
$$
For the second equality use $\pi_{c'}(C(c))_j=(c-c')(1-cc')c^{j-1}$ and the reversed identity. The right-hand side belongs to $F[[c]][s]$ and reduces to
$$
 (t_1,\ldots,t_{M-1})-s(a e_1+b e_{M-1}),
$$
with the interior indices numbered from $1$ to $M-1$. This is a nonconstant line, also when $r=1$.

It remains to lift this line **rationally**. Work in an affine chart of $Y$ at $y$. The family of maps $(u,z)\mapsto(u,p_u(z))$ is étale at $(0,y)$ by the invertible differential of $p_0$. Over the complete DVR $R=F[[c]]$ the prescribed target at $s=0$ has the marked lift $(c,y)$. The formal lifting property, applied successively modulo $s^n$, gives a unique lift in $R[[s]]$ through that section. Over $F((c))$ it coincides with the Taylor expansion of the displayed rational path by uniqueness. For clarity, this use of étaleness is local on the chosen chart. The reduction of the section meets its étale locus, and all of $\operatorname{Spec} R$ therefore maps into that locus.

For each affine coordinate of $z(c,s)$, write its rational function of $s$ as $P/Q$ over $F((c))$, scaling $Q$ to lie in $R[s]$ with at least one unit coefficient. Since its Taylor series lies in $R[[s]]$, multiplying that series by $Q$ shows $P\in R[s]$. Reduction modulo $c$ yields a rational function of $s$ equal to the reduced series, even if $\overline Q(0)=0$, by cancellation in $F((s))$. These reduced coordinates give a rational path on $Y$ regular at zero through $y$, with the prescribed nonconstant projected line. This proves alternative 2.

## Proof in the bounded case

If both $A,B$ are regular at zero then $t(y')$ is integral over the valuation ring in the sense that all its entries belong to $F[[c]]$. Its middle entries reduce to $p_0(y)$, which is generic. Therefore $p_0(y')$ extends over this DVR with image in the finite étale target open from the setup. The generic point $y'$ lies in the corresponding marked source open by dominance. Properness of the finite map extends this **mark** over the DVR, giving a residue $y'_0\in Y(F)$ with $p_0(y'_0)=p_0(y)$.

The assignment $y\mapsto y'_0$ is a rational self-map over $K$ preserving $p_0$, hence a deck transformation as above. If it were the identity, the two sections $(c,y')$ and $(c,y)$ would lift the same target $(c,p_c(y))$ and agree at the closed point. Étale uniqueness at $(0,y)$ implies agreement modulo $c^n$ for every $n$, hence equality over $F[[c]]$. This contradicts nonidentity of $\sigma_c$. Thus alternative 1 holds.

In the chain application the middle entries of the longer row are exactly the dimension-length observations of the lower depth after one shift. The shift is birational on the marked space. The nonconstant line in alternative 2 is therefore a special case of the excluded endpoint motions at that depth. This argument never assumes that a competing unbounded mark itself extends at $c=0$.

