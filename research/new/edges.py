"""Decompose first-merge loss and test multiplicative gain heterogeneity.
This is a new calculation on the ORIGINAL 24 pairs of fields, not new samples.
Run in new/ after making ../baseline/allocation.csv available.
"""
import numpy as np,pandas as pd
old=pd.read_csv('../baseline/allocation.csv')
out=[]
for seed in (20261225,310109):
    init=np.exp(2j*np.pi*np.random.default_rng(seed).random((12,64,64)))
    # independent of phase and shared across neighborhoods and offsets
    bits=np.random.default_rng([99214,seed]).choice([-1.,1.],size=init.shape)
    for d in (4,8):
        z=init.copy()
        for _ in range(1000):
            h=np.roll(z,1,2)+np.roll(z,-1,2)
            n=h+np.roll(z,1,1)+np.roll(z,-1,1)
            if d==8:n+=np.roll(h,1,1)+np.roll(h,-1,1)
            z*=np.exp(.8j*(z*n.conj()).imag/d)
        for beta in (0.,.25,.5,.75):
            scale=1+beta*bits;acc=np.zeros((12,7))
            def total(x):return x.sum(axis=(1,2))
            for k in range(16):
                q=.8*(z*np.exp(1j*k*np.pi/16)).imag
                a,b=scale*np.sqrt(1+q),scale*np.sqrt(1-q)
                u=a-b
                assert abs((a*a-b*b)/(a*a+b*b)-q).max()<1e-12
                same=diff=pool=penalty=0
                w=np.sqrt(1+q)-np.sqrt(1-q)
                for axis in (1,2):
                    v=np.roll(u,1,axis)
                    w2=np.roll(w,1,axis)
                    penalty+=total((w*w2<0)*np.maximum(0,(1+beta)*np.minimum(abs(w),abs(w2))-(1-beta)*np.maximum(abs(w),abs(w2))))
                    same+=total((u*v>=0)*(abs(u)+abs(v)))
                    diff+=total((u*v<0)*abs(abs(u)-abs(v)))
                    pool+=total(abs(u+v))
                den=4*total(abs(u))
                assert np.allclose(same+diff,pool,atol=1e-10,rtol=1e-13)
                def depth(uu,tt):
                    rv=uu/tt
                    return abs(2*rv/(1+rv**2))
                # Verify against the four disjoint dimer tilings at their parent.
                direct=0;contrast_only=0;unit_gain=0
                for axis in (1,2):
                    aa=a+np.roll(a,1,axis);bb=b+np.roll(b,1,axis)
                    e=abs((aa**2-bb**2)/(aa**2+bb**2))
                    r=q/(1+np.sqrt(1-q*q))
                    pred=depth(r+np.roll(r,1,axis),2)
                    x,y=np.sqrt(1+q),np.sqrt(1-q)
                    X=x+np.roll(x,1,axis);Y=y+np.roll(y,1,axis)
                    e0=abs((X*X-Y*Y)/(X*X+Y*Y))
                    unit_gain+=np.mean(abs(e-e0),axis=(1,2))/2
                    direct+=np.mean(abs(e-depth(u+np.roll(u,1,axis),a+b+np.roll(a+b,1,axis))),axis=(1,2))/2
                    contrast_only+=np.mean(abs(e-pred),axis=(1,2))/2
                acc+=np.column_stack([1-pool/den,same/den,diff/den,direct,contrast_only,unit_gain,penalty/(8*total(abs(w)))])/16
            for i,v in enumerate(acc):out.append([seed,d,i,beta,*v])
m=pd.DataFrame(out,columns='seed degree trial beta pair same mismatch exact_MAE equal_T_MAE unit_gain_MAE ratio_loss'.split())
j=m[m.beta==0].merge(old,on=['seed','degree','trial'],validate='one_to_one')
assert len(j)==48
print('Largest discrepancy vs V11:',max(abs(j.pair_x-j.pair_y)))
assert max(abs(j.pair_x-j.pair_y))<1e-10
assert m.exact_MAE.max()<1e-13
m.to_csv('edges.csv',index=False)
a=m.groupby(['beta','degree'])[['pair','same','mismatch','exact_MAE','equal_T_MAE','unit_gain_MAE','ratio_loss']].mean()
a.to_csv('edges_summary.csv');print(a.to_string())
