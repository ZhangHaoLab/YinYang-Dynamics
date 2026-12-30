from Field import step
import numpy as np,pandas as pd
from scipy.ndimage import convolve
rows=[]
i,j=np.indices((3,3))
w=np.array([[1,2,1],[2,2,2],[1,2,1]])/14
for seed in [20261225,310109]:
 z=np.exp(2j*np.pi*np.random.default_rng(seed).random((12,64,64)))
 for d in [4,8]:
    f=z.copy()
    for k in range(1000):f=step(f,d)
    # best local phase fit to ideal alternating patterns, with an arbitrary phase origin
    kernels=[(-1.)**(i+j)] if d==4 else [(-1.)**i,(-1.)**j]
    score=np.maximum.reduce([abs(convolve(f,x[None]/9,mode='wrap')) for x in kernels])
    # compare against ideal mode at the same offset-averaged amplitude
    eta=np.zeros(f.shape);ideal=0
    for theta in np.arange(64)*np.pi/64:
        q=.8*(f*np.exp(1j*theta)).imag
        a,b=[convolve(np.sqrt(1+sign*q),w[None],mode='wrap')**2 for sign in (1,-1)]
        eta+=abs(a-b)/(a+b)/64
        v=.8*np.sin(theta);c=v/(1+np.sqrt(1-v*v))/7
        ideal+=2*abs(c)/(1+c*c)/64
    for h in [.90,.95,.98]:
        mask=score<h
        for n in range(12):
            r=eta[n]-ideal
            rows.append([seed,n,d,h,ideal,mask[n].mean(),np.mean(r*mask[n]),np.mean(r*(~mask[n]))])
p=pd.DataFrame(rows,columns=['seed','trial','d','cut','ideal','fraction','low','high'])
p.to_csv('residual.csv',index=False)
print(p.groupby(['cut','d']).mean().to_string())
