"""Variation of the six-term cubic, with the other five observations fixed."""
import sympy as s
A,B,u,t=s.symbols('A B u t')
def invariants(x):
    n=[b-a for a,b in zip(x,x[1:])]
    d=[1+A*a+B*a*b for a,b in zip(x,x[1:])]
    def L(i,j):return n[i]*d[j]-n[j]*d[i]
    F=L(0,2)*L(1,4)*L(2,3)-L(2,4)*L(0,3)*L(1,2)
    a,b=next(iter(s.linsolve([L(1,2),L(2,3)],(A,B))))
    assert s.expand(F.subs({A:a,B:b}))==0
    G=s.cancel(F.subs({A:a+u,B:b+t*u})/u)
    assert s.degree(G,u)==2
    P=s.Poly(s.discriminant(G,u),t,domain=s.QQ).clear_denoms(convert=True)[1].primitive()[1]
    assert P.degree()==4 and P.is_sqf
    a,b,c,d,e=map(int,P.all_coeffs())
    I=12*a*e-3*b*d+c*c
    J=72*a*c*e+9*b*c*d-27*a*d*d-27*b*b*e-2*c**3
    assert 4*I**3!=J*J
    j=s.Rational(6912*I**3,4*I**3-J**2)
    print(x,'quartic',P.all_coeffs(),'j=',j,'mod 101:',int(j.p)*pow(int(j.q),-1,101)%101)
    return j
if __name__=='__main__':
    assert __debug__
    j0=invariants([0,1,3,6,11,15])
    assert invariants([-1,1,3,6,11,15])!=j0
    assert invariants([0,1,3,6,11,16])!=j0
