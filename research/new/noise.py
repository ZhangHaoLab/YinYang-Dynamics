"""Noise in scalar modulation depths (not the raw waveform).
M=1 is the chosen scale unit. Independent depth errors, matched states.
Run in this folder. All comparisons include all states unless marked invalid.
"""
import numpy as np,pandas as pd
def f(x):return 2*x/(1+x*x)
def g(y):return y/(1+np.sqrt(1-y*y))
def truth(t,u):
    return f(np.abs((u[None,:]+np.array([1.,-1.,0.])[:,None])/(t+2)))
def bounded(e):
    x,y=g(np.clip(e[:2],0,12/13))
    d=np.clip(x+y,2/3,1.)
    return 2/d-2,(x-y)/d
def unbounded(e):
    x,y,z=g(np.clip(e,0,1))**2
    d=x+y-2*z
    valid=d>0
    h=np.sqrt(2/np.where(valid,d,np.nan))
    return h-2,(x-y)*h**2/4,valid
rng=np.random.default_rng(775901)
n=20000
t=np.exp(rng.uniform(np.log(.125),0,n));r=rng.uniform(-1,1,n);u=r*t
states=pd.DataFrame({'T':t,'U':u})
states.to_csv('states.csv',index=False)
v=truth(t,u)
rows=[]
for sigma in (0.,1e-4,1e-3,.005,.01,.02):
    raw=v+sigma*rng.standard_normal(v.shape)
    for name in ('bounded2','direct3'):
        if name=='bounded2':
            a,b=bounded(raw);valid=np.ones(n,bool)
            eps=abs(raw[:2]-v[:2]).max(axis=0)
            assert (abs(a-t)<=9*(169/90)*eps+1e-12).all()
            assert (abs(b-u)<=6*(169/90)*eps+1e-12).all()
        else:a,b,valid=unbounded(raw)
        if not sigma:assert max(abs(a-t).max(),abs(b-u).max())<1e-12
        errT=abs(a-t);errU=abs(b-u)
        for group,mask in [('all',valid),('near',valid&(abs(r)<.05)),('away',valid&(abs(r)>=.05))]:
            rows.append([sigma,name,group,n-valid.sum(),mask.sum(),errT[mask].mean(),errU[mask].mean(),
                       *np.quantile(errT[mask],[.5,.95]),*np.quantile(errU[mask],[.5,.95]),
                       np.mean((u*b)[mask]<=0),np.mean((a<abs(b))[mask])])
        if sigma==.01:
            pd.DataFrame(dict(T=t,U=u,T_hat=a,U_hat=b,eplus=raw[0],eminus=raw[1],ezero=raw[2])).to_csv('example_'+name+'.csv',index=False)
df=pd.DataFrame(rows,columns='sigma method group invalid_total n MAET MAEU medT q95T medU q95U signerr infeasible'.split())
df.to_csv('noise.csv',index=False)
print(df[df.sigma==.01].to_string(index=False))
rows=[]
for scale in (1,2,4,8,16,32,64,128):
    t=np.full(n,float(scale));u=t*r
    v=truth(t,u);raw=v+.01*rng.standard_normal(v.shape)
    a,b,ok=unbounded(raw)
    rows.append([scale,(~ok).sum(),ok.mean(),np.median(abs(a[ok]-t[ok])/scale),np.median(abs(b[ok]-u[ok])/scale),np.mean(a[ok]<abs(b[ok]))])
d=pd.DataFrame(rows,columns='T invalid valid_rate med_rel_T med_abs_U_over_T infeasible_given_valid'.split())
d.to_csv('range.csv',index=False);print(d.to_string(index=False))
