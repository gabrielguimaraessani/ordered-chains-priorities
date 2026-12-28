# Rank 906, the 278 sheets, and the two monodromy groups

Run `python -B numrank.py` with assertions enabled. The program needs only Python and NumPy. It does not import the previous code, a saved matrix, a branch certificate, or a computer algebra package. It deliberately revisits the four rows of the accompanying manuscript at the same prime. The new direct reconstruction uses the irreducible row ending in 79172. This is an internal computational replication.

## 1. Equations and weighted matrix

Set p = 100003. The first nine entries are 66347, 46495, 50915, 68802, 87177, 56834, 93690, 47655, 71545. Define nine linear forms

    U_i = [X + (x_i + x_{i+1}) Y + x_i x_{i+1} Z] / (x_{i+1} - x_i).

For i from 0 to 7 write t_i = U_{i+1} - U_i and h_i = a + b(U_i + U_{i+1}) + c U_i U_{i+1}. Use the 28 brackets h_i t_j - h_j t_i for i < j. On a valid trajectory the eight points [h_i:t_i] form a projective orbit. In the dense diagonalizable case these points are projectively equivalent to [s^i:1]. Thus a relation between products of brackets of equal label multiset holds whenever the corresponding identity in products of s^i - s^j holds. The common factors from all rescalings and the projectivity are then the same in every term. Extension follows by polynomial closure.

The verifier orders products with weakly increasing first and second indices, groups by multiset and performs online elimination over the rational numbers on polynomial coefficient lists. Every output relation is cleared to integers and checked again at 7d+1 distinct integers for bracket degree d. This is sufficient by degree. It finds 20 cubic and 578 quartic relations. The cubics are multiplied successively by a, b and c. For the coefficient of the second-axis monomial a^i b^j c^k with i+j+k = 4 put w=i+2j+3k. Before multiplication by first-axis monomials, its degree in X,Y,Z is w-r, where r=0 for an original quartic and r=1,2,3 for the respective cubic multipliers. For r>0 this weight uses the specific multiplier, with no division by that multiplier. Multiplying the equation by all monomials of degree 3+r gives a coefficient of degree 3+w.

The program interpolates at Z=c=1 on the rectangular grid of X,Y from 0 to 12 and a,b from 0 to 4. Individual degrees cannot exceed 12,12,4,4 by construction. Every coefficient therefore follows exactly from the four inverse Vandermonde matrices. The code checks the stronger total-degree bounds. Homogenization with the known weights is unique. The final matrix has 7060 rows and 1205 columns.

## 2. Rank without a stored pivot chart

The columns are ordered first by increasing exponent of Z. A fixed pseudorandom weighted sum of batches compresses the rows to 990 actual linear combinations. Block elimination certifies 906 pivots on that compression, including the 180 columns with Z-exponent zero. To check the reverse inequality, the verifier constructs the kernel matrix N of shape 1205 by 299 with an identity block in the free positions and checks M N = 0 on **all 7060 original rows**. Thus the proof of rank is deterministic regardless of the choice of compression. In particular the projection onto the 180 columns at Z=0 is surjective.

The products in mm use signed 64-bit integers. The script bounds the product of the inner dimension and the maximum absolute entries of each input by 2^53, well within the signed range. Other NumPy products and sums are signed 64-bit integers. Modular residues are below p, and lengths for ordinary reductions are at most 7060. Even 7060 p² < 7.1 × 10^13. The scalar two-by-two point formulas have products bounded by 2 p³ and the Euclidean and elimination updates reduce between products. Integer identity generation and verification use Python arbitrary precision.

Every free monomial contains Z. Replacing one Z by X or Y and reading the corresponding row of N gives two 299 by 299 matrices T and S. The code checks that they commute. To find the characteristic polynomial of T, it reduces by similarity to upper Hessenberg form H. Writing D_j for the characteristic polynomial of the leading j by j block, with D_0=1, it uses expansion along the last column, indexed from zero,

    D_{j+1} = t D_j - sum_{k=0}^j H_{kj} D_k product_{i=k+1}^j H_{i,i-1}.

A direct computation of nine intersections U_i=U_j=U_k gives the boundary coordinates. The code divides out factors (t-X/Z) of orders 1 at 135 and 357, 2 at 146 and 247, and 3 at 234, 147, 345, 456 and 246. The last order includes a derivative functional. The independent boundary proof establishes the generic contributions. Exact division here is also checked separately at each row.

## 3. Factor patterns

