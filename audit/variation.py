"""Rauch sums with the two cusps kept in the original u-coordinate."""
from lines import *
assert __debug__

def run():
    H=pm.getH()
    G=vari.adj(H)
    cols,names,_,speeds,free=marks.mark_columns(H,G)
    M,Y,W,C=pm.critical(H)
    E=vari.evaluation(G,M,Y)
    V=pm.rates(Y,M)
    ell=vari.fixed_centres(M,C)
    cusp_terms=[]
    for name,eq in marks.centres():
        if name not in ('147','036'):continue
        a,b,ad,_=centre_motion(eq)
        co=H.compose(u+a,v+b).to_dict()
        def form(k):
            return P([int(co.get((k-j,j),0)) for j in range(k+1)],p)
        f=form(3)
        z=int(f.gcd(f.derivative()).roots()[0][0])
        d=int(f.derivative().derivative()(z))*int(form(4)(z))%p
        g=Mat([cols[names.index(name+'free_0')]],p)
        assert ad==[int(r(a)) for r in ell]
        cusp_terms.append((ad,pow(d,-1,p)*(g.transpose()*g)))
    assert len(cusp_terms)==2
    def pairing(weight):
        return E*vari.hankel(weight*W%M,M)*E.transpose()
    matrices=[]
    for i,w in enumerate(V):
        ordinary=pairing(w)
        cusp=sum((ad[i]*t for ad,t in cusp_terms),Mat(321,321,p))
        total=ordinary+cusp
        assert total==pairing(w-ell[i])
        assert total.rank()==321
        matrices.append(total)
        print('x',i,'first ordinary',ordinary[0,0],'cusps',cusp[0,0],'total',total[0,0],'rank',total.rank(),flush=True)
    for k in range(3):
        assert sum((pow(r,k,p)*B for r,B in zip(row,matrices)),Mat(321,321,p))==Mat(321,321,p)
    assert Mat([B.entries() for B in matrices],p).rank()==6
    assert [int(matrices[i][0,0]) for i in (0,8)]==[6808,45066]
    print('PASS. All 9 unadjusted sums including cusps agree with the frozen-cusp sums.')
if __name__=='__main__':run()
