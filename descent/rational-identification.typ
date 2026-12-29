#set document(author: "Gabriel Magalhães Nunes Guimarães", title:"Rational identification of ordered difference chains at every depth",date:datetime(year:2026,month:12,day:29))
#let navy = rgb("#152f46")
#let teal = rgb("#006d66")
#let grey = rgb("#446274")
#let pale = rgb("#eef7f6")
#let light = rgb("#cbdcdd")
#let sans = "DejaVu Sans"
#let sf(body, sz: 9pt, col: teal) = text(body, font:sans, size:sz, fill:col)
#let top(title, subtitle) = {
  heading(level:1,title)
  block(above:5pt,below:13pt,width:100%,sf(subtitle,sz:10.3pt,col:grey))
}
#let claim(tag,body) = block(width:100%,inset:10pt,above:9pt,below:10pt,fill:pale,stroke:(left:2pt+teal))[
  #sf(upper(tag),sz:8.5pt) #v(1pt)
  #body
]
#let sub(body) = heading(level:2,body)
#let caption(body) = block(width:100%,above:4pt,below:8pt)[#sf(body,sz:8.6pt,col:grey)]
#set page(paper:"a4",margin:(top:21mm,bottom:21mm,left:21mm,right:21mm),
  header:context [#sf([ORDERED DIFFERENCES   /   RATIONAL IDENTIFICATION],sz:8pt) #h(1fr) #sf([PREPRINT],sz:8pt,col:grey)
  #v(-3pt)
  #line(length:100%,stroke:.5pt+light)],
  footer:context [#line(length:100%,stroke:.5pt+light)
   #v(-3pt)
   #sf([29 DECEMBER 2026   /   VERSION 1.0.1],sz:8pt,col:grey)#h(1fr)#sf([#counter(page).display("1")  /  #counter(page).final().at(0)],sz:8pt)])
#set text(font:"Libertinus Serif",size:11.6pt,fill:navy,lang:"en")
#set par(justify:true,leading:.66em,spacing:.8em)
#show heading.where(level:1): it => block(above:0pt,below:6pt)[#text(it.body,size:21.3pt,weight:"semibold")]
#show heading.where(level:2): it => block(above:12pt,below:6pt)[#text(it.body,size:13.6pt,weight:"semibold",fill:teal)]
#show math.equation.where(block:true): set block(above:7.6pt,below:7.6pt)
#show link: set text(fill:teal)
#let br=pagebreak
#let matab(..cells) = table(columns:(.9fr,1.3fr,1.35fr,1.3fr),align:(center,center,center,center),stroke:none,fill:(x,y)=>if y==0 {navy} else if calc.odd(y) {pale}, inset:6pt, ..cells)
#let th(body)=sf(body,sz:8.5pt,col:white)
#let tab(cols,..cells)=table(columns:cols,align:(x,y)=>if x==0{left}else{center},stroke:none,fill:(x,y)=>if y==0 {navy} else if calc.odd(y) {pale},inset:5pt,..cells)
#show heading.where(level:3): it => block(above:8pt,below:4pt)[#text(it.body,size:12.1pt,weight:"semibold",fill:grey)]
#set table(stroke:none,fill:(x,y)=>if y==0 {pale} else if calc.odd(y) {rgb("#f4f6f6")})
#show table: set text(size:10pt)
#set math.equation(numbering:none)
#show math.equation.where(block:true): set text(size:11pt)
#show figure.where(kind:table): set figure(supplement:none)
#text(size:22pt,weight:"semibold")[Rational identification of ordered#linebreak()difference chains at every depth]
#v(2pt)
#sf([Proposed theorem and proof   /   Independent mathematical review pending],sz:9.5pt)
#v(6pt)
#text(size:12pt,weight:"semibold")[Gabriel Magalhães Nunes Guimarães] #h(1fr) #sf([#link("https://orcid.org/0000-0001-6289-2233")[ORCID 0000-0001-6289-2233]   ·   Version 1.0.1],sz:9pt)
#v(8pt)

We propose a proof that $3 k + 1$ observations suffice for rational identification outside a thin set of generating tuples. The key is to exclude rational motions of the two endpoints through a generic chain. Variation of a six-term elliptic curve starts the induction. Two successive degenerations then control possible poles of a competing explanation. We use the first-axis description of \[1\]. Section 8 gives the variant with marked lower tuples. The argument is independent of the degree-278 computation and of high-genus Jacobian ranks.

== 1. Statement and geometry
Start with a row. At each of $k$ levels apply $ T_(A , B) (x , z) = (z - x) \/ (1 + A x + B x z) $ to adjacent pairs, with an ordered coefficient pair specific to that level. The last output is a nonzero constant. The $k$ starting entries, $2 k$ coefficients and constant form a rational parameter space $T_k$ of dimension $d_k = 3 k + 1$. Generate entries by the simultaneous triangular updates $x^(+) = (x + y + A x y) \/ (1 - B x y)$ with $y$ from the next row. Work on the open where all expressions used exist and the prescribed quadratic fields do not vanish at the evaluated arguments and outputs. Right shift is birational by solving from the bottom up. Let $p_k$ denote the $d_k$-entry observation map.

#strong[Proposed theorem.] In characteristic zero $p_k$ has trivial geometric deck group at every positive depth. Equivalently, after passing to complex constants, $ "Aut"_(bb(C) (p_k)) bb(C) (T_k) = 1 . $ Over a number field, outside a thin subset of the generating tuples, the only regular explanation over that field at this fixed depth is the supplied one. This is a sufficiency statement. At depths at least three it does not decide whether one can use fewer observations.

Use complex constants throughout the geometric proof. A property at a generic point below is required also after adjoining auxiliary parameters. For assertions about existence of a rational curve with bounded degrees in finitely many coordinates, a witness over a larger field specializes to one over the algebraic closure of the original field, by retaining nonzero denominators and the required nonconstant coefficient. Alternatively all curve and deck arguments can be made over universal algebraically closed extensions.

We recall the ingredients from \[1, §§1–3,8\]. Write $V_(j , r)$ for the closure of the rows of length $r$ at depth $j$. It is irreducible and invariant under common projectivities. At $r = d_j$ the map is dominant and generically finite. At $r gt.eq d_j + 1$ the row determines the chain birationally. In particular at $m = d_(k - 1) + 2 = d_k - 1$, write $V = V_(k - 1 , m)$ and $M = m - 1$. Deleting both ends of $V$ gives precisely the generically finite map of depth $k - 1$, up to shift, so it is étale at a generic point. We write $t = (t_0 , dots.h , t_M)$ for that point.

The first axis is the projective quadratic field $q (w) partial_w$ with $q = a + b w + d w^2$. Its polarized coordinate $ r_q (x , y) = frac(a + b (x + y) \/ 2 + d x y, y - x) $ is invariant on transporting the field by any simultaneous projectivity, with common scaling if the field is rescaled. In the original chart it equals $1 \/ T_(A , B) + A \/ 2$ for $q = 1 + A w + B w^2$. Thus the incidence of the observed row and first axis is birational to $T_k$ at length $d_k$, by lower recovery. In the projective chart $b = 1$ the equivalent lower coordinate

$ R_q (x , y) = frac(2 r_q + 1, 2 r_q - 1) = frac(y + a + d x y, x + a + d x y) quad "(1)" $

is the ordinary ratio when $q = w$. The row of these $R_q$ belongs to $V$. This construction involves no ordering of roots. When $q = w$ we use observations $x_0 = 1$, $x_(j + 1) = x_j (c + epsilon.alt t_j)$, with independent $c , epsilon.alt$. Applying an independent generic projectivity $H$ makes this a generic marked incidence: any generic axis has two distinct roots, which along with the first value can be sent to $0 , oo , 1$, and a generic lower row stays generic under common affine transformation. All deck operations or endpoint paths at this marked point are understood in the original generic frame $H$, then transported back by the same fixed $H^(- 1)$. In particular there is no need to evaluate a rational map on an exceptional normal-form locus.

== 2. Two elementary specialization tools
#strong[Rational Taylor reduction.] Over a discrete valuation ring $R$ with fraction field $F$ and residue field $K$, let $u in F (s)$ have Taylor expansion in $R [[s]]$ at zero. Its coefficientwise reduction is in $K (s) ∩ K [[s]]$. Write $u = P \/ Q$, choosing $Q$ integral with a unit coefficient. The identity $P = Q u$ puts $P$ in $R [s]$. Reduce and cancel any common initial power of $s$. In applications the expansion is integral because a map given by regular equations has invertible Jacobian at the marked reduction. The formal implicit function theorem, or coefficient recursion at each order, gives a unique lift with integral coefficients. Any rational lift through the same point over $F$ has this expansion.

#strong[Endpoint graph reduction.] Near a marked section over a DVR \(we may take a power series ring), suppose a separated finite-type chart maps étale to an open of a two-coordinate plane with coordinates $A , B$ at the closed mark over $(0 , 0)$. The same argument applies to the base change of an étale chart by a two-parameter family of targets. Suppose over the generic field there is a rational curve through the mark lifting a motion in which each coordinate is fractional linear or constant in one parameter and at least one varies. Its image near zero is

$ alpha A + beta B + delta A B = 0 , quad "(2)" $

including coordinate lines. The lift is birational to its image since one coordinate has degree one. Choose primitive integral coefficients in \(2). Its special equation is nonzero, reduced and has only components of the same kind through zero. A component away from zero can be ignored.

Here is why an attained component through the mark still has a rational lift. Take the reduced Zariski closure of the generic graph in the chart. It contains the marked section. A special component through the closed mark has dimension one by the dimension formula over the DVR and the principal ideal theorem. It maps dominantly to a component of \(2) by local quasi-finiteness. At the latter generic point the total plane family \(2) has a DVR as local ring: it is integral by primitivity and the special fibre is generically reduced Cartier, so its local maximal ideal is generated by the uniformizer. The local ring of the lifting component at its generic point in the total graph dominates this DVR in the #emph[same] fraction field by generic birationality. A dominating subring of that field containing a DVR equals it, since the inverse of any exterior element belongs to its maximal ideal. The residue fields coincide. The target component is smooth at zero. Applying the same local-ring argument to its DVR at zero and the local ring of the reduced component above the mark shows that the rational lift is regular there. This handles degenerations to two lines and poles approaching the marked parameter.

== 3. Endpoint rigidity and the elliptic base
Let $N_j$ say that through a generic point of $T_j$ there is #strong[no] rational path along which the middle $d_j - 2$ observations are fixed and each of the two endpoints is constant or fractional linear in the path parameter, with at least one moving. The path only has to exist generically and be regular at the mark. This restricted assertion does not exclude all rational curves on a surface.

#strong[Base $N_2$.] For six entries let $n_i = x_(i + 1) - x_i$, $h_i = 1 + A x_i + B x_i x_(i + 1)$, $L_(i j) = n_i h_j - n_j h_i$. The first differences must be an orbit of one projectivity. Equality of the two shifted cross ratios gives $ L_02 L_14 L_23 - L_24 L_03 L_12 = 0 . $ On the distinct open the first three transitions recover the projectivity and the fourth follows. Thus the generic six-entry fibre is birational to the plane cubic. Project from $L_12 = L_23 = 0$, writing $(A , B) = (A_(\*) , B_(\*)) + (u , t u)$, divide by $u$ and take the quadratic discriminant in $u$. The squarefree quartics below certify genus one \(the quadratic gives a double cover with four branch points). A plane cubic with a component of geometric genus one is itself smooth and irreducible. The regular open is nonempty by the seven-term certificate. For the primitive quartic coefficients $(a , b , c , d , e)$ in descending order put $ I = 12 a e - 3 b d + c^2 , quad J = 72 a c e + 9 b c d - 27 a d^2 - 27 b^2 e - 2 c^3 , $ 
$ j = 6912 I^3 \/ (4 I^3 - J^2) . $ See \[2, §2\]. Exact values are reproduced in elliptic.py.

#figure(
align(center)[#table(
  columns: 3,
  align: (col, row) => (auto,auto,right,).at(col),
  inset: 6pt,
  [Row], [Quartic coefficients], [j modulo 101],
  [0,1,3,6,11,15],
  [3103353,125388,9558,5004,281],
  [3],
  [−1,1,3,6,11,15],
  [27247833,−2376540,216270,5652,2209],
  [52],
  [0,1,3,6,11,16],
  [306766116,11515284,769581,315774,15361],
  [41],
)]
)

