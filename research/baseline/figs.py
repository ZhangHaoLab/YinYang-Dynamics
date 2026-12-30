import numpy as np,pandas as pd,matplotlib.pyplot as plt
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.labelcolor':'#203950'})
colors=['#14395d','#af392e','#008375']
s=pd.read_csv('scales.csv');g=pd.read_csv('means.csv');u=pd.read_csv('runs.csv')
f,axs=plt.subplots(1,3,figsize=(8,2.6),layout='constrained')
i,j=np.indices((16,16));z=(-1)**(i+j)
for a,v,label in zip(axs,[z,(-1)**j,np.random.default_rng(11).permutation(z.ravel()).reshape(z.shape)],['a   Checkerboard','b   Vertical stripes','c   Shuffled']):
 a.imshow(v,cmap='RdBu_r',interpolation='nearest');a.set_title(label,loc='left');a.axis('off')
f.savefig('patterns.png',dpi=240)
f,ax=plt.subplots(1,2,figsize=(8,3),layout='constrained')
for d,c,label in zip([4,8],colors,['Four neighbors','Eight neighbors']):
 a=s[(s.neighbors==d)&(s.step==1000)].iloc[:,3:].to_numpy()
 print(d,a[:,2].mean(),a[:,2].std(ddof=1),a.mean(0))
 for b in [ax[0]]:
    b.semilogy(range(9),a.mean(0),'o-',color=c,label=label,ms=4);b.fill_between(range(9),a.min(0),a.max(0),color=c,alpha=.2)
 x=g[(g.end==2400)&(g.L==64)&(g.d==d)]
 ax[1].plot(x.K,x.eta2,'o-',ms=3,color=c,label=label)
 ax[1].plot(x.K,x.eta3,'--',color=c)
ax[0].set_xticks(range(9),[1,2,3,4,5,8,16,32,64]);ax[0].set_xlabel('Window side s (categorical)');ax[0].set_ylabel('Mean imbalance');ax[0].legend(fontsize=8)
ax[1].set_xlabel('Coupling K');ax[1].set_ylabel('Mean imbalance');ax[1].text(.19,.236,'Solid: 2 × 2   Dashed: 3 × 3',fontsize=8)
for v,title in zip(ax,['a   Common frequency','b   Heterogeneous frequencies']):v.set_title(title,loc='left',fontsize=11);v.grid(alpha=.15)
f.savefig('scale.png',dpi=240)
f,ax=plt.subplots(2,2,figsize=(8,4.6),layout='constrained',sharex=True,sharey='row')
for j,d in enumerate([4,8]):
 for L,c in zip([16,32,64],colors):
    x=g[(g.end==2400)&(g.L==L)&(g.d==d)]
    ax[0,j].plot(x.K,x.D,'o-',color=c,label='L = '+str(L),ms=3)
    ax[1,j].plot(x.K,x.V2,'o-',color=c,ms=3)
 ax[0,j].set_title(['Four neighbors','Eight neighbors'][j]);ax[0,j].legend(fontsize=8)
 ax[1,j].set_xlabel('Coupling K')
ax[0,0].set_ylabel('Frequency spread D');ax[1,0].set_ylabel(r'$L^2\,\mathrm{Var}_t(\eta_2)$')
f.savefig('transition.png',dpi=240)
print(u[u.end==2400].groupby(['d','L']).apply(lambda x:x.D.corr(x.eta2,method='spearman')))
