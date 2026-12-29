#set document(author: "Gabriel Magalhães Nunes Guimarães", title:"Selecting an ordered chain from nine observations",date:datetime(year:2026,month:12,day:29))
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
  header:context [#sf([ORDERED DIFFERENCES   /   NINE OBSERVATIONS],sz:8pt) #h(1fr) #sf([PREPRINT],sz:8pt,col:grey)
  #v(-3pt)
  #line(length:100%,stroke:.5pt+light)],
  footer:context [#line(length:100%,stroke:.5pt+light)
   #v(-3pt)
   #sf([29 DECEMBER 2026   /   VERSION 1.0.1],sz:8pt,col:grey)#h(1fr)#sf([#counter(page).display("1")  /  #counter(page).final().at(0)],sz:8pt)])
#set text(font:"Libertinus Serif",size:12.9pt,fill:navy,lang:"en")
#set par(justify:true,leading:.74em,spacing:.8em)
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
#show table: set text(size:11pt)
#set math.equation(numbering:none)
#show math.equation.where(block:true): set text(size:12.4pt)
#show figure.where(kind:table): set figure(supplement:none)
#text(size:22pt,weight:"semibold")[Selecting an ordered chain from#linebreak()nine observations]
#v(4pt)
#sf([Research brief   /   Height bounds, predictions and exact hypothesis selection],sz:9.6pt)
#v(6pt)
#text(size:12pt,weight:"semibold")[Gabriel Magalhães Nunes Guimarães] #h(1fr) #sf([#link("https://orcid.org/0000-0001-6289-2233")[ORCID 0000-0001-6289-2233]   ·   Version 1.0.1],sz:9pt)
#v(8pt)
We seek three ordered layers of adjacent differences
$ T_(A,B)(x,z) = frac(z-x,1+A x + B x z), $
ending in a nonzero constant. A generating tuple $P$ comprises six coefficients, the constant and the three initial entries. A rival $Q$ is another regular rational tuple giving the same nine observations. For a reduced fraction $a\/b$ write $H(a\/b)=max(abs(a),b)$ with $b>0$. Take $H(infinity)=1$.

#claim([Proposed selection result])[
Select all regular rational hypotheses of minimum $H(A_1)$. For a proportion $1-O(B^(-h\/2))$ of the generating tuples, the unique minimizer is the supplied one. This uses only the nine observations. It gives the same conclusion for $H(B_1)$ or the maximum of all ten coordinate heights.
]
#sub[Sampling convention]
Sample distinct generating tuples with the following bounds, on the regular open. The index $h$ records the size of a one-coordinate slice.
#tab((3fr,1fr,.6fr), th[Sampling space],th[Order],th[Index],
 [Integers with absolute values at most $B$],[$B^10$],[1],
 [Common projective height at most $B$],[$B^11$],[1],
 [Separate rational heights at most $B$],[$B^20$],[2])
#sub[What the proposed estimate says]
For a fixed rival observable $g$ of degree $D$ on the smooth generic curve, let $R_g$ be the proportion admitting a rival with $H(g(Q))<=B^L$. For fixed $0<L<h D\/9$ the proposed estimate is
$ R_g (B,L) ≪_(g,L,epsilon) B^(-h\/2)+B^(-h+3 sqrt(h L\/D)+epsilon) . $
The estimate uses the earlier nine-term geometry, including gonality, a simple varying Jacobian and absence of a second regular rational section over the generating field. The full determinant and curve arguments are in the supplement.
#caption[These proposals await independent review. The proportion refers to tuples. The density of unrestricted rational ambiguity remains unknown.]
#pagebreak()
#top([1. Why a single coefficient works],[The degree of either original coefficient on the curve is 56.])
Write $K=QQ(x_0,dots.h,x_8)$ for the observation field. The first projective axis has coordinates $[a:b:c]$ and quadratic $a+2b w+c w^2$. The earlier geometric computation gives an integral plane model of degree 56 with smooth normalization $X$. The first pair is
$ A_1 = 2b/a, quad B_1=c/a . $
No fixed point over algebraically closed constants belongs to the generic plane curve. If one did, apply any constant projectivity to the observations and transport the field. The whole orbit of that centre would then belong to the original curve. A quadratic field with distinct zeros has an open orbit in the plane. The double-root orbit is an entire conic. Neither lies on an integral curve of degree 56. Thus the centres $[0:0:1]$ and $[0:1:0]$ are both absent. Projection from each has degree 56, by intersecting with a line. This argument needs no assertion of simple branching for these projections.