Thus the smooth six-term curve varies in moduli on varying either extreme alone. These are comparisons of rational expressions defined at the displayed rows, not assertions inferred from sample frequencies.

Suppose the left endpoint moves in a seven-term path. Keep the five entries following it fixed and use the moving endpoint $z$ as parameter, possible because its degree is one. The path gives a point on the generic six-term elliptic curve $E_z$ over a constant extension of the field of these five entries adjoined $z$. This section must vary with the extra constants. Indeed, evaluation at the marked $z_0$ gives a point generic on $E_(z_0)$ over the five entries and $z_0$, since the seventh observed value is independent and is rationally predicted from the six-term chain. A point algebraic over the field of the five entries and the indeterminate $z$ could not do this, by specializing its polynomial relations at the transcendental $z_0$.

Spread the finitely many constants out over a variety $B$ over the algebraic closure of the five-entry field. We obtain a dominant rational map $B_(K (z)) arrow.r.dashed E_z$, where $K$ denotes this algebraically closed constant field. A fixed curve in $B$ suffices: take a smooth point and direction where a target function has nonzero derivative on a good constant slice of $z$, cut by hyperplanes in an affine embedding leaving that direction, then complete and normalize. Hence one fixed smooth curve maps nontrivially to $E_z$ for all $z$ in an open. The data descend to a finitely generated field of characteristic zero which embeds into the complex numbers. A fixed compact Riemann surface can dominate only countably many isomorphism classes of elliptic curves. In fact each nonconstant map induces a surjection of its Jacobian onto the target. The connected kernel is determined by a rational subspace of the integral homology tensored with the rationals. There are countably many such subspaces, and each elliptic quotient has only countably many finite subgroups. This contradicts the nonconstant $j$. If the right endpoint moves use the last six entries, reversing the role of the two computations. The shift is birational, so the same genericity holds.