For the remaining monic polynomial F of degree 278, the program verifies gcd(F,F') = 1. It computes t^p modulo F by repeated squaring, then raises all basis elements to the p-th power to obtain the Frobenius matrix. If n_d denotes the number of irreducible factors of degree d, the degree of gcd(F,t^(p^k)-t) is the sum of d n_d over all d dividing k. This follows because the roots in the field of p^k elements are exactly those of degree dividing k. The successive degrees determine every n_d.

| Tenth observation | Degrees of irreducible factors | Sign |
|---|---|---|
| 79168 | 1, 1, 4, 5, 22, 35, 41, 169 | even |
| 79169 | 1, 2, 3, 4, 9, 14, 23, 27, 47, 148 | even |
| 79170 | 1, 1, 7, 53, 216 | odd |
| 79172 | 278 | odd |

## 4. Direct lower certificate without any saved solution

Use the row ending 79172. F is irreducible, so its residue algebra is a field of degree 278. Apply the boundary polynomial in T to the representatives of c^4, ac³, bc³, with the indicated Z powers implicit. Call these row vectors v, v_a, v_b. The verifier checks v F(T) = 0 and that v, vT, ..., vT^277 are linearly independent. Expressing vS, v_a and v_b in this basis gives candidate residues y, a, b. Put x=t modulo F. Transport under the projectivity u ↦ x/(u-y) suggests the first two pairs

    A = 2y/x,  B = 1/x,
    C = 2(b+y)/x,  D = (a+2by+y²)/x².

These are only a candidate generation device. The following checks are directly on the original rational operator. Compute the next two rows by the difference operations with pairs (A,B) and (C,D). Call the second resulting row z. Solve the three linear transitions z_{i+1} = k + m z_i + h z_i z_{i+1} for k,m,h and put G=(m-1)/k, H=h/k. Check all seven differences with pair (G,H) equal k. All denominators of the differences, exclusions 1+A w+B w² at the two arguments and the output, and inverse denominators are checked for the respective pairs. The nonzero tests suffice because F is irreducible. Every inverse computed by extended polynomial elimination is checked by multiplication.

Take one more inverse step in each layer and verify its forward differences as well. The resulting eleventh entry has powers of rank 278, hence separates the 278 geometric points. Independently B=1/x already separates them. To test simplicity, differentiate the update w=(u+v+Auv)/(1-Buv) in all ten generating parameters using

    (1-Buv) dw = du+dv + (A+Bw)(u dv+v du) + uv(dA+w dB).

The parameters are the six ordered coefficients, k, and the three initial entries. Starting with coordinate differentials, the ten successive differentials of the top row give an invertible matrix by elimination in the field. Consequently the 278 conjugate chains lift separately, first by the simple-root criterion to an unramified characteristic-zero extension and then under independent variation of the observations. This proves the lower count and generic separation by the eleventh entry. The lower argument only needs the verified residues and derivatives, irrespective of the method used to obtain the candidates.

## 5. From the tests to the group

We spell out the dependencies on the geometric argument in Sections 4–6 of the accompanying manuscript. The unit minors imply generic quotient dimension at most 299 in weight three. The 180 infinity pivots imply generation there from weight two by multiplying by Z, and hence surjectivity of the same multiplication at all higher weights by multiplication of monomials. In high weights each regular sheet supplies an evaluation functional at its first axis. Distinct generic sheets have distinct first axes by lower-layer birational recovery. The nine distinct boundary centres supply 21 further independent functionals by the separate boundary argument. Polynomial interpolation separates the centres, including their required first jets. The upper count 299−21=278 therefore agrees with the direct lower count. Consequently generic dimensions equal 299 from weight three onward, multiplication by Z is invertible there, and the free-basis substitutions above compute the true generic characteristic polynomial. Its generic factors are evaluations on all regular sheets and the nine known linear factors with the specified orders. A derivative functional at a centre gives the same eigenvalue as an evaluation.

On each of the four rows the required pivot minor and axis denominators are units in a local chart. The generic monic residual polynomial consequently specializes to the polynomial used in Section 3. Squarefreeness ensures Frobenius permutations of the displayed types in the arithmetic group, by lifting the distinct roots over an unramified splitting extension with independent formal perturbations of the entries. The 278-cycle is transitive. The third pattern excludes a system of two blocks of size 139 by the 216-cycle and a fixed point. Raising it to the power 1512 isolates a 53-cycle, which cannot preserve blocks of size two. These exhaust nontrivial block sizes since 139 is prime. Jordan's prime-cycle theorem gives the alternating subgroup, and the third permutation is odd. Thus the arithmetic group is S_278.

The geometric group is normal in that symmetric group. If contained in the alternating subgroup the discriminant would be a rational constant times a rational-function square, by unique factorization over the algebraic closure of the constants. Take the constant to be a squarefree integer. At the second and third rows the discriminant is a unit in the respective localized polynomial rings over the integers. The prime valuation implies the same constant is a unit there and the square root of the remaining factor is a local unit. Thus the discriminants would reduce to the same quadratic character, contrary to their opposite Frobenius signs. Normality then gives the geometric group S_278 as well.

This argument concerns ten observations at depth three. The geometric group for the degree-56 projection of a nine-observation curve is a separate object. The standard theorems and the original geometric inputs are cited and discussed in the accompanying manuscript.
