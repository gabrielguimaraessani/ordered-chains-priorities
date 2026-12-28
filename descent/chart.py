"""Symbolic identities in the dimension-length descent. No fixed depth."""
import sympy as s
if not __debug__:
    raise RuntimeError('Assertions must be enabled')
a,b,d,h,x,y,R=s.symbols('a b d h x y R')
j,m,c,t,u,v,e,w,P=s.symbols('j m c t u v e w P')

def eq(lhs,rhs):
    num,den=s.fraction(s.cancel(lhs-rhs))
    assert den!=0 and num==0,(lhs,rhs)
def q(x):return a+b*x+d*x*x
def r(x,y):return (a+b*(x+y)/2+d*x*y)/(y-x)
def L(x):return ((1+h*b)*x+h*a)/(1-h*d*x)
def move(r):return ((1+h*b/2)*r+h*(b*b/4-a*d))/(1+h*b/2+h*r)
eq(q(L(x)),s.diff(L(x),x)*q(x))
eq(r(L(x),L(y)),r(x,y))
eq(r(x,L(y)),move(r(x,y)))
assert s.factor(s.diff(move(R),R).subs(h,0))==1
print('PASS: common motion on polarized lower entries, including double-root axes.')
polar=r(x,y).subs(b,1)
ratio=(2*polar+1)/(2*polar-1)
eq(ratio,(y+a+d*x*y)/(x+a+d*x*y))
Y=(R*(a+x)-a)/(1+d*x*(1-R))
eq(ratio.subs(y,Y),R)
z=(Y/x-c)/e
formula=(R-c)/e+(R-1)*(a/x+R*d*x)/(e*(1+d*x*(1-R)))
eq(z,formula)
# P = c**m, w = c**j are left as symbols.
scaled={R:c+e*t,a:e*u*P/(c-1),d:e*v/(c*(c-1))}
eq(s.cancel(z.subs(scaled)).subs({e:0,x:w}),t+u*P/w+v*w)
print('PASS: axis inversion and limiting addition chart for symbolic depth and index.')
# Derivative of L_h**j at h=0 is j*q, by induction from the identity map.
eq(s.diff(L(x),h).subs(h,0),q(x))
motion=((j+1)*q(c*w)-c*j*q(w))/w
expected=b*c+a*(1+(1-c)*j)/w+d*c*(c+(c-1)*j)*w
eq(motion,expected)
C=w
D=P/w
Cprime=j*w/c
Dprime=(m-j)*D/c
lam=d*c*c*(c-1)
mu=-a*(1-c)*c/P
eq(motion-b*c,lam*Cprime+mu*Dprime+d*c*c*C+a*(1+(1-c)*m)*D/P)
print('PASS: moving-axis displacement and its decomposition modulo the two columns.')
# Projection coordinates in the companion proof of the pole case.
cp=s.Symbol('cp')
eq((1+cp*cp)*w-cp*(w/c+c*w),(c-cp)*(1-c*cp)*w/c)
eq((1+cp*cp)*D-cp*(c*D+D/c),(c-cp)*(1-c*cp)*D/c)
print('PASS: tridiagonal projection under a change of centre.')