#strong[Base deck group.] The seven-term map has degree seven. The two consecutive cubics have two forced triple coincidences and at most seven residual intersections. The exact specialization in seven\_real.py has nine simple intersections, two forced and seven regular. The nonvanishings persist by étaleness. A nontrivial deck group would have order seven by the tower law and Artin’s fixed field theorem. Fix six generic observations and extend their field to an algebraic closure. The seventh is a degree-seven function on the smooth elliptic curve. A cyclic quotient of degree seven to the projective line must ramify by Riemann–Hurwitz. A nonidentity element of order seven would fix a point, impossible after taking that point as origin by \[3, III.10.1\]. This proves the geometric assertion in depth two.

== 4. The scaled chart and induction for endpoint paths
At general $c eq.not 0 , 1$ put $C_j (c) = c^j$, $D_j (c) = c^(M - j)$ and $E (c) = ⟨ C , D ⟩$. We also use $C , D$ at $c = 0$, where they become the two outer coordinate vectors. Let $pi_c$ project to middle coordinates after subtracting the unique combination of $C , D$ that kills the two outer entries. This is defined at zero since the determinant is $1 - c^(2 M)$. In particular $pi_0$ is deletion and

$ pi_c (e_0) \/ (- c) arrow.r overline(e)_1 , quad pi_c (e_M) \/ (- c) arrow.r overline(e)_(M - 1) . quad "(3)" $

