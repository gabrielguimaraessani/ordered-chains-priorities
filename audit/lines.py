"""Principal line tests against residue columns in rank-57. Run with assertions."""
from pathlib import Path
import sys
sys.path.insert(0, str(Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[2]/'research'/'rank-57'))
from common import *
import period as pm
import vari
assert __debug__

def line_motion(M,Y,s,intercept_velocity):
    """Move the residual intersection using a row-deformed maximal minor."""
    nd.M=M
    pm.values=pm.pows(Y,pm.d,M)
    ids=vp.MINORS[0]
    A=pm.matrices(-1,ids)
    L,R=pm.kernels(A)
    saved=pm.values
    table=saved.tolist()
    indices=[(i,j) for i in range(pm.d+1) for j in range(pm.d+1-i)]
    def diff(k):
        rows=[]
        for i,j in indices:
            scale=(i,j)[k]
            if not scale:rows.append([0]*M.degree())
            else:
                r=table[indices.index((i-(k==0),j-(k==1)))]
                rows.append([int(z)*scale%p for z in r])
        pm.values=Mat(rows,p)
        return pm.pair(pm.matrices(-1,ids),L,R)
    Du=diff(0)
    Dv=diff(1)
    pm.values=saved
    inv=nd.inv(Du+s*Dv)
    V=[-(pm.pair(pm.matrices(i,ids),L,R)+w*Dv)*inv%M for i,w in enumerate(intercept_velocity)]
    return V

def trace_matrix(M,E,W):
    n=M.degree()
    deriv=M.derivative()
    def row_of(w):
        t=w*deriv%M
        a=[]
        for i in range(n):
            a.append(int(t[n-1]))
            t=t.left_shift(1)%M
        return a
    return Mat([row_of(w) for w in W],p)*E.transpose()

def centre_motion(eq):
    """Solve d(U_i-U_j)=0 using Cramer's rule in the two coordinates."""
    a,b,ad=marks.motion(eq)
    def coeff(j):
        l,r=row[j:j+2]
        den=pow(r-l,-1,p)
        z=(a+(l+r)*b+l*r)*den%p
        return [den,(l+r)*den%p]+[(den*((k==j)*(b+r+z)+(k==j+1)*(b+l-z)))%p for k in range(9)]
    A,B=([m-n for m,n in zip(coeff(i),coeff(j))] for i,j in eq)
    inv=pow(A[0]*B[1]-A[1]*B[0],-1,p)
    bd=[(m*B[0]-n*A[0])*inv%p for m,n in zip(A[2:],B[2:])]
    assert ad==[(n*A[1]-m*B[1])*inv%p for m,n in zip(A[2:],B[2:])]
    return a,b,ad,bd

def main(H):
    G=vari.adj(H)
    C,names,degrees,speeds,nuisance=marks.mark_columns(H,G)
    D,T,_,_=pm.critical(H)
    E=vari.evaluation(G,D,T)
    V=pm.rates(T,D)
    iv=nd.inv(ev(H.derivative(1).derivative(1),T,D))
    def check(name,s,beta,dbeta,ma,centre):
        Z=s*X+beta
        nd.M=D
        w=nd.inv(T-Z)*iv%D
        smooth=trace_matrix(D,E,[r*w%D for r in V])
        Zform=s*u+beta
        L=uni(H.compose(u,Zform))
        assert L.degree()==56 and not L%ma
        M=L//ma
        M=M*pow(int(M.leading_coefficient()),-1,p)
        assert M.gcd(ma)==M.gcd(M.derivative())==1
        assert not ev(H,Z,M)
        vel=line_motion(M,Z,s,dbeta)
        W=nd.inv(ev(H.derivative(1),Z,M))
        fv=vari.evaluation(G,M,Z)
        ordinary=trace_matrix(M,fv,[r*W%M for r in vel])
        total=smooth+ordinary+centre
        assert total==Mat(9,321,p),(name,total.rank(),total[0,0])
        print('PASS',name,'slope',s,'centre',ma.degree(),'residual',M.degree(),'ranks',ordinary.rank(),smooth.rank(),centre.rank(),flush=True)
    for beta in (1,2):
        check('horizontal',0,beta,[0]*9,ONE,Mat(9,321,p))
    for name,eq in marks.centres():
        a,b,ad,bd=centre_motion(eq)
        co=H.compose(u+a,v+b).to_dict()
        m=min(i+j for i,j in co)
        f=P([int(co.get((m-j,j),0)) for j in range(m+1)],p)
        for s in (117,):
            assert f(s)
            vec=[0]*321
            for tag in ('simple','tac','cusp','free'):
                key=name+tag+'_0'
                if key not in names:continue
                k=names.index(key)
                fac=2 if tag=='cusp' else 1
                if tag=='free':
                    z=int(f.gcd(f.derivative()).roots()[0][0])
                    fac=pow((z-s)*int(f.derivative().derivative()(z)),-1,p)
                vec=[(x+fac*y)%p for x,y in zip(vec,C[k])]
            centre=Mat([[w] for w in ad],p)*Mat([vec],p)
            check(name,s,(b-s*a)%p,[(y-s*x)%p for x,y in zip(ad,bd)],(X-a)**m,centre)
    print('PASS: 30 line identities, 86670 scalar checks over F_100003.')
if __name__=='__main__':main(pm.getH())
