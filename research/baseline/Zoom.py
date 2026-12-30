import numpy as np,pandas as pd,matplotlib.pyplot as plt
a=pd.read_csv('sweep.csv')
r=pd.read_csv('roots.csv')
g=np.linspace(0,1,500)
fig,ax=plt.subplots(1,3,figsize=(9,3.35),gridspec_kw={'width_ratios':[1,1,.84]},layout='constrained')
for y,col,name in [(1/9-32*g/45,'#14395d','Checkerboard'),(-1/3+8*g/15,'#af392e','Stripes')]:
 ax[0].plot(g,abs(y),color=col,label=name,lw=2)
a['diff']=a.eta8-a.eta4
for j,(seed,c,name) in enumerate([(20261225,'#14395d','Original'),(310109,'#c25a20','New')]):
 b=a[a.seed==seed];v=b.groupby('lambda')['diff']
 ax[1].plot(v.mean().index,v.mean(),color=c,label=name,lw=2,ls='--' if j else '-')
 k=r[r.seed==seed].interpolated.to_numpy()
 ax[2].scatter(k,np.arange(1,13)+.12*(1-2*j),s=20,c=c,marker='os'[j])
 print(name,k.min(),k.mean(),k.max(),b[np.isclose(b['lambda'],5/14)]['diff'].agg(['min','max','mean']))
ax[1].axhline(0,c='gray',lw=.8)
for j,title in enumerate(['a   Ideal patterns','b   Paired fields','c   Crossings']):
 v=ax[j];v.set_title(title,loc='left',fontsize=11);v.set_xlabel('Cross weight λ');v.axvline(5/14,c='#008475',ls=':',lw=1.6,label='5/14');v.spines[['top','right']].set_visible(False)
 if j<2:v.set_xlim(0,1);v.legend(fontsize=8)
ax[0].set_ylabel('Absolute signed weight');ax[1].set_ylabel('Imbalance (eight − four)');ax[2].set_ylabel('Field pair within set');ax[2].set_yticks([1,4,8,12]);ax[2].set_xticks([.352,.354,.356,.358]);ax[2].tick_params(axis='x',labelsize=8)
fig.savefig('zoom.png',dpi=250)
