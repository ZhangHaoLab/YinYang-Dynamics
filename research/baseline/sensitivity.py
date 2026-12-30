"""One control on the same fields, with a different signed variable only."""
import numpy as np, pandas as pd
from independent import evolve, partitions
rows=[]
for seed in [20261225,310109]:
    init=2*np.pi*np.random.default_rng(seed).random((12,64,64))
    for degree in (4,8):
        p=evolve(init,degree)
        alt=np.mean([partitions(.8*np.sin(p+t*np.pi/16)) for t in range(16)],axis=0)
        rows.extend([[seed,degree,i,*v] for i,v in enumerate(alt)])
r=pd.DataFrame(rows,columns=['seed','degree','trial','pair','square','larger','remaining'])
cmp=r.merge(pd.read_csv('recalculated.csv'),on=['seed','degree','trial'],suffixes=('_q','_u'))
cmp['difference_pp']=100*(cmp.pair_u-cmp.pair_q)
cmp.to_csv('contrast_control.csv',index=False)
print(cmp.groupby('degree')[['pair_q','pair_u','difference_pp']].mean())
print(cmp.groupby('degree').difference_pp.agg(['min','max']))
