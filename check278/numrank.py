"""Depth three. Exact rank, quotient and Frobenius checks with NumPy and Python only."""
import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
os.environ["MKL_NUM_THREADS"]="1"
from fractions import Fraction
from itertools import combinations, combinations_with_replacement
from math import lcm, prod, isqrt
import numpy as np

p=100003
assert all(p%j for j in range(2,isqrt(p)+1))
prefix=(66347,46495,50915,68802,87177,56834,93690,47655,71545)
tests={79168:[1,1,4,5,22,35,41,169],79169:[1,2,3,4,9,14,23,27,47,148],
       79170:[1,1,7,53,216],79172:[278]}
boundary={'135':1,'357':1,'247':2,'146':2,'234':3,'147':3,'345':3,'456':3,'246':3}
edges=tuple(combinations(range(8),2))
def relations(d):
    blocks={}
    for ids in combinations_with_replacement(range(len(edges)),d):
        js=[edges[k][1] for k in ids]
        if js!=sorted(js):continue
        labels=tuple(sorted(t for k in ids for t in edges[k]))
        blocks.setdefault(labels,[]).append(ids)
    out=[]
    for words in blocks.values():
        if len(words)<2:continue
        basis={}
        for h,w in enumerate(words):
            f=[1]
            for k in w:
                i,j=edges[k]
                f=[v-u for v,u in zip([0]*i+f+[0]*(j-i),[0]*j+f)]
            f.extend([0]*(7*d+1-len(f)))
            a=[Fraction(int(l==h)) for l in range(len(words))]
            while any(f):
                k=next(i for i,v in enumerate(f) if v)
                if k not in basis:
                    basis[k]=(f,a)
                    break
                g,b=basis[k]
                t=Fraction(f[k],g[k])
                f=[x-t*y for x,y in zip(f,g)]
                a=[x-t*y for x,y in zip(a,b)]
            else:
                m=lcm(*(v.denominator for v in a))
                r=[(int(m*v),w) for v,w in zip(a,words) if v]
                for u in range(2,7*d+3):
                    assert not sum(c*prod(u**edges[k][0]-u**edges[k][1] for k in w) for c,w in r)
                out.append(r)
    return out

def inverse_vand(n):
    V=np.array([[pow(i,j,p) for j in range(n)] for i in range(n)],'int64')
    A=np.column_stack([V,np.eye(n,dtype='int64')])
    for j in range(n):
        A[j]=A[j]*pow(int(A[j,j]),-1,p)%p
        m=A[:,j].copy()
        m[j]=0
        A=(A-m[:,None]*A[j])%p
    assert np.array_equal(A[:,:n],np.eye(n))
    return A[:,n:]

def interpolate(forms,rs):
    # Evaluation and interpolation in the affine coordinates X,Y and a,b with Z=c=1.
    X,Y,a,b=np.indices((13,13,5,5),dtype='int64').reshape(4,-1)
    y=(forms@np.stack((X,Y,np.ones_like(X))))%p
    h=(a+b*(y[:-1]+y[1:])+y[:-1]*y[1:])%p
    t=np.diff(y,axis=0)
    br=[(h[i]*t[j]-h[j]*t[i])%p for i,j in edges]
    values=[]; shifts=[]
    for d in (3,4):
        for row in rs[d]:
            v=0
            for coef,w in row:
                g=br[w[0]]
                for k in w[1:]:g=g*br[k]%p
                v=(v+(coef%p)*g)%p
            for w,u in (enumerate((a,b,1),1) if d==3 else [(0,1)]):
                values.append(v*u%p)
                shifts.append(w)
    A=np.stack(values).reshape(-1,13,13,5,5)
    for axis in range(1,5):
        D=np.moveaxis(A,axis,-1)
        A=np.moveaxis((D@inverse_vand(D.shape[-1]).T)%p,-1,axis)
    return A, np.array(shifts)

def tri(n):
    return [(i,j) for i in range(n+1) for j in range(n+1-i)]

