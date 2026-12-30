import numpy as np,pandas as pd
from Field import step
from scipy.ndimage import convolve
# Exact same fields used in Field.py. Only relative phases enter this control.
z=np.exp(2j*np.pi*np.random.default_rng(20261225).random((12,64,64)))
weights={'square':np.ones((3,3)), 'cross':np.array([[0,1,0],[1,1,1],[0,1,0]]),'binomial':np.outer([1,2,1],[1,2,1]),'wide':np.ones((2,3)), 'tall':np.ones((3,2))}
rows=[]
for d in [4,8]:
 f=z.copy()
 for k in range(1000):f=step(f,d)
 for name,w in weights.items():
    m=np.zeros((12,2))
    for t in np.arange(16)*np.pi/16:
        q=.8*(f*np.exp(1j*t)).imag
        avg=lambda a:convolve(a,(w/w.sum())[None],mode='wrap')
        x,y=avg(np.sqrt(1+q)),avg(np.sqrt(1-q))
        m+=np.array([np.abs((x*x-y*y)/(x*x+y*y)).mean((1,2)),np.abs(avg(q)).mean((1,2))]).T/16
    print(d,name,m.mean(0),flush=True)
    for i,(a,b) in enumerate(m):rows.append([d,name,i,a,b])
df=pd.DataFrame(rows,columns=['d','kernel','seed','eta','Q'])
assert np.allclose(df[df.kernel=='square'].eta,pd.read_csv('scales.csv').query('step==1000').eta3)
df.to_csv('kernel.csv',index=False)