The bars denote coordinates of the middle row. The map $pi_c \|_V$ is dominant and étale at $t$ for generic $c$, since this is true at zero.

Set $R_j = c + epsilon.alt t_j$ and $ a = epsilon.alt u c^M \/ (c - 1) , quad d = epsilon.alt v \/ [c (c - 1)] . $ Starting with $x_0 = 1$, set $ x_(j + 1) = frac(R_j (a + x_j) - a, 1 + d x_j (1 - R_j)) , quad z_j = (x_(j + 1) \/ x_j - c) \/ epsilon.alt . $ The rational map $Phi_(epsilon.alt , c) : (t , u , v) arrow.r.bar z$ has removable singularity at $epsilon.alt = 0$, because $ z_j = t_j + frac((R_j - 1) (a \/ x_j + R_j d x_j), epsilon.alt (1 + d x_j (1 - R_j))) . $ Its special value is $t + u D + v C$. The differential in $(t , u , v)$ is invertible at $(t , 0 , 0)$ by the preceding projection property. This proves the required local étaleness, with the deformation parameter retained. Conversely a rationally marked path through $q = w$ over the generic field gives rational $u , v$ from the axis coefficients, and rational lower data by \(1). There is no quadratic extension. The notation $t$ can throughout represent the row of a marked lower tuple as explained in §8.

Assume $N_(k - 1)$. If $N_k$ fails, take the generic mark in §1. Undo $H$ on the whole path. At each path point divide the observations by the first entry, transporting the axis by the same scaling. Before division only the two endpoints could move. Ratios are unchanged by this possibly varying scale. Thus in $z$ the change has the form $A e_0 + B e_M$, where $A , B$ are constant zero or fractional linear, at least one moving. The marked values are zero. For nonzero $epsilon.alt$ the lift to the chart is rational and defined at the mark.