def matrix(forms,rs):
    A,w=interpolate(forms,rs)
    # k=4-a-b. The weight a+2*b+3*k equals 12-2*a-b.
    mons=sorted([(15-2*a-b-x-y,x,y,a,b) for a,b in tri(4) for x,y in tri(15-2*a-b)])
    idx={(x,y,a,b):i for i,(_,x,y,a,b) in enumerate(mons)}
    M=np.zeros((7060,1205),dtype='int64')
    l=0
    for k in range(4):
        B=A[w==k]
        I=np.nonzero(np.any(B,axis=0))
        assert np.all(I[2]+I[3]<=4)
        assert np.all(I[0]+I[1]+2*I[2]+I[3]<=12-k)
        C=B[(slice(None),)+I]
        for u,v in tri(3+k):
            cols=[idx[x+u,y+v,a,b] for x,y,a,b in zip(*I)]
            M[l:l+len(B),cols]=C
            l+=len(B)
    assert l==len(M) and len(mons)==M.shape[1]
    return M,mons,idx

def mm(A,B):
    # Exact integer dot products with conservative partial sum bounds.
    assert A.shape[-1]*int(np.abs(A).max())*int(np.abs(B).max()) < 2**53
    return (A@B.copy(order='F'))%p

def reduction(M):
    # Deterministic row compression. Verify the entire resulting kernel on M.
    rng=np.random.default_rng(20)
    A=np.zeros((990,M.shape[1]),dtype='int64')
    for i in range(0,len(M),len(A)):
        B=M[i:i+len(A)]
        A[rng.permutation(len(A))[:len(B)]]+=B*rng.integers(1,p,size=(len(B),1))
    A%=p
    piv=[]
    for left in range(0,A.shape[1],64):
        right=min(left+64,A.shape[1])
        rank=len(piv)
        S=A[rank:,left:right].copy()
        indices=[]
        for j in range(S.shape[1]):
            nz=np.flatnonzero(S[:,j])
            if not len(nz):continue
            h=nz[0]
            indices.append(h)
            piv.append(left+j)
            z=S[h,j:]*pow(int(S[h,j]),-1,p)%p
            S[:,j:]=(S[:,j:]-S[:,j,None]*z)%p
        width=len(indices)
        if not width:continue
        # Invert the pivot submatrix, then eliminate this entire block.
        J=piv[rank:]
        I=rank+np.array(indices)
        H=np.column_stack((A[np.ix_(I,J)],np.eye(width,dtype='int64')))
        for j in range(width):
            H[j]=H[j]*pow(int(H[j,j]),-1,p)%p
            c=H[:,j].copy();c[j]=0
            H=(H-c[:,None]*H[j])%p
        assert np.array_equal(H[:,:width],np.eye(width))
        new=mm(H[:,width:],A[I])
        A=(A-mm(A[:,J],new))%p
        empty=np.setdiff1d(np.arange(rank,rank+width),I)
        A[I[I>=rank+width]]=A[empty]
        A[rank:rank+width]=new
    assert len(piv)==906 and piv[:180]==list(range(180))
    assert np.array_equal(A[:906,piv],np.eye(906))
    free=np.setdiff1d(np.arange(1205),piv)
    N=np.zeros((1205,len(free)),dtype='int64')
    N[free]=np.eye(len(free),dtype='int64')
    N[piv]=(-A[:906,free])%p
    assert not mm(M,N).any()
    return free,N

def quotient(forms,rs):
    M,mons,idx=matrix(forms,rs)
    free,N=reduction(M)
    assert all(mons[k][0]>0 for k in free)
    assert sum(m[0]==0 for m in mons)==180
    X,Y=[N[[idx[x+u,y+1-u,a,b] for z,x,y,a,b in (mons[k] for k in free)]] for u in (1,0)]
    assert np.array_equal(mm(X,Y),mm(Y,X))
    reps=N[[idx[0,0,a,b] for a,b in ((0,0),(1,0),(0,1))]]
    return X,Y,reps

def charpoly(M):
    # Upper Hessenberg by similarity, followed by the principal determinant recurrence.
    H=M.copy()
    n=len(H)
    for j in range(n-2):
        i=j+1
        z=np.flatnonzero(H[i:,j])
        if not len(z):continue
        k=i+z[0]
        H[[i,k]]=H[[k,i]]
        H[:,[i,k]]=H[:,[k,i]]
        c=H[i+1:,j]*pow(int(H[i,j]),-1,p)%p
        H[i+1:,j:]=(H[i+1:,j:]-c[:,None]*H[i,j:])%p
        H[:,i]=(H[:,i]+H[:,i+1:]@c)%p
    assert not np.tril(H,-2).any()
    C=np.eye(n+1,dtype='int64')
    for j in range(n):
        q=1
        a=np.empty(j+1,dtype='int64')
        for k in range(j,-1,-1):
            a[k]=H[k,j]*q%p
            if k:q=q*H[k,k-1]%p
        C[j+1]=np.roll(C[j],1)-a@C[:j+1]
        C[j+1]%=p
    assert C[n,n]==1
    return C[n]

