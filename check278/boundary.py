"""Exact symbolic proof of the 20+1 boundary conditions. Standard library only."""
from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement
from math import gcd, isqrt

COUNTS = {'135':1,'357':1,'146':2,'247':2,'246':2,'147':3,'234':3,'345':3,'456':3}


def identities(d):
    """A basis for every standard bracket block over Q, using integer elimination."""
    blocks = defaultdict(list)
    for w in combinations_with_replacement(list(combinations(range(8),2)),d):
        if all(l[1] <= r[1] for l,r in zip(w,w[1:])):
            blocks[tuple(sorted(sum(w,())))].append(w)
    for words in blocks.values():
        if len(words) == 1:
            continue
        piv = {}
        width = 7*d+1
        for i,w in enumerate(words):
            coeff = Counter({0:1})
            for a,b in w:
                old,coeff = coeff,Counter()
                for t,k in old.items():
                    coeff[t+a] += k
                    coeff[t+b] -= k
            row = [coeff[t] for t in range(width)] + [int(i==j) for j in range(len(words))]
            for j in range(width):
                if row[j]:
                    if j not in piv:
                        piv[j] = row
                        break
                    p = piv[j]
                    row = [p[j]*a-row[j]*b for a,b in zip(row,p)]
                    g = gcd(*row)
                    row = [a//g for a in row]
            else:
                assert row[width+i] and not any(row[:width])
                yield {word:k for k,word in zip(row[width:],words) if k}


# Variable 1 represents b, variable i+2 represents the free edge x_i.
# A minus sign negates a variable. None is a zero homogeneous pair.
# Integer zero represents the affine point zero, needed only in the jet.
def pattern(code):
    z = set(map(int,code))
    return [None if i in z and i+1 in z else
            1 if i in z else -1 if i+1 in z else i+2 for i in range(8)]


def expansion(rel,Y):
    """Sparse multivariate polynomials. A tuple of labels denotes their product."""
    result = Counter()
    for w,coeff in rel.items():
        term = {():coeff}
        for a,b in w:
            # Every word in the block has the same multiset of endpoints.
            if Y[a] is None or Y[b] is None:
                return {}
            r = Counter()
            for mon,k in term.items():
                for x,eps in ((Y[a],1),(Y[b],-1)):
                    if x:
                        r[tuple(sorted(mon+(abs(x),)))] += eps*k*(1 if x>0 else -1)
            term = r
        result.update(term)
    return {m:k for m,k in result.items() if k}


def times(poly,x):
    return {tuple(sorted(m+(x,))):k for m,k in poly.items()}


def in_span(polys,generators):
    """Check exact membership via unique monomials of the proposed generators."""
    pivots = []
    for i,g in enumerate(generators):
        pivot = next(m for m,k in g.items() if abs(k)==1 and all(
            m not in h for j,h in enumerate(generators) if i!=j))
        pivots.append(pivot)
    for f in polys:
        z = Counter(f)
        for g,m in zip(generators,pivots):
            multiple = z[m]*g[m]
            for term,k in g.items():
                z[term] -= multiple*k
        assert not any(z.values())


def check_factors(R):
    for code,count in COUNTS.items():
        Y = pattern(code)
        C,Q = [[p for rel in R[d] if (p:=expansion(rel,Y))] for d in (3,4)]
        if count <= 2:
            assert all(m.count(1)>=count for p in C+Q for m in p)
            reason = 'factor b^'+str(count)
        elif code in ('234','456'):
            assert not C and len(Q)==2
            reason = 'only two quartics survive'
        else:
            assert code in ('147','345')
            if code=='147':
                G = {(1,1,4):1,(1,1,7):-1}
            else:
                G = {(1,1,2):1,(1,1,3):-1,(2,8,9):-1,(3,8,9):1,
                     (2,3,8):1,(2,3,9):-1,(1,1,8):-1,(1,1,9):1}
            in_span(C,[G])
            in_span(Q,[times(G,x) for x in sorted(set(abs(a) for a in Y if a))])
            reason = 'explicit common cubic'
        print(code, 'nonzero cubics/quartics',len(C),len(Q),reason,
              'rank <=',5-count)
    # Here variable 1 represents the path coordinate s. The two free
    # endpoints (variables 2,9) are still independent indeterminates.
    Y = [2,-1,1,0,0,-1,1,9]
    for d in (3,4):
        assert all(m.count(1)>=2 for rel in R[d] for m in expansion(rel,Y))
    print('246 value and derivative vanish for independent endpoint variables.')
    assert sum(COUNTS.values())+1==21


def positions(p,prefix,chart):
    """Use homogeneous cross products. Chart 2 means Z=1, chart 0 means X=1."""
    def sub(x,y):
        return tuple((a-b)%p for a,b in zip(x,y))
    def dot(x,y):
        return sum(a*b for a,b in zip(x,y))%p
    def cross(x,y):
        return tuple((x[i-2]*y[i-1]-x[i-1]*y[i-2])%p for i in range(3))
    U = [tuple(k*pow(b-a,-1,p)%p for k in (1,a+b,a*b))
         for a,b in zip(prefix,prefix[1:])]
    pts = []
    for code in COUNTS:
        i,j,k = map(int,code)
        q = cross(sub(U[i],U[j]),sub(U[k],U[j]))
        q = tuple(x*pow(q[chart],-1,p)%p for x in q)
        vals = [dot(u,q) for u in U]
        assert vals[i]==vals[j]==vals[k]
        if code=='246':
            assert len(set(vals))==7 and all(a!=b for a,b in zip(vals,vals[1:]))
        pts.append(q)
    assert len(set(pts))==9
    print(p, 'last',prefix[-1], 'chart', 'XYZ'[chart], 'nine transverse, distinct centres, 246 units')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions.')
    R = {d:list(identities(d)) for d in (3,4)}
    assert (len(R[3]),len(R[4]))==(20,578)
    print('Independent integer identities',len(R[3]),len(R[4]))
    check_factors(R)
    for p,start,lasts,chart in [
        (100003,[66347,46495,50915,68802,87177,56834,93690,47655,71545],
         [79168,79169,79170,79172],2),
        (1000003,[183,718,52,98,556,445,812,976,331],[29,37,47],0)]:
        assert all(p%d for d in range(2,isqrt(p)+1))
        for last in lasts:
            positions(p,start+[last],chart)
    print('Verified the 20 evaluations and one jet as lower bounds on boundary length.')
