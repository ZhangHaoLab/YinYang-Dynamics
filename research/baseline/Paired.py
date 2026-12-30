"""Reconstruct the within-field differences for Table 4 and check Table 3."""
from fractions import Fraction as F
import numpy as np
import pandas as pd
import math
# Coordinates (x,y). The alternating stripe sign changes with column x.
kernels = {'box':np.ones((3,3),int),'cross':np.array([[0,1,0],[1,1,1],[0,1,0]]),
           'taper':np.outer([1,2,1],[1,2,1]),'wide':np.ones((2,3),int),'tall':np.ones((3,2),int)}
expected = [(F(1,9),F(1,3)),(F(3,5),F(1,5)),(0,0),(0,F(1,3)),(0,0)]
for (name,k),target in zip(kernels.items(),expected):
    y,x = np.indices(k.shape)
    response = tuple(F(abs(int((k*sign).sum())),int(k.sum())) for sign in ((-1)**(x+y),(-1)**x))
    print(name,*response)
    assert response==target
df=pd.read_csv('allocation.csv')
g=df.pivot(index=['seed','trial'],columns='degree',values='pair')
out=pd.DataFrame({'four_pct':100*g[4],'eight_pct':100*g[8],'gap_pp':100*(g[4]-g[8])})
assert len(out)==24 and (out.gap_pp>0).all()
out.to_csv('paired_effects.csv')
print('Pairing gap, percentage points (four minus eight)')
print(out.gap_pp.describe().to_string())
assert round(out.gap_pp.mean(),2)==57.90
assert round(out.gap_pp.std(),2)==1.50
# Detector response approaches zero while the absolute difference grows.
for n in (1,10,100,1000):
    t=n*n
    for h,a in [(0,0),(1,0),(1,1),(5,-3)]:
        def reading(u):
            r=F(abs(u+a),t+h)
            return 2*r/(1+r*r)
        assert max(reading(0),reading(n))<=2*F(n+abs(a),t+h)
print("Large-scale examples verified.")
