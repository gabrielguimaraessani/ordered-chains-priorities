"""Reproduce an elementary illustration, not the general curve-count theorem."""
from fractions import Fraction
from math import gcd, lcm
def h(x):
    x=Fraction(x)
    return max(abs(x.numerator),x.denominator)
def projective_height(*coords):
    q=[Fraction(x) for x in coords]
    d=lcm(*(x.denominator for x in q))
    nums=[int(x*d) for x in q]
    g=gcd(*nums)
    return max(abs(n//g) for n in nums)
def check(H):
    pairs={(Fraction(a,b),Fraction(b,a)) for a in range(1,H+1) for b in range(1,H+1) if gcd(a,b)==1}
    assert all(x*y==1 and max(h(x),h(y))<=H for x,y in pairs)
    assert all(projective_height(1,x,y)<=h(x)*h(y) for x,y in pairs)
    return len(pairs),max(projective_height(1,x,y) for x,y in pairs)
if __name__=="__main__":
    print("H,distinct_points,max_projective_height")
    for H in (10,20,50,100,200):
        n,p=check(H)
        print(f"{H},{n},{p}")
