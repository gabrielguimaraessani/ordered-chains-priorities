"""Standalone exact verifier, Python standard library only. Run without -O.
All input is treated as untrusted mathematical witness data.
Ascending coefficients. Derivatives use the six bottom equalities at FIXED raw row.
"""
from array import array
from pathlib import Path
from math import isqrt
import json,sys
if not __debug__: raise RuntimeError("Enable assertions")
p=1000003
assert sys.byteorder=='little' and array('Q').itemsize==8
assert all(p%i for i in range(2,isqrt(p)+1))
n=278
assert (n+2)*(p-1)**2 < 2**64
def trim(f):
    while f and f[-1]==0:f.pop()
    return f
def plus(a,b,c=1):
    if len(a)<len(b):a=a+[0]*(len(b)-len(a))
    return trim([(x+c*y)%p for x,y in zip(a,b)]+a[len(b):])
def minus(a,b):return plus(a,b,-1)
def scale(f,c):return trim([v*c%p for v in f])
def conv(a,b):
    if not a or not b:return []
    assert min(len(a),len(b))<=n+2
    v=int.from_bytes(array('Q',a),'little')*int.from_bytes(array('Q',b),'little')
    r=array('Q')
    r.frombytes(v.to_bytes(8*(len(a)+len(b)-1),'little'))
    return trim([x%p for x in r])
def qr(f,g):
    assert g
    r=f[:];q=[0]*max(0,len(f)-len(g)+1)
    h=pow(g[-1],-1,p)
    while len(r)>=len(g):
        i=len(r)-len(g);q[i]=r[-1]*h%p
        r[i:]=[(a-q[i]*b)%p for a,b in zip(r[i:],g)]
        trim(r)
    return q,r
def gcd(f,g):
    while g:f,g=g,qr(f,g)[1]
    return scale(f,pow(f[-1],-1,p))
def inv(a):
    u,v=G,a;b,c=[],[1]
    while v:
        q,r=qr(u,v)
        u,v=v,r
        b,c=c,minus(b,conv(q,c))
    assert len(u)==1
    w=scale(b,pow(u[0],-1,p))
    assert mul(a,w)==[1]
    return w
def mul(a,b):
    w=conv(a,b)
    if len(w)<=n:return w
    k=len(w)-n
    q=conv(w[::-1][:k],rev[:k])
    q=trim((q+[0]*k)[:k][::-1])
    r=minus(w,conv(q,G))
    assert len(r)<=n
    return r
def prod(*args):
    v=[1]
    for a in args:v=mul(v,a)
    return v
def modpow(a,d):
    v=[1]
    while d:
        if d&1:v=mul(v,a)
        a=mul(a,a);d//=2
    return v
def patterns():
    assert gcd(G,[(j*G[j])%p for j in range(1,n+1)])==[1]
    x=[0,1];xp=modpow(x,p);cols=[[1]]
    for _ in range(1,n):cols.append(mul(cols[-1],xp))
    # Kronecker packing, no carry across coordinates even in the full dot product.
    table=[int.from_bytes(array('Q',u),'little') for u in cols]
    y=x;rem=G;degs=[]
    for d in range(1,n+1):
        s=sum(a*b for a,b in zip(y,table))
        w=array('Q');w.frombytes(s.to_bytes(8*n,'little'))
        y=trim([c%p for c in w])
        r=gcd(rem,minus(y,x));l=len(r)-1
        assert l%d==0
        degs+= [d]*(l//d)
        rem,rr=qr(rem,r)
        assert not rr
        if rem==[1]:break
    assert sum(degs)==n
    return degs

def check(d):
    global G,rev
    assert d['prime']==p
    G=d['polynomial']
    assert len(G)==n+1 and G[-1]==1 and all(0<=v<p for v in G)
    rev=[1]
    for i in range(1,n):rev.append(-sum(rev[i-k]*G[n-k] for k in range(1,i+1))%p)
    assert conv(rev,G[::-1])[:n]==[1]+[0]*(n-1)
    pat=patterns()
    assert pat==d['factors']
    data=d['parameters']
    assert len(data)==10 and data['B1']==[0,1]
    assert all(len(h)<=n and all(0<=v<p for v in h) for h in list(data.values())+[d['eleventh']])
    assert all(0<v<p for v in d['prefix']) and len(d['prefix'])==10
    row=[([x],[[] for _ in range(6)]) for x in d['prefix']]+[(d['eleventh'],[[] for _ in range(6)])]
    units=data['C']
    for i in range(3):
        assert row[0][0]==data['seed'+str(i)]
        A,B=data['A'+str(i+1)],data['B'+str(i+1)]
        out=[]
        def field(x):return plus([1],mul(x,plus(A,mul(B,x))))
        for (x,dx),(z,dz) in zip(row,row[1:]):
            den=plus([1],mul(x,plus(A,mul(B,z))))
            iv=inv(den);w=mul(minus(z,x),iv)
            units=prod(units,field(x),field(z),field(w),minus([1],prod(B,x,w)))
            # den dw = dz - dx - w ((A+Bz)dx + Bx dz + x dA + xz dB)
            dy=[]
            for j in range(6):
                dd=plus(mul(plus(A,mul(B,z)),dx[j]),prod(B,x,dz[j]))
                if j==2*i:dd=plus(dd,x)
                if j==2*i+1:dd=plus(dd,mul(x,z))
                dy.append(mul(minus(minus(dz[j],dx[j]),mul(w,dd)),iv))
            out.append((w,dy))
        row=out
    assert gcd(G,units)==[1]
    assert len(row)==8 and all(w==data['C'] for w,_ in row)
    # The last row entry uses the prediction and is not included in this Jacobian.
    J=[[minus(r,s) for r,s in zip(row[i][1],row[i+1][1])] for i in range(6)]
    cache={0:[1]}
    # Laplace expansion from below by sets of columns.
    for mask in range(1,64):
        t=[];sign=1;i=6-mask.bit_count()
        for j in range(6):
            if mask&(1<<j):
                t=plus(t,mul(J[i][j],cache[mask^(1<<j)]),sign)
                sign=-sign
        cache[mask]=t
    assert gcd(G,cache[63])==[1]
    print('x9 =',d['prefix'][-1],'cycles',pat,'278 distinct B1, all exclusions, eight terminal values, fixed-input 6x6 determinant unit',flush=True)
    return pat
if __name__=='__main__':
    records=json.loads(Path(__file__).with_name('audit_fibres.json').read_text())
    assert [d['prefix'] for d in records]==[[183,718,52,98,556,445,812,976,331,j] for j in [29,37,47]]
    pats=[check(d) for d in records]
    assert pats==[[1,2,3,272],[1,3,13,63,198],[2,6,11,14,61,88,96]]
    print('Three residue algebras passed. 834 geometric points over three different prefixes.')