First specialize $epsilon.alt$ at fixed generic $c$ using endpoint graph reduction in the étale chart. It gives a rational path $t^(\*)$ through $t$ with $ pi_c t^(\*) = pi_c t + A pi_c e_0 + B pi_c e_M $ and a motion of the same kind, possibly a coordinate line. It is nonconstant after projection by \(3). Next use coordinates $A' = - c A , B' = - c B$ and the two regular columns from \(3) in this new target. Apply endpoint graph reduction to the chart $pi_c \|_V$ at $c = 0$, now with the axis variables discarded. This gives a rational lifted path through $t$ moving only the two extreme entries of its middle row, at least one by a degree-one function. The middle row represents $d_(k - 1)$ observations of the shifted lower chain. This contradicts $N_(k - 1)$. If coefficient extensions are needed, one may first descend the finite rational witness to algebraic extensions and use the corresponding extended DVRs with algebraically closed residue field. Étaleness and the graph argument survive this base change. Thus $N_k$ holds for every $k gt.eq 2$.

== 5. The moving linear projection has no deck transformation
Inductively suppose the depth $k - 1$ observation map has trivial geometric deck group. We prove that the projection $pi_c \|_V$ has no nontrivial rational deck over the rational function field in $c$ with independent auxiliary constants allowed. Let $t' = sigma_c (t)$ be such a transformation. Then

$ t' = t + A C (c) + B D (c) . quad "(4)" $

The coefficients are rational functions of $c$ and the marked generic point, by solving at the two outer positions. Any rational self-map preserving the projection is automatically dominant by dimension and birational by the tower law, since the function field is finite over the target.

If $A , B$ are bounded at zero, specialize there. This gives a rational lower self-map over the middle row, which is generic. It must be a deck and hence the identity by induction. Étale uniqueness at $(0 , t)$ forces equality before specialization as well. For a marked lower cover, the point extends by finiteness above an open of the generic middle row, as in §8.

