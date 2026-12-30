"""Extension to V11 Eq. (15). Independent initial fields within sizes.
Run from this folder. CLI argument is the number of workers, default 4.
Each worker processes one matched initial field and reuses it at all K.
"""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd,sys
BASE=9212026
SIZES=(32,64,128)
N=16
KGRID=(.2,.5,.8,1.)
TIMES=(0,100,500,1000,2000)
def roll(z,a):return np.roll(z,1,axis=a)
def hood(z):
    h=roll(z,1)+np.roll(z,-1,axis=1)
    a=h+roll(z,0)+np.roll(z,-1,axis=0)
    return a,roll(h,0)+np.roll(h,-1,axis=0)
def summarize(z):
    stats=[]
    for alpha in np.arange(16)*np.pi/16:
        q=.8*(z*np.exp(1j*alpha)).imag
        x,y=np.sqrt(1+q),np.sqrt(1-q)
        u=x-y
        h=u+roll(u,1);v=u+roll(u,0)
        mass=abs(u).sum()
        pair=(abs(h).sum()+abs(v).sum())/4
        block=abs(h+roll(h,0)).sum()/4
        root=abs(u.sum())
        f=np.array([mass-pair,pair-block,block-root,root])/mass
        assert f.min()>-1e-10 and abs(f.sum()-1)<1e-10
        def sums(a):
            axis,diag=hood(a)
            return (a+axis+diag,a+axis)
        a,b=sums(x);c,d=sums(y)
        def depth(x,y):return np.mean(abs(x*x-y*y)/(x*x+y*y))
        stats.append([*f,depth(a,c),depth(b,d)])
    return np.mean(stats,axis=0)
def one(args):
    L,i=args
    rng=np.random.default_rng(np.random.SeedSequence([BASE,L,i]))
    init=np.exp(2j*np.pi*rng.random((L,L)))
    rows=[]
    for K in KGRID:
        for degree in (4,8):
            z=init.copy()
            for t in range(max(TIMES)+1):
                if t in TIMES:
                    rows.append([L,i,K,degree,t,*summarize(z)])
                if t==max(TIMES):break
                h=roll(z,1)+np.roll(z,-1,axis=1)
                n=h+roll(z,0)+np.roll(z,-1,axis=0)
                if degree==8:n+=roll(h,0)+np.roll(h,-1,axis=0)
                z*=np.exp((1j*K/degree)*(z*n.conj()).imag)
    return rows
def tabulate(df):
    keys=['L','field','K','step']
    a,b=[df[df.degree==d].set_index(keys).sort_index() for d in (4,8)]
    out=pd.DataFrame({'p4':100*a.pair,'p8':100*b.pair,'delta':100*(a.pair-b.pair),
                      'box8m4':b.box-a.box,'cross8m4':b.cross-a.cross}).reset_index()
    out['reverse']=(out.box8m4>0)&(out.cross8m4<0)
    assert (out[out.step==0].delta==0).all()
    out.to_csv('paired.csv',index=False)
    rng=np.random.default_rng(172915)
    rows=[]
    for (L,K,t),s in out.groupby(['L','K','step']):
        x=s.delta.to_numpy()
        boots=rng.choice(x,(10000,len(x)),replace=True).mean(axis=1)
        rows.append([L,K,t,len(x),s.p4.mean(),s.p8.mean(),x.mean(),x.std(ddof=1),*np.quantile(boots,[.025,.975]),x.min(),x.max(),(x>0).sum(),s.reverse.sum()])
    pd.DataFrame(rows,columns='L K step n P4 P8 delta sd lo hi min max positive reverse'.split()).to_csv('grid.csv',index=False)
    print(out.groupby('step').agg({'delta':['mean','min','max'],'reverse':'sum'}))
if __name__=='__main__':
    if 'summary' in sys.argv:tabulate(pd.read_csv('fields.csv'))
    else:
        tasks=[(L,i) for i in range(N) for L in SIZES[::-1]]
        with ProcessPoolExecutor(int(sys.argv[1]) if len(sys.argv)>1 else 4) as ex:
            data=[]
            for j,res in enumerate(ex.map(one,tasks)):
                data.extend(res)
                print(f'Matched fields: {j+1} / {len(tasks)}',flush=True)
        df=pd.DataFrame(data,columns='L field K degree step pair square larger remaining box cross'.split())
        df.to_csv('fields.csv',index=False)
        tabulate(df)
