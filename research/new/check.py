"""Independent checks: real angle evolution, explicit partitions, corner cases."""
import numpy as np,pandas as pd
from itertools import product
from pathlib import Path
df=pd.read_csv('fields.csv')
g=pd.read_csv('grid.csv')
assert len(df)==1920 and len(g)==60 and len(g[g.step>0])==48
assert not df.duplicated(['L','field','degree','step','K']).any()
assert np.allclose(df[['pair','square','larger','remaining']].sum(axis=1),1)
assert (g[g.step>0][['positive','reverse']]==16).all().all()
assert (g[g.step==0].delta==0).all()
def roll(a,i,j):return np.roll(a,(i,j),axis=(0,1))
edges=[(1,0),(0,1),(-1,0),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1)]
deltas=[]
for L,K in [(32,.2),(64,.8),(128,1.)]:
    angles=2*np.pi*np.random.default_rng(np.random.SeedSequence([9212026,L,0])).random((L,L))
    for d in [4,8]:
        p=angles.copy()
        for _ in range(100):
            p+=K/d*sum(np.sin(p-roll(p,*e)) for e in edges[:d])
        vals=[]
        for a in np.arange(16)*np.pi/16:
            q=.8*np.sin(p+a)
            x,y=np.sqrt(1+q),np.sqrt(1-q)
            u=x-y; S=abs(u).sum()
            P=[]
            for i,j,ax in product(range(2),range(2),[1,3]):
                v=roll(u,i,j).reshape(L//2,2,L//2,2)
                P.append(1-abs(v.sum(axis=ax)).sum()/S)
            def depth(d):
                A=x+sum(roll(x,*e) for e in edges[:d]);B=y+sum(roll(y,*e) for e in edges[:d])
                return (abs(A*A-B*B)/(A*A+B*B)).mean()
            vals.append([np.mean(P),depth(8),depth(4)])
        ref=df[(df.L==L)&(df.K==K)&(df.step==100)&(df.degree==d)&(df.field==0)]
        delta=abs(ref[['pair','box','cross']].values[0]-np.mean(vals,axis=0))
        deltas.extend(delta)
print('6 real-angle checks at step 100, max error:',max(deltas))
assert max(deltas)<1e-9
for a,b,beta in product([.01,.2,1.,4.],[.01,.3,1.,2.],[0,.25,.5,.75]):
    E=np.mean([min(a*(1+i*beta),b*(1+j*beta)) for i,j in product([-1,1],repeat=2)])
    p=min(a,b)-max(0,(1+beta)*min(a,b)-(1-beta)*max(a,b))/4
    assert abs(E-p)<1e-14
print('All 64 two-site gain expectations checked.')
e=pd.read_csv('edges.csv')
assert np.allclose(e.pair+e.same+e.mismatch,1)
assert e.exact_MAE.max()<1e-13
a=e[e.beta==0].set_index(['seed','degree','trial']).pair
for beta,b in e.groupby('beta'):
    predicted=a-b.set_index(['seed','degree','trial']).ratio_loss
    print(beta,'ratio prediction minus mean of sample fractions by degree', (predicted-b.set_index(['seed','degree','trial']).pair).groupby('degree').mean().to_dict())
d=pd.read_csv('example_bounded2.csv')
r=pd.read_csv('noise.csv')
t=r[(r.method=='bounded2')&(r.group=='all')&(r.sigma==.01)].iloc[0]
assert np.isclose(t.MAEU,abs(d.U-d.U_hat).mean())
print('MAE and partition checks passed.')
