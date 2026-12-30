"""Verify the paired crossing conclusions, Table 4 and the partition formula."""
import numpy as np,pandas as pd
q=pd.read_csv('allocation.csv')
cols=['pair','square','larger','remaining']
assert len(q)==48 and not q.duplicated(['seed','degree','trial']).any()
assert np.allclose(q[cols].sum(axis=1),1) and (q[cols]>=0).all().all()
print((100*q.groupby('degree')[cols].mean()).round(3))
a=pd.read_csv('audit.csv')
assert len(a)==24 and (a.eta128<a.phase_root).all() and (a.phase_root<5/14).all()
assert (abs(a.eta128-a.eta16)<9e-6).all()
assert (abs(a.interpolated-a.eta16)<1e-6).all()
g=pd.read_csv('sweep.csv').groupby(['seed','trial'])
assert len(g)==24
for _,v in g:
 d=(v.eta8-v.eta4).to_numpy()
 assert d[0]>0>d[-1] and np.count_nonzero(d[1:]*d[:-1]<0)==1
print(a.groupby('seed').interpolated.mean())
# Check optimized pooling against an explicit enumeration of disjoint trees.
rng=np.random.default_rng(42)
for side in (2,4,8,64):
 u=rng.normal(size=(side,side))
 pair=[];block=[]
 for i in range(2):
  for j in range(2):
   w=np.roll(u,(i,j),axis=(0,1)).reshape(side//2,2,side//2,2)
   block.append(abs(w.sum((1,3))).sum())
   for axis in (1,3):pair.append(abs(w.sum(axis)).sum())
 h=u+np.roll(u,1,1)
 v=u+np.roll(u,1,0)
 assert np.isclose(np.mean(pair),(abs(h).sum()+abs(v).sum())/4)
 assert np.isclose(np.mean(block),abs(h+np.roll(h,1,0)).sum()/4)
print('All checks passed.')
