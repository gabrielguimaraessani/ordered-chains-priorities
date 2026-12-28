"""Exact local formula checks. The induction is proved in the text."""
import sympy as S
x,y,a,b,d,h,c,u,v,t,s=S.symbols('x y a b d h c u v t s')
def zero(e):
    assert S.cancel(e)==0
def L(x):return ((1+b*h)*x+a*h)/(1-d*h*x)
def pol(x,y):return (a+b*(x+y)/2+d*x*y)/(y-x)
def R(x,y):return (a+y+d*x*y)/(a+x+d*x*y)
def quad(z):return a+b*z+d*z**2
zero(quad(L(x))-L(x).diff(x)*quad(x))
zero(pol(L(x),L(y))-pol(x,y))
w=pol(x,y)
zero(pol(x,L(y))-((1+h*b/2)*w+h*(b*b/4-a*d))/(1+h*(w+b/2)))
zero(R(x,(t*(a+x)-a)/(1+d*x*(1-t)))-t)
zero((R(x,y)-(y/x))-(1-y/x)*(a+d*x*y)/(x+a+d*x*y))
print('Rational polar, inverse and exact alternative action: passed')
for M in (5,8,11,14,17,20,26,35,47):
    for j in range(M+1):
        X=c**j;Y=c*X
        A=u*c**M/(c-1);D=v/(c*(c-1))
        zero((c-1)*(A/X+c*D*X)-u*c**(M-j)-v*c**j)
        delta=((j+1)*quad(Y)-c*j*quad(X))/X
        C=c**j;E=c**(M-j)
        zero(delta-b*c-a*((1+(1-c)*M)*E/c**M-(1-c)*c**(1-M)*E.diff(c))
             -d*(c**2*C+c**2*(c-1)*C.diff(c)))
        if 0<j<M:
            for r in (1,2,4):
                cp=c+s*c**r
                zero((1+cp**2)*C-cp*(c**(j-1)+c**(j+1))-(c-cp)*(1-c*cp)*c**(j-1))
    print('Depth', (M+1)//3, 'M', M, 'scaled chart, endpoint direction, moving projection: passed')