def residual(forms,F):
    points=set(); roots=[]
    for label,e in boundary.items():
        i,j,k=map(int,label)
        (a,b,c),(d,f,g)=(forms[i]-forms[j],forms[k]-forms[j])
        D=pow(int((a*f-d*b)%p),-1,p)
        x=(b*g-c*f)*D%p
        y=(c*d-a*g)*D%p
        U=forms@np.array([x,y,1])%p
        assert U[i]==U[j]==U[k]
        points.add((x,y))
        if label=="246":assert len(set(U))==7 and np.all(np.diff(U))
        for _ in range(e):
            roots.append(x)
            B=F.copy()
            for r in range(len(F)-1,0,-1):B[r-1]=(B[r-1]+x*B[r])%p
            assert B[0]==0
            F=B[1:]
    assert len(points)==9 and len(F)==279 and F[-1]==1
    return F,roots

def trim(f):
    i=np.flatnonzero(f)
    return f[:1+i[-1]] if len(i) else f[:0]

def gcd_degree(A,B):
    a,b=trim(A),trim(B)
    while len(b):
        if len(b)==1:return 0
        c=a.copy()
        k=pow(int(b[-1]),-1,p)
        for j in range(len(a)-len(b),-1,-1):
            q=c[j+len(b)-1]*k%p
            c[j:j+len(b)]=(c[j:j+len(b)]-q*b)%p
        a,b=b,trim(c)
    return len(a)-1