#sub[The separation in coefficient height]
For either coefficient, use $D=56$. The union of the two exceptional sets still has density zero whenever $L<56h\/9$. In particular take $L=6h$. Away from the exception every rational rival must satisfy both
$ H(A_1(Q)) > B^(6h), quad H(B_1(Q)) > B^(6h). $
The supplied coefficients have height at most $B$. Using $L=1$ instead gives the stronger error rate $O(B^(-h\/2))$ for incorrect choices or ties, since $3sqrt(h\/56)<h\/2$ in both models. A rival may exist while the selection rule still succeeds.
#sub[An exact search, without knowing the sampling box]
Enumerate primitive fractions in successive height shells for $A_1$. At each candidate solve for the other five coefficients by equating consecutive entries of the six-term bottom row. Localize at the regularity conditions, recover the seeds and constant, then regenerate all nine entries. Finish the first nonempty shell and report all ties. Over the good open each coefficient fibre has at most 56 geometric points. The count of fractions through height $H$ is $O(H^2)$, potentially exponential in its bit length.
#pagebreak()
#top([2. How large a rival is controlled],[The tenth observation is a prediction made by the competing chain.])
Let $f$ denote a degree-49 projection of the smooth curve. Let $p$ denote its next-observation function, which predicts $x_9$ from a chain matching $x_0,dots.h,x_8$. The degree calculation for ten terms gives
$ deg p = [K(X):K(p)]=278. $
Geometric integrality preserves this degree on extending scalars to the generating field. Translating by the supplied prediction also preserves it.
#tab((2.6fr,.6fr,1fr,1fr),th[Height of],th[Degree],th[$h=1$],th[$h=2$],
 [Shift $f(Q)-f(P)$],[49],[$L<49\/9$],[$L<98\/9$],
 [Either first coefficient],[56],[$L<56\/9$],[$L<112\/9$],
 [Prediction $p(Q)$ or gap $p(Q)-p(P)$],[278],[$L<278\/9$],[$L<556\/9$])
#v(5pt)
#image("nine-term-heights.png",width:100%)
#v(4pt)
For the degree-49 shift the earlier union estimate gave $L<24h\/49$. The new exponent range is larger by a factor $2401\/216$. The prediction and shift use different heights, so comparing those cutoffs as if they measured the same quantity would be misleading.
#claim([A concrete bound])[
In the integer box, the fraction with a rival whose predicted tenth value has height at most $B^7$ is $O(B^(-1\/2))$, since $3sqrt(7\/278)<1\/2$. No tenth observation is supplied to the algorithm.
]
#pagebreak()
#top([3. Where the proof needs scrutiny],[A determinant on a surface replaces separate tests at every shift.])
#sub[The determinant]
Vary one generating coordinate $t$ along which the Jacobian varies. Freeze the other nine. For a common denominator use the numerator as variable. The rivals now lie on a surface, finite of degree $D$ over $(t,s)$ with $s=g(Q)$ after restricting the base. Use a primitive function $z$ and monomials $t^i s^j z^l$ for $0<=i<=u$, $0<=j<=v$, $0<=l<D$. Put $m=D(u+1)(v+1)$ and balance $u\/v$ near $2L\/h$.

The real upper bound on an evaluation determinant has leading coefficient $2sqrt(h L\/(2D))$ in units of $m^(3\/2) log B$. For $u,v$ of order $B^alpha$, summing local multiplicity divisibilities gives lower coefficient $2sqrt(2)alpha\/3$. Thus any $alpha>gamma=3sqrt(h L\/D)\/2$ gives an auxiliary equation. The cut produces curves of total degree $O(B^alpha)$, or the slice already has $O(B^(2alpha))$ chosen points.

#sub[The curves left by the cut]
Select at most one rational rival per input. Large-degree curves cost $O(B^(2alpha+epsilon))$ by applying the projective-height, degree-quadratic estimate of Binyamini, Cluckers and Kato to their projective closures. For bounded-degree curves projecting to $t$ with degree below 49, the Abel map and variation exclude a positive-dimensional family over the frozen generic base. Their contribution is confined to one thin set. Higher projection degrees cost $O(B^(alpha+h\/49+epsilon))$. Divide by the slice size scale $B^h$ and choose $gamma<alpha<h\/2$ to obtain the proposed estimate.

#sub[Sources and limits]
The supplement contains the proofs in #raw("SURFACE.md") and #raw("curves.md"), with the earlier geometric computations in the background archives. The additional factor-degree results use the exceptional targets in #raw("SUBSETS.md"). The height estimate requires neither the proposed rank 57 nor a uniform upper bound on all rational-point heights.

#caption[External methods · Buggenhout et al., arXiv:2506.13471, Lemmas 3.5–3.6. Binyamini, Cluckers and Kato, arXiv:2401.03982, Theorem 1. Mustaţă, Zeta functions in algebraic geometry, Theorem 6.1. The application and the exponent above are proposals in this note.]