Otherwise let $r > 0$ be the greatest pole order. Write $(a_(\*) , b_(\*)) = lim_(c arrow.r 0) c^r (A , B) eq.not (0 , 0)$. Introduce an independent parameter $s$, set $c' = c + s c^r$ and consider the rational path $ w (s) = sigma_(c')^(- 1) (t') , quad w (0) = t . $ All operations are defined generically and at $s = 0$ by birationality at the marked point. Its projected target is $ pi_(c') w (s) = pi_(c') { t + A [C (c) - C (c')] + B [D (c) - D (c')] } . $ The expression is integral at $c = 0$, including coefficientwise as a series in $s$. The limit is $ pi_0 t - s (a_(\*) overline(e)_1 + b_(\*) overline(e)_(M - 1)) . $ Indeed the first powers give $- s c^r$ and all higher differences have valuation at least $r + 1$, also for $r = 1$. Apply rational Taylor reduction using étaleness of $pi_(c')$ at $(0 , t)$. A rational path lifts this line through $t$, contradicting $N_(k - 1)$. This is why simply counting bounded solutions after deleting two endpoints would not suffice.

== 6. Deck induction at the dimension length
Suppose a deck $rho$ exists at depth $k gt.eq 3$. Apply it to the generic mark from §1, with $H$ fixed throughout. In the normalized frame write its first axis $q' = a + b w + d w^2$. Its coefficients are rational in $epsilon.alt , c , t , H$ up to common scale. Choose a primitive representative at $epsilon.alt = 0$ by clearing the minimum valuation; we use ordinary integer valuations since the deck and mark are rational in $epsilon.alt$. There are just two possibilities.

=== 6.1. Reduction equal to the supplied axis
If $a , d$ both vanish on reduction, set $b = 1$. Then $a , d = O (epsilon.alt)$ and the corresponding $u , v$ are bounded at fixed generic $c$. The observed $z$ is $t$. Formula \(1) yields a finite lower row $t'$ at the limit, satisfying $ t = t' + u_0 D + v_0 C . $ So the reduction is a rational map over $pi_c$, necessarily a deck. By §5 it is the identity. Thus $u_0 = v_0 = 0$. The two lifts of the same $z$ through the marked reduction must coincide by the invertible differential of §4. This is equality as formal series and hence equality as rational functions. Thus $rho$ is the identity. The same conclusion holds if the first axes were identical from the outset.

=== 6.2. Different reduction
Let $a_0 , b_0 , d_0$ be the reductions, with $(a_0 , d_0) eq.not (0 , 0)$. In affine coordinates act on the $i$th observation by the $i$th power of the projectivity

$ L_s = I + epsilon.alt s mat(delim: "(", b, a; - d, 0) , quad x_i (s) = L_s^i (x_i) . quad "(5)" $

The convention is action on the column $(x , 1)^t$. There is a direct check of the action on the alternative chain, valid without ordering any roots. With $h = epsilon.alt s$ and $r = r_(q') (x , y)$ one has $(L_s)_(\*) q' = q'$ and $ r_(q') (L_s^j x , L_s^(j + 1) y) = r_(q') (x , L_s y) = frac((1 + h b \/ 2) r + h (b^2 \/ 4 - a d), 1 + h (r + b \/ 2)) . $ Both identities follow by substitution. The lower row therefore undergoes a single projectivity, equal to the identity at the marked time. The alternative axis stays fixed and the lifted alternative tuple moves rationally. Act by $H$ again and apply $rho^(- 1)$ to this moving alternative tuple. Transport back by $H^(- 1)$, giving a rationally marked path through the supplied point at $s = 0$. The first entry is still one. Its image in the scaled chart has regular reduction with

$ z_j (s) |_(epsilon.alt = 0) = t_j + s [b_0 c + a_0 (1 + (1 - c) j) c^(- j) + d_0 c (c + (c - 1) j) c^j] . quad "(6)" $

This follows from $x_i (s) = x_i + epsilon.alt s i q' (x_i) + O (epsilon.alt^2)$ and $x_i arrow.r c^i$. All Taylor coefficients in $s$ of the target are integral, since the denominators after cancellation are units at the marked reduction. The inverse chart is étale there. Rational Taylor reduction gives a rational path on the lower variety through $t$ at fixed generic $c$. Subtract $s b_0 c$ from every lower entry, an allowed common translation. After projection the resulting motion is exactly

$ pi_c t + s pi_c (lambda C' (c) + mu D' (c)) , quad lambda = d_0 c^2 (c - 1) , quad mu = - a_0 (1 - c) c^(1 - M) . quad "(7)" $

Indeed $j c^j = c C'_j$ and $j c^(- j) = c^(- M) (M D_j - c D'_j)$. At least one coefficient in \(7) is nonzero. At zero the two projected derivatives are independent, limiting to $overline(e)_1 , overline(e)_(M - 1)$.

Let $l$ be the minimum of their two scalar valuations in $c$ \(the zero scalar has infinite valuation). Substitute $s = c^(- l) v$ #strong[before] reducing. The target is regular and reduces to a line in the two middle-row endpoints with nonzero direction. The lift through $t$ is rational at generic $c$ and integral as a Taylor series in $v$ by étaleness of the middle projection. Rational Taylor reduction at zero produces a forbidden endpoint path of depth $k - 1$. This rules out different reduction.

The base deck argument and §§4–6 prove the claim for every $k gt.eq 2$. At depth one three generic transitions determine the projectivity and its ordered parameters directly.

== 7. Arithmetic consequence
Shrink the observation space to make the generically finite map finite étale, deleting also the closures of images of excluded nongeneric strata \(of smaller dimension). Over the generating space take the complement of the diagonal in the fibre square. A degree-one dominant component over the first factor would give a rational self-map above the observations, necessarily dominant and birational by the finite extension argument. Geometric triviality excludes this. Every remaining dominant component has degree at least two. The rational images, together with discarded proper closed subsets, form a thin set in the sense of \[4, §3.1\]. The assertion concerns the generating space. It does not say that every rational row is generated, or that every generated row is unique.

== 8. Dependency check with marked lower tuples
One can keep the lower tuple $xi$ as part of each chart instead of using birational recovery of $xi$ from its row $t = t (xi)$. The following details also specify how to check the proof without using the full result of \[1\].

- A common projectivity acts birationally on a marked chain. For instance, if the normalized new field is $gamma$ times the pushforward and has linear coefficient $A'$, then an old increment $y$ becomes $y \/ [gamma + (gamma A - A') y \/ 2]$. In depth one conjugate the orbit. Inductively transport the first quadratic field. Its polarized values change by common scaling, so the new lower increments are obtained by a common projectivity. Act recursively on the remaining tuple. Each operation is rational on a dense open and has the inverse action. At a generic point even a varying projectivity which is the identity at the marked time defines a rational path through that point. Equivalently one can retain the successive transported axes in projective charts throughout.
- In the frame with $q = w$ the coordinates are a first value, an axis, and a lower marked chain generating the row of \(1). To pass back to the original frame first transport by $H$, convert the polarized row to actual increments by the common projectivity, and act on the lower tuple as above. For fixed $H$ this is a birational chart with the first value and axis free. The separate parametrization using a variable $H$ and fixing the normalized axis and first value need only be dominant. The choice $x_0 = 1 , q = w$ together with independent $H$ still gives a generic point: $H$ supplies a general axis and first value, and $c + epsilon.alt t$ comes from a generic marked tuple by the invertible affine action. The same formulas invert the chart near the mark at nonzero $epsilon.alt$. They justify rationality of the inverse path in §6 even without recovering a lower tuple from a row.
- Replace the map on $V$ in §4 by $(xi , u , v) arrow.r.bar z (t (xi) , u , v)$. Its reduction has invertible differential because $xi arrow.r.bar pi_0 t (xi)$ is the shifted observation map at the previous depth. This proves dominance and generic finiteness in the induction, retaining also the free first value. The graph and Taylor lemmas are applied to the chart #strong[with] the mark.
- In §5 when the two correction coefficients are bounded, all coordinates of the marked image row have finite limit. Its middle row reduces to the generic one. Over a dense open of the middle space the lower marked source is finite étale \(restrict to a nonempty finite chart, using localization at the generic point). Its generic point over the fraction field lies in this chart by dominance. Properness of a finite map extends it uniquely over the valuation ring. In §6.1 apply this same argument at fixed generic $c$ to the finite chart over $pi_c$ of the lower row: the projected reduction is generic, hence the generic point of this trait lies over the open. It cannot lie in a deleted source locus because that locus has smaller-dimensional image over the field with $c$ fixed. There is a further chart issue if the varying transport is correlated with the input. A rational lift to a finite chart over a regular target map extends at every normal source point lying over that open: its coordinate generators are integral over the local ring and belong to its fraction field. Apply this on the smooth space of projectivities and lower tuples where the transformed row is defined and its projection is in the finite open. Equivalently transport projective axes throughout before choosing the finite affine chart. This supplies the rational reduced mark used there. No properness of the uncompactified entire chain space is assumed.
- In the pole and far cases Taylor reduction acts directly on the marked chart. Translating the lower row in §6.2 uses the inductive projective action at the identity. A lifted endpoint path on the middle row contradicts $N_(k - 1)$ because shifting the tuple is birational.

