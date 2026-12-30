import matplotlib.pyplot as plt,numpy as np,pandas as pd
from sklearn.ensemble import ExtraTreesRegressor
def read(name):
 x=pd.read_csv(name+'.csv').query('end==2400').copy()
 assert len(x)==816 and np.allclose(x[x.K==0].D,1)
 for var in ['global_eta','Qg','Cg']:x[var+'L']=x.L*x[var]
 return x
a,b=read('matched'),read('shift')
methods={'base':[],'eta':['eta2','eta3','global_etaL'],'Q':['Q2','Q3','QgL'],'C':['C2','C3','CgL'],'raw':['eta2','eta3','global_eta'],'local':['eta2','eta3']}
pred=[]
for side in [16,32,64,0]:
 test,train=(a[a.L==side],a[a.L!=side]) if side else (b,a)
 out=test[['L','seed','d','K','D']].copy()
 out['fold']=side
 for label,extra in methods.items():
    fs=['K','d','E','R']+extra
    reg=ExtraTreesRegressor(n_estimators=100,min_samples_leaf=3,random_state=9).fit(train[fs],train.D)
    out[label]=reg.predict(test[fs])
 pred.append(out)
p=pd.concat(pred,ignore_index=True);p.to_csv('predictions.csv',index=False)
s=p.copy()
for key in methods:s[key]=abs(s[key]-s.D)
rng=np.random.default_rng(319)
rows=[]
for fold,g in s.groupby('fold'):
    m=g.groupby(['L','seed'])[list(methods)].mean()
    groups=[h.to_numpy() for _,h in m.groupby(level=0)]
    draws=np.mean([h[rng.integers(0,len(h),(10000,len(h)))].mean(1) for h in groups],axis=0)
    for j,key in enumerate(methods):
        lo,hi=np.quantile(draws[:,j]-draws[:,1],[.025,.975])
        rows.append([fold,key,m[key].mean(),m[key].mean()-m.eta.mean(),lo,hi])
v=pd.DataFrame(rows,columns=['fold','method','MAE','excess_over_eta','lo','hi'])
v.to_csv('estimates.csv',index=False);print(v.round(6).to_string(index=False))
fig,axs=plt.subplots(1,2,figsize=(8,3.1),layout='constrained')
k=pd.read_csv('kernel.csv')
for d,c,strn in [(4,'#14395d','Four'),(8,'#af392e','Eight')]:
 v=k[k.d==d].groupby('kernel',sort=False).eta.mean().to_numpy()
 axs[0].bar(np.arange(5)+(-.17 if d==4 else .17),v,width=.34,color=c,label=strn)
axs[0].set_xticks(range(5),['Box','Cross','Taper','2 × 3','3 × 2']);axs[0].set_ylabel('Mean imbalance');axs[0].legend(fontsize=8);axs[0].set_title('a   Window geometry',loc='left')
for j,(key,c,lab) in enumerate(zip(['base','eta','Q','C'],['#82909b','#af392e','#14395d','#068574'],['Base','η','Q','C'])):
 axs[1].bar(np.arange(4)+(j-1.5)*.2,s.groupby('fold')[key].mean().loc[[16,32,64,0]],width=.2,color=c,label=lab)
axs[1].set_xticks(range(4),['16','32','64','Shift']);axs[1].set_ylabel('Mean absolute error');axs[1].set_title('b   Matched feature sets',loc='left');axs[1].legend(fontsize=8,ncol=2)
for ax in axs:ax.spines[['right','top']].set_visible(False)
fig.savefig('controls.png',dpi=220)
