"""Selective direction decisions using raw outer depths. See Section A8.2."""
import numpy as np
import pandas as pd
from statistics import NormalDist
d=pd.read_csv('example_bounded2.csv')
near=(d.U.abs()/d['T']<.05)
diff=d.eplus-d.eminus
sigma=.01
z=NormalDist().inv_cdf(.975)
threshold=z*np.sqrt(2)*sigma
out=[]
for label,m in [('all',d['T']>0),('near',near),('away',~near)]:
    call=m&(diff.abs()>threshold)
    wrong=call&(diff*d.U<0)
    out.append([label,threshold,m.sum(),call.sum(),wrong.sum(),call.sum()/m.sum(),wrong.sum()/m.sum(),wrong.sum()/call.sum()])
df=pd.DataFrame(out,columns='group cutoff n decisions wrong coverage wrong_per_input wrong_per_decision'.split())
df.to_csv('sign.csv',index=False)
print(df.to_string(index=False))
