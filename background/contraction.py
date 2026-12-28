"""Verify one contraction rank of the previous infinitesimal certificate."""
from pathlib import Path
import sys
if not __debug__:
    raise RuntimeError('Enable assertions')
if len(sys.argv)!=2:
    raise SystemExit('Use python -B contraction.py PATH_TO_PREVIOUS_PERIOD_DIRECTORY')
sys.path.insert(0,str(Path(sys.argv[1]).resolve()))
import vari
previous=vari.prove
def check(matrices):
    previous(matrices)
    H=vari.Mat([[int(A[i,0]) for i in range(321)] for A in matrices[:6]],vari.p)
    print("Rank of the six contracted matrices",H.rank())
    assert H.rank()==6
    B=vari.Mat([[int(H[i,j]) for j in range(6)] for i in range(6)],vari.p)
    print('First six columns',B.tolist())
    print('Minor',int(B.det()))
    assert B.det()
vari.prove=check
vari.run()
