"""Exact specialization certificate for the generic 7-to-1 TT prefix map.

All identities are checked in characteristic zero. Reduction modulo 19
serves only to prove that an integer polynomial of degree seven is
irreducible over the rationals. No numerical root approximation is used.
"""
import sympy as sp
from sympy.polys.agca.extensions import MonogenicFiniteExtension

A,B=sp.symbols('A B')

def check_generic():
    x=[0,1,3,6,11,15,17]
    n=[b-a for a,b in zip(x,x[1:])]
    d=[1+A*a+B*a*b for a,b in zip(x,x[1:])]
    def L(i,j):
        return sp.expand(n[i]*d[j]-n[j]*d[i])
    def cubic(i):
        a,b,c,e,f=range(i,i+5)
        expr=L(a,c)*L(b,f)*L(c,e)-L(c,f)*L(a,e)*L(b,c)
        return sp.Poly(expr,A,B,domain=sp.ZZ).primitive()[1].as_expr()
    f,g=cubic(0),cubic(1)
    assert sp.degree(f,A)==sp.degree(g,A)==3
    R=sp.Poly(sp.resultant(f,g,A),B,domain=sp.ZZ)
    assert R.degree()==9 and R.is_sqf
    # The adjacent triple coincidences account for two distinct roots.
    for j,ab in [(1,(sp.Rational(2,9),sp.Rational(1,81))),
                 (2,(sp.Rational(-82,111),sp.Rational(13,333)))]:
        eqs=[L(j,j+1),L(j+1,j+2)]
        assert sp.linsolve(eqs,(A,B))==sp.FiniteSet(ab)
        subs=dict(zip([A,B],ab))
        assert all(expr.subs(subs)==0 for expr in (f,g))
        assert all(d[k].subs(subs)!=0 for k in range(j,j+3))
    h=R.exquo(sp.Poly((81*B-1)*(333*B-13),B,domain=sp.ZZ)).primitive()[1]
    if h.LC()<0: h=-h
    assert h.degree()==h.set_modulus(19).degree()==7
    assert h.set_modulus(19).is_irreducible
    # The degree-one subresultant solves uniquely for A at each root.
    lin=sp.Poly(sp.subresultants(f,g,A)[-2],A)
    assert lin.degree()==1 and sp.gcd(sp.Poly(lin.nth(1),B),R).degree()==0
    K=MonogenicFiniteExtension(h.set_domain(sp.QQ).monic())
    b=K.generator
    a=-K(lin.nth(0))/K(lin.nth(1))
    for t in (f,g):
        assert sum(K(v)*a**i*b**j for (i,j),v in sp.Poly(t,A,B).terms())==K.zero
    def T(a,b,x,z):
        assert 1+a*x+b*x*x and 1+a*z+b*z*z and 1+a*x+b*x*z
        y=(z-x)/(1+a*x+b*x*z)
        assert 1+a*y+b*y*y and 1-b*x*y
        assert (x+y+a*x*y)/(1-b*x*y)==z
        return y
    X=list(map(K,x))
    y=[T(a,b,u,v) for u,v in zip(X,X[1:])]
    # Check the open conditions used to extend the first three
    # transitions to the entire prefix by equality of cross ratios.
    assert all(y[i]!=y[j] for i in range(6) for j in range(i))
    def det(M):
        (p,q,r),(s,t,u),(v,w,z)=M
        return p*(t*z-u*w)-q*(s*z-u*v)+r*(s*w-t*v)
    M=[[K.one,p,p*q] for p,q in zip(y[:3],y[1:4])]
    rhs=[q-p for p,q in zip(y[:3],y[1:4])]
    detM=det(M)
    assert detM
    def cramer(j):
        return det([row[:j]+[r]+row[j+1:] for row,r in zip(M,rhs)])/detM
    C,D,W=map(cramer,range(3))
    assert C
    e,m=D/C,W/C
    assert 1+e*C+m*C*C
    for p,q in zip(y,y[1:]):
        assert T(e,m,p,q)==C
    def advance(a,b,x,y):
        assert 1-b*x*y
        z=(x+y+a*x*y)/(1-b*x*y)
        assert T(a,b,x,z)==y
        return z
    ny=advance(e,m,y[-1],C)
    nx=advance(a,b,X[-1],ny)
    # In a field of prime degree 7, every nonrational element has
    # degree 7, hence seven distinct conjugates in characteristic zero.
    degree=sp.degree(nx.as_expr(),B)
    assert 0<degree<7
    Z=sp.symbols('Z')
    polynomial=sp.Poly(sp.resultant(h.as_expr(),Z-nx.as_expr(),B),Z,domain=sp.QQ).monic()
    assert polynomial.degree()==7 and polynomial.is_sqf
    assert len(polynomial.intervals())==7
    print('Irreducible residual over QQ, reduction modulo 19:',h.set_modulus(19).monic().as_expr())
    print('All seven solutions regular. Degree of x_7 in the power basis:',degree)
    print('The seven conjugates give seven different eighth terms.')
    return polynomial

def check_rational_collision():
    """Two exact, regular TT chains on the same seven distinct integers."""
    from fractions import Fraction as F
    X=list(map(F,[-8,-2,3,0,-3,2,8]))
    results=[]
    for a,b,e,m,c,predicted in [
        (F(7,12),F(19,48),F(167,156),F(607,1872),F(-156,73),F(-158,329)),
        (F(-7,12),F(19,48),F(-5,52),F(25,624),F(-52),F(118,91))]:
        def T(A,B,x,z):
            assert 1+A*x+B*x*x and 1+A*z+B*z*z and 1+A*x+B*x*z
            y=(z-x)/(1+A*x+B*x*z)
            assert 1+A*y+B*y*y and 1-B*x*y
            assert (x+y+A*x*y)/(1-B*x*y)==z
            return y
        ys=[T(a,b,u,v) for u,v in zip(X,X[1:])]
        assert len(set(ys))==6
        assert all(T(e,m,u,v)==c for u,v in zip(ys,ys[1:]))
        nxt=(ys[-1]+c+e*ys[-1]*c)/(1-m*ys[-1]*c)
        assert T(e,m,ys[-1],nxt)==c
        z=(X[-1]+nxt+a*X[-1]*nxt)/(1-b*X[-1]*nxt)
        assert T(a,b,X[-1],z)==nxt and z==predicted
        results.append(z)
    assert results[0]!=results[1]
    print('Distinct eighth terms for the same rational prefix:',*results)

if __name__=='__main__':
    check_generic()
    check_rational_collision()
