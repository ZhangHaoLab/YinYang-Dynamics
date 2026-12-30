"""Independent lattice verification. Run in folder with copies of allocation.csv, roots.csv and audit.csv."""
from pathlib import Path
import numpy as np, pandas as pd
base=Path(".")
def roll(x,i,j): return np.roll(x,(i,j),(-2,-1))
edges=[(1,0),(-1,0),(0,1),(0,-1),(1,1),(-1,-1),(1,-1),(-1,1)]
def evolve(init,d):
    # Eq 15 directly on real angles, no complex update from Field.py.
    p=init.copy()
    for n in range(1000):
        p+=.8/d*sum(np.sin(p-roll(p,i,j)) for i,j in edges[:d])
    return p
def mass(x):return np.abs(x).sum(axis=tuple(range(1,x.ndim)))
def partitions(u):
    total=mass(u); end=abs(u.sum((1,2)))
    m=np.zeros((len(u),4))
    for x in range(2):
        for y in range(2):
            q=roll(u,x,y).reshape(-1,32,2,32,2)
            block=mass(q.sum((2,4)))
            for axis in (2,4):
                pair=mass(q.sum(axis))
                m+=np.column_stack((total-pair,pair-block,block-end,end))/total[:,None]/8
    return m
def sums(a):
    plus=a+sum(roll(a,*e) for e in edges[:4])
    return (plus+sum(roll(a,*e) for e in edges[4:]))/9,plus/5
def means(p):
    offsets=np.arange(16)*np.pi/16
    m=np.zeros((len(p),4));means=[]
    for t in offsets:
        q=.8*np.sin(p+t)
        x,y=np.sqrt(1+q),np.sqrt(1-q)
        m+=partitions(x-y)/len(offsets)
        means.append([*sums(x),*sums(y)])
    a,b,c,d=np.stack(means,axis=1)
    def curve(l):
        if type(l)==np.ndarray:l=l[None,:,None,None]
        x=(1-l)*a+l*b;y=(1-l)*c+l*d
        return np.mean(abs(x*x-y*y)/(x*x+y*y),axis=(0,2,3))
    return m,curve
if __name__=="__main__":
    A=[];B=[]
    for seed in [20261225,310109]:
        init=2*np.pi*np.random.default_rng(seed).random((12,64,64))
        curves=[]
        for d in [4,8]:
            p=evolve(init,d)
            m,f=means(p)
            curves.append(f)
            A.extend([[seed,d,i,*row] for i,row in enumerate(m)])
            print(seed,d,m.mean(0),flush=True)
        def gap(l):return curves[1](l)-curves[0](l)
        lo=np.full(12,.35);hi=np.full(12,.36)
        assert min(gap(lo))>0>max(gap(hi))
        for n in range(21):
            mid=(lo+hi)/2
            pos=gap(mid)>0
            lo=np.where(pos,mid,lo);hi=np.where(pos,hi,mid)
        B.extend([[seed,i,*row] for i,row in enumerate(zip((lo+hi)/2,gap(0),gap(1),gap(5/14)))])
    a=pd.read_csv(base/'allocation.csv')
    m=pd.DataFrame(A,columns=a.columns)
    r=pd.DataFrame(B,columns=['seed','trial','bisect','box_gap','cross_gap','ideal_gap'])
    r=r.merge(pd.read_csv(base/'roots.csv'),on=['seed','trial'],validate='one_to_one')
    r['delta']=r.bisect-r.interpolated
    m.to_csv('recalculated.csv',index=False);r.to_csv('bisected.csv',index=False)
    keys=['seed','degree','trial']
    print('Largest fraction error:',(m.set_index(keys)-a.set_index(keys)).abs().max().max())
    print('Largest crossing error:',abs(r.delta).max())
    print(r.groupby('seed').mean().to_string())
    print('Signs confirmed:', ((r.box_gap>0)&(r.cross_gap<0)&(r.ideal_gap<0)).sum())
