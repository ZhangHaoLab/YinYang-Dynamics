"""Run the research workflow in an isolated copy, leaving the archive unchanged."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import mkdtemp

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / 'research'

def run(folder, script, *args):
    print(f'Running {folder.name}/{script}', *args, flush=True)
    subprocess.run([sys.executable, script, *args], cwd=folder, check=True,
                   env=dict(os.environ, MPLBACKEND='Agg', PYTHONUTF8='1'))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=['verify','check','figures','extended'], default='figures', nargs='?')
    parser.add_argument('--workers', type=int, default=1)
    args = parser.parse_args()
    if args.workers < 1:
        parser.error('workers must be positive')
    run(SOURCE, 'verify_files.py')
    if args.mode == 'verify':
        return
    parent = ROOT / 'runs'
    parent.mkdir(exist_ok=True)
    work = Path(mkdtemp(prefix=args.mode+'-', dir=parent)) / 'research'
    print('Working copy:', work, flush=True)
    shutil.copytree(SOURCE, work)
    new = work / 'new'
    if args.mode == 'extended':
        run(new,'lattice.py',str(args.workers))
        run(new,'edges.py')
        run(new,'noise.py')
    for name in ['sign','predict','check']:
        run(new,name+'.py')
    for name in ['Check','Paired','EulerChecks','nested','References','bridge','analytic','independent']:
        run(work/'baseline',name+'.py')
    if args.mode != 'check':
        run(new,'plots.py')
        run(work,'export_figures.py')
        for tag in [f'{i:02}' for i in range(1,11)]+['A1']:
            if not (work/'figures'/f'Fig{tag}.pdf').read_bytes().startswith(b'%PDF-'):
                raise ValueError(tag)
        print('PDFs:',work/'figures')
    print('Completed:',args.mode)

if __name__ == '__main__':
    main()
