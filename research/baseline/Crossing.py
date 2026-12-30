"""Kernel interpolation on matched periodic lattices, including a fresh 12-field set."""
import numpy as np,pandas as pd, matplotlib.pyplot as plt
from Field import step
from scipy.ndimage import convolve
grid=np.sort(np.r_[np.arange(101)/100, np.arange(3501,3600)/10000, 5/14])
def calc(z,d):
    for _ in range(1000):z=step(z,d)
    m=np.zeros((len(z),len(grid)))
    for offset in np.arange(16)*np.pi/16:
        q=.8*(z*np.exp(1j*offset)).imag
        a=np.stack([np.sqrt(1+q),np.sqrt(1-q)])
        box=convolve(a,np.ones((1,1,3,3))/9,mode='wrap')
        delta=convolve(a,np.array([[[[0,1,0],[1,1,1],[0,1,0]]]])/5,mode='wrap')-box
        for i,l in enumerate(grid):
            x,y=(box+l*delta)**2
            m[:,i]+=np.mean(np.abs((x-y)/(x+y)),axis=(1,2))/16
    return m
rows=[];roots=[]
for idx,seed in enumerate([20261225,310109]):
    z=np.exp(2j*np.pi*np.random.default_rng(seed).random((12,64,64)))
    a,b=[calc(z,d) for d in (4,8)]
    if not idx:
        saved=pd.read_csv('kernel.csv')
        for d,v in [(4,a),(8,b)]:
            for j,name in [(0,'square'),(-1,'cross')]:
                assert np.allclose(v[:,j],saved[(saved.d==d)&(saved.kernel==name)].eta)
    for i,v in enumerate(b-a):
        jj=np.flatnonzero(v[:-1]*v[1:]<0)
        assert len(jj)==1
        j=jj[0];root=grid[j]+(grid[j+1]-grid[j])*v[j]/(v[j]-v[j+1])
        roots.append([seed,i,grid[j],grid[j+1],root])
        for h,l in enumerate(grid):rows.append([seed,i,l,a[i,h],b[i,h]])
    v=np.array(roots)[-12:,-1];print(seed,v.min(),v.mean(),v.max(),flush=True)
p=pd.DataFrame(rows,columns=['seed','trial','lambda','eta4','eta8'])
p.to_csv('sweep.csv',index=False)
pd.DataFrame(roots,columns=['seed','trial','lower','upper','interpolated']).to_csv('roots.csv',index=False)
fig,ax=plt.subplots(1,2,figsize=(8,3.25),layout='constrained')
for y,col,name in [(1/9-32*grid/45,'#14395d','Checkerboard'),(-1/3+8*grid/15,'#af392e','Stripes')]:
    ax[0].plot(grid,abs(y),color=col,label=name,lw=2)
p['diff']=p.eta8-p.eta4
for seed,c,name in [(20261225,'#14395d','Original'),(310109,'#db8928','New fields')]:
    v=p[p.seed==seed].groupby('lambda')['diff']
    ax[1].plot(grid,v.mean(),color=c,label=name,lw=1.9,ls='--' if seed==310109 else '-')
    ax[1].fill_between(grid,v.min().to_numpy(),v.max().to_numpy(),color=c,alpha=.18)
ax[1].axhline(0,c='gray',lw=.8)
for j,title in enumerate(['a   Ideal patterns','b   Simulated fields']):
    a=ax[j];a.set_title(title,loc='left',fontsize=11);a.set_xlabel('Cross weight λ');a.axvline(5/14,c='#008475',ls=':',lw=1.6,label='5/14');a.set_xlim(0,1);a.legend(fontsize=8);a.spines[['top','right']].set_visible(False)
ax[0].set_ylabel('Absolute signed weight');ax[1].set_ylabel('Imbalance difference (eight − four)')
fig.savefig('crossing.png',dpi=260)
