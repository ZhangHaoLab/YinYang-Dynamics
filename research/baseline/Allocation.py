"""Use exactly the 24 paired fields of the window experiment.
Each offset has two nested trees, across columns first and across rows first.
Summing translated blocks and dividing by block size averages all origins."""
from Field import step
import numpy as np, pandas as pd
rows=[]
for seed in (20261225,310109):
 init=np.exp(2j*np.pi*np.random.default_rng(seed).random((12,64,64)))
 for d in (4,8):
  z=init.copy()
  for _ in range(1000):z=step(z,d)
  def mass(v):return abs(v).sum(axis=(1,2))
  m=np.zeros((12,4))
  for a in np.arange(16)*np.pi/16:
   q=.8*(z*np.exp(1j*a)).imag
   u=np.sqrt(1+q)-np.sqrt(1-q)
   h=u+np.roll(u,1,2)
   v=u+np.roll(u,1,1)
   box=h+np.roll(h,1,1)
   base=mass(u)
   after_pair=(mass(h)+mass(v))/4
   after_box=mass(box)/4
   root=abs(u.sum((1,2)))
   values=np.column_stack((base-after_pair,after_pair-after_box,after_box-root,root))/base[:,None]
   assert np.all(values>=-1e-12) and np.max(abs(values.sum(1)-1))<1e-12
   m+=values/16
  for i,line in enumerate(m):rows.append([seed,d,i,*line])
tab=pd.DataFrame(rows,columns=['seed','degree','trial','pair','square','larger','remaining'])
tab.to_csv('allocation.csv',index=False)
print(tab.groupby('degree').mean().iloc[:,2:].to_string())
print(tab.groupby('degree').pair.agg(['min','max']))
