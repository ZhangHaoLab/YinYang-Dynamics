"""Export the legacy Matplotlib panels directly to PDF, keeping text editable."""
from pathlib import Path
import sys, runpy,os,shutil
import matplotlib
matplotlib.use("Agg")
from matplotlib.figure import Figure
import matplotlib.pyplot as plt
base=Path(__file__).resolve().parent
out=base/'figures'
out.mkdir(exist_ok=True)
os.chdir(base/'baseline')
sys.path.insert(0,str(Path.cwd()))
ids=dict(unit='01',rotary='02',probes='03',tree='04',patterns='05',
         profiles='06',maps='07',zoom='08',readout='A1')
save=Figure.savefig
def export(fig,name,*a,**kw):
    tag=Path(name).stem
    if tag in ids:
        matplotlib.rcParams['pdf.fonttype']=42
        kw['dpi']=600
        save(fig,out/('Fig'+ids[tag]+'.pdf'),*a,**kw)
Figure.savefig=export
for script in ['Unit','Rotary','ProbesFigure','Hierarchy','figs','Primary','Maps','Zoom']:
    with plt.rc_context():
        runpy.run_path(script+'.py',run_name='__main__')
        plt.close('all')
for tag in ['09','10']:
    name='Fig'+tag+'.pdf'
    shutil.copy2(base/'new'/name,out/name)
assert len(list(out.glob('Fig*.pdf')))==11