def degrees(F):
    n=len(F)-1
    assert n==278
    assert not gcd_degree(F,F[1:]*np.arange(1,n+1)%p)
    # Remainders of all monomials up to degree 2n-2.
    U=np.eye(2*n-1,n,dtype='int64')
    for j in range(n,2*n-1):
        row=U[j-1]
        U[j]=(np.roll(row,1)-row[-1]*F[:-1])%p
        U[j,0]=(U[j,0]-row[-1])%p
    def mul(a,b):return np.convolve(a,b)%p@U%p
    xp=U[0]
    for c in bin(p)[2:]:
        xp=mul(xp,xp)
        if c=='1':xp=mul(xp,U[1])
    power=[U[0]]
    for _ in range(1,n):power.append(mul(power[-1],xp))
    operator=np.array(power)
    t=U[1]
    lengths=[]
    for d in range(1,n+1):
        t=t@operator%p
        g=gcd_degree(F,(t-U[1])%p)
        delta=g-sum(k for k in lengths if d%k==0)
        assert delta>=0 and delta%d==0
        lengths.extend([d]*(delta//d))
        if sum(lengths)==n:break
    assert sum(lengths)==n
    return lengths

def coeffs(vectors):
    A=np.array(vectors,dtype='int64').T
    for i in range(278):
        k=i+np.flatnonzero(A[i:,i])[0]
        A[[i,k]]=A[[k,i]]
        A[i]=A[i]*pow(int(A[i,i]),-1,p)%p
        c=A[:,i].copy();c[i]=0
        A[:,i:]=(A[:,i:]-c[:,None]*A[i,i:])%p
    assert np.array_equal(A[:278,:278],np.eye(278))
    assert not A[278:].any()
    return A[:278,278:].T

def recover(r,T,Y,V,F,roots):
    for x in roots:V=(V@T-x*V)%p
    v=V[0]
    power=[v]
    for _ in range(278):power.append(power[-1]@T%p)
    assert not (F@np.array(power)%p).any()
    y,a,b=coeffs(power[:-1]+[v@Y%p,V[1],V[2]])
    n=len(F)-1
    W=np.eye(2*n-1,n,dtype='int64')
    for i in range(n,len(W)):
        W[i,1:]=W[i-1,:-1]
        W[i]=(W[i]-W[i-1,-1]*F[:-1])%p
    one,x=W[:2]
    zero=one*0
    def mul(u,v):
        return np.convolve(u%p,v%p)%p@W%p
    def inv(u):
        # Extended Euclidean elimination in F_p[t], with the multiplier
        # tracker reduced only after its degree could exceed n-1.
        g,h=F.copy(),trim(u%p)
        A,B=zero,one
        while len(h)>1:
            scale=pow(int(h[-1]),-1,p)
            for i in range(len(g)-len(h),-1,-1):
                t=g[i+len(h)-1]*scale%p
                g[i:i+len(h)]=(g[i:i+len(h)]-t*h)%p
                if i:
                    assert not B[-i:].any()
                A=(A-t*np.roll(B,i))%p
            g,h=h.copy(),trim(g)
            A,B=B,A
        assert len(h)==1
        z=B*pow(int(h[0]),-1,p)%p
        assert np.array_equal(mul(z,u),one)
        return z
    def div(u,v):return mul(u,inv(v))
    def solve(A):
        for i in range(len(A)):
            t=next(t for t in range(i,len(A)) if (A[t][i]%p).any())
            A[t],A[i]=A[i],A[t]
            z=inv(A[i][i])
            A[i]=[mul(z,w) for w in A[i]]
            for j in range(len(A)):
                if j==i:continue
                f=A[j][i]
                A[j]=[(u-mul(v,f))%p for u,v in zip(A[j],A[i])]
        for i,row in enumerate(A):
            for j in range(len(A)):
                assert np.array_equal(row[j],one if i==j else zero)
        return [row[-1] for row in A]
    A,B=div(2*y,x),inv(x)
    C,D=div(2*(b+y),x),div(a+mul(2*b+y,y),mul(x,x))
    def lower(U,A,B):
        vals=[]
        for u,v in zip(U,U[1:]):
            z=div(v-u,one+mul(u,A+mul(B,v)))
            for w in (u,v,z): assert ((one+mul(w,A+mul(B,w)))%p).any()
            assert ((one-mul(B,mul(u,z)))%p).any()
            vals.append(z)
        return vals
    U=[one*i for i in r]
    V=lower(U,A,B);Z=lower(V,C,D)
    k,m,h=solve([[one,u,mul(u,v),v] for u,v in zip(Z[:3],Z[1:4])])
    G,H=div(m-one,k),div(h,k)
    assert all(np.array_equal(w,k) for w in lower(Z,G,H))
    def back(u,v,a,b):return div(u+v+mul(a,mul(u,v)),one-mul(b,mul(u,v)))
    zz=back(Z[-1],k,G,H);vv=back(V[-1],zz,C,D);uu=back(U[-1],vv,A,B)
    assert np.array_equal(lower([Z[-1],zz],G,H)[0],k)
    assert np.array_equal(lower([V[-1],vv],C,D)[0],zz)
    assert np.array_equal(lower([U[-1],uu],A,B)[0],vv)
    # Differential of the forward recurrence in all ten coordinates.
    def forward(u,v,z,a,b,i,du,dv):
        s=mul(u,v);q=a+mul(b,z)
        den=inv(one-mul(b,s))
        return [mul(den,mu+mv+mul(q,mul(u,mv)+mul(v,mu))+
                    (s if t==i else mul(z,s) if t==i+1 else zero))
                for t,(mu,mv) in enumerate(zip(du,dv))]
    def basis(i):return [one if j==i else zero for j in range(10)]
    dU,dV,dZ=[basis(i) for i in (7,8,9)]
    J=[]
    for i in range(10):
        J.append(dU)
        if i<9:dU=forward(U[i],V[i],U[i+1],A,B,0,dU,dV)
        if i<8:dV=forward(V[i],Z[i],V[i+1],C,D,2,dV,dZ)
        if i<7:dZ=forward(Z[i],k,Z[i+1],G,H,4,dZ,basis(6))
    solve(J)
    powers=[one]
    for _ in range(277):powers.append(mul(powers[-1],uu))
    coeffs(powers)
    print('Irreducible row 79172. All 278 regular solutions, forward Jacobian rank 10, eleventh-term power rank 278.')

def main():
    if not __debug__:raise RuntimeError('Assertions required')
    rs={d:relations(d) for d in (3,4)}
    assert len(rs[3])==20 and len(rs[4])==578
    print('20 cubic and 578 quartic identities verified over the integers.',flush=True)
    for last,pattern in tests.items():
        r=prefix+(last,)
        forms=np.array([[pow(v-u,-1,p)*l%p for l in (1,u+v,u*v)] for u,v in zip(r,r[1:])])
        T,Y,V=quotient(forms,rs)
        P,roots=residual(forms,charpoly(T))
        lengths=degrees(P)
        print('Final entry',last,'rank 906, infinity 180, quotient 299, boundary 21, squarefree residual',lengths,flush=True)
        assert lengths==pattern
        if last==79172:recover(r,T,Y,V,P,roots)
    print('All four rows passed.')

if __name__=='__main__':main()