Thus the proof can be read with either dependency convention. The marked version requires only the elementary projective description, the two-layer computations and the standard facts stated here.

== Sources and status
+ G. M. N. Guimarães, #link("https://doi.org/10.5281/zenodo.25688384")[#emph[One more term identifies an ordered chain of rational differences];];, v1.0.0, DOI #link("https://doi.org/10.5281/zenodo.25688384")[10.5281/zenodo.25688384] \(concept DOI #link("https://doi.org/10.5281/zenodo.25688383")[10.5281/zenodo.25688383];), §§1–3 and 8. The generic finite description and the geometric-progression degeneration are used here with a rational unlabelled axis chart.
+ T. Fisher, #link("https://api.repository.cam.ac.uk/server/api/core/bitstreams/472d4ce6-31b2-4942-9fc7-f3ba88d09bcd/content")[On binary quartics and the Cassels–Tate pairing];, §2, invariants and Jacobian of a binary quartic.
+ J. H. Silverman, #link("https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf")[The Arithmetic of Elliptic Curves];, 2nd ed., III.10.1, automorphisms fixing the origin.
+ J.-P. Serre, #link("https://indico.math.cnrs.fr/event/11410/attachments/4760/7351/SerreTopicsGaloisTheory.pdf")[Topics in Galois Theory];, §3.1, types of thin sets.

This is a proof proposal for mathematical scrutiny, not a report of external validation. In particular, the new steps to check are endpoint graph specialization in §2, the variation obstruction in §3 and the moving-centre argument in §5. The numerical tests are checks of identities and base cases only.
