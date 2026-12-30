import pandas as pd,numpy as np,matplotlib.pyplot as plt
from sklearn.metrics import roc_auc_score,mean_absolute_error
from sklearn.ensemble import ExtraTreesRegressor
a=pd.read_csv('runs.csv')
assert len(a)==1632 and np.allclose(a[a.K==0].D,1)
a['scaled']=a.global_eta*a.L
b=a[a.end==2400].copy()
g=a.groupby(['end','L','d','K']).mean().reset_index()
g.to_csv('means.csv',index=False)
for (end,d,l),t in g.groupby(['end','d','L']):
 print(end,d,l, 'K for D<.1',t[t.D<.1].K.min(),'peak K: V2,Vr,Vg',*[t.K.loc[t[s].idxmax()] for s in ('V2','Vr','Vg')],'V2max',round(t.V2.max(),5),'Rmax',round(t.R.max(),3))
print('D small vs large')
for d in [4,8]:
 t=b[b.d==d]
 print(t.groupby('L').apply(lambda u: u[['D','global_eta','eta2','eta3','E','R']].corr(method='spearman').loc['D']).round(3))
 print(g[(g.end==2400)&(g.L==64)&(g.d==d)&(g.K.isin([0,.12,.24,.36,.48]))][['K','D','global_eta','eta2','eta3','E','R']].round(5))
res=[]
for (d,l),t in b.groupby(['d','L']):
 for name,mask,y in [('frequency', (t.D<.1)|(t.D>.5),t.D<.1),('space',t.R>=0,t.R>=.3)]:
    u=t[mask];yy=y[mask]
    if yy.nunique()==2:
        scores=[roc_auc_score(yy,-u[f]) for f in ['global_eta','eta2','eta3','E']]
        res.append([d,l,name,yy.sum(),len(u)-yy.sum(),*scores])
z=pd.DataFrame(res,columns=['d','L','target','positive','negative','global_eta','eta2','eta3','E'])
print(z.round(3).to_string(index=False));z.to_csv('auc.csv',index=False)
# 保留一种系统尺寸作为测试集，比较独立参考量 D 的预测误差
pred=[]
for L in [16,32,64]:
 train=b[b.L!=L];test=b[b.L==L]
 for fs in [['K','d'],['K','d','E','R'],['K','d','E','R','eta2','eta3','scaled'],['E','R','d'],['E','R','d','eta2','eta3','scaled'],['eta2','eta3','scaled','d']]:
    model=ExtraTreesRegressor(n_estimators=100,random_state=9,min_samples_leaf=3).fit(train[fs],train.D)
    pred.append([L,'+'.join(fs),mean_absolute_error(test.D,model.predict(test[fs]))])
print(pred);pd.DataFrame(pred,columns=['held_out_L','features','MAE']).to_csv('transfer.csv',index=False)
plt.rcParams.update({'font.sans-serif':['Noto Sans CJK JP','Microsoft YaHei','SimHei','DejaVu Sans'],'font.size':11})
fig,axs=plt.subplots(3,2,figsize=(11,9),layout='constrained',sharex=True,sharey='row')
for j,d in enumerate([4,8]):
 for L,c in zip([16,32,64],['#008477','#a53039','#003366']):
    w=g[(g.d==d)&(g.L==L)&(g.end==2400)]
    for ax,key in zip(axs[:,j],['D','eta2','V2']):
        ax.plot(w.K,w[key],'.-',color=c,label=f'{L} × {L}')
        ax.grid(alpha=.18);ax.spines[:].set_visible(False)
 axs[0,j].set_title(['四邻域','八邻域'][j]);axs[0,j].legend()
 axs[0,j].axhline(.1,ls='--',color='#909090')
 axs[2,j].set_xlabel('耦合强度 K')
for ax,lab in zip(axs[:,0],['频率离散度比 D','局部不对称度 η₂','时间涨落 L² Var(η₂)']): ax.set_ylabel(lab.replace('η₂',r'$\eta_2$'))
fig.suptitle('局部不对称度跟随频率协调变化，但涨落在无耦合时最大',fontsize=16)
fig.savefig('Order.png',dpi=150)
