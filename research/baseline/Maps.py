from Field import step
import numpy as np,pandas as pd,matplotlib.pyplot as plt
from scipy.ndimage import convolve
z=np.exp(2j*np.pi*np.random.default_rng(20261225).random((1,64,64)))
fig,axs=plt.subplots(2,3,figsize=(8,5.2),layout='constrained')
for row,d in enumerate([4,8]):
 f=z.copy()
 for i in range(1000):f=step(f,d)
 p=axs[row,0].imshow(.8*f[0].imag,cmap='RdBu_r',vmin=-.8,vmax=.8,interpolation='nearest')
 axs[row,0].set_ylabel(str(d)+' neighbors',fontsize=11)
 for col,w in enumerate([np.ones((3,3)),np.array([[0,1,0],[1,1,1],[0,1,0]])],1):
    m=np.zeros((64,64))
    for t in np.arange(16)*np.pi/16:
        q=.8*(f[0]*np.exp(1j*t)).imag
        avg=lambda x:convolve(x,w/w.sum(),mode='wrap')
        x,y=avg(np.sqrt(1+q)),avg(np.sqrt(1-q))
        m+=np.abs((x*x-y*y)/(x*x+y*y))/16
    r=axs[row,col].imshow(m,cmap='viridis',vmin=0,vmax=.5,interpolation='nearest')
    print(d,col,m.min(),m.max(),m.mean())
for ax in axs.flat:ax.set_xticks([]);ax.set_yticks([])
for ax,l in zip(axs[0],['Signed contrast q','Box imbalance','Cross imbalance']):ax.set_title(l)
fig.colorbar(p,ax=axs[:,0],orientation='horizontal',shrink=.85,ticks=[-.8,0,.8])
fig.colorbar(r,ax=axs[:,1:],orientation='horizontal',shrink=.65)
fig.savefig('maps.png',dpi=230)
