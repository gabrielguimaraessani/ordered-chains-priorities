"""Run from a clean extracted tree using python -B verify.py [--full]."""
import argparse
from pathlib import Path
import sys,subprocess,zipfile,tempfile,hashlib
root=Path(__file__).resolve().parent
def invoke(name,*args,std=False):
    path=root/name
    print('Running',name,flush=True)
    result=subprocess.run([sys.executable,'-ISB' if std else '-B',path.name,*args],cwd=path.parent,capture_output=True,text=True)
    if result.returncode:
        print(result.stdout,result.stderr);result.check_returncode()
    print(result.stdout.strip().splitlines()[-1],flush=True)
    return result.stdout
def match(log,actual):
    assert (root/log).read_text().strip()==actual.strip(),log
if __name__=='__main__':
    if not __debug__:raise RuntimeError("Enable assertions")
    parser=argparse.ArgumentParser()
    parser.add_argument('--full',action='store_true')
    args=parser.parse_args()
    if (root/'SHA256SUMS').exists():
        for line in (root/'SHA256SUMS').read_text().splitlines():
            digest,file=line.split('  ',1)
            assert hashlib.sha256((root/file).read_bytes()).hexdigest()==digest,file
        print('Checksums passed.',flush=True)
    match('descent/base.log',invoke('descent/seven_real.py')+invoke('descent/elliptic.py'))
    match('descent/chart.log',invoke('descent/chart.py'))
    match('descent/identities.log',invoke('descent/identities.py'))
    match('check278/residual.log',invoke('check278/residual.py',std=True))
    if args.full:
        match('check278/replay.log',invoke('check278/numrank.py')+invoke('check278/boundary.py',std=True))
        with tempfile.TemporaryDirectory() as tmp:
            with zipfile.ZipFile(root/'background/rank-57.zip') as z:z.extractall(tmp)
            tar=Path(tmp)/'rank-57'
            for a in ('lines','variation'):
                actual=invoke(f'audit/{a}.py',str(tar))
                assert actual.splitlines()[-1]==(root/f'audit/{a}.log').read_text().splitlines()[-1]
            invoke('background/contraction.py',str(tar/'rank/period'))
    print('Selected computations passed. Review the mathematical steps separately.')
