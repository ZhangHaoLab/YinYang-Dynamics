from pathlib import Path
import pandas as pd,numpy as np, matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
mpl.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'axes.labelcolor':'#223649','axes.titleweight':'bold','axes.titlesize':11,'pdf.fonttype':42})
colors=['#003366','#9b3036','#14796e','#906516']
def frame(axes):
    for a in axes:
        a.grid(axis='y',color='#dae1e8',linewidth=.6);a.set_axisbelow(True);a.tick_params(length=3)
        a.spines[['left','bottom']].set_color('#82929e')
def save(name):
    plt.savefig(name+'.pdf',bbox_inches='tight',pad_inches=.04)
    plt.savefig(name+'.png',dpi=430,bbox_inches='tight',pad_inches=.04)
g=pd.read_csv('grid.csv')
fig,axes=plt.subplots(1,2,figsize=(8.2,3.18),layout='constrained');frame(axes)
a,b=axes
for i,k in enumerate([.2,.5,.8,1.]):
    x=g[(g.step==1000)&(g.K==k)]
    a.errorbar(np.arange(3)+(i-1.5)*.155,x.delta,yerr=[x.delta-x.lo,x.hi-x.delta],fmt='os^D'[i],color=colors[i],ms=4,capsize=2.6,lw=1.2,label=f'{k:.1f}')
a.set(title='');a.set_title('a   Effect at step 1,000',loc='left')
a.set_xticks(range(3),[32,64,128]);a.set_ylim(54,65);a.set_xlim(-.55,2.55)
a.set_ylabel('Pairing gap (percentage points)');a.set_xlabel('Lattice side');a.legend(loc='upper center',ncol=4,fontsize=8,frameon=False,handletextpad=.1,columnspacing=.7)
s=pd.read_csv('edges.csv')
for i,d in enumerate([4,8]):
    a=s[s.degree==d].groupby('beta').pair.agg(['mean','min','max'])*100
    b.fill_between(a.index,a['min'],a['max'],color=colors[i],alpha=.15)
    b.plot(a.index,a['mean'],['o-','s--'][i],label=f'{d} neighbors',color=colors[i],ms=4,lw=2)
b.set_title('b   Fixed phases, varying gains',loc='left');b.set_xlabel(r'Gain variation $\beta$');b.set_ylabel('First-merge cancellation (%)')
b.set_xticks([0,.25,.5,.75]);b.legend(loc='lower left',ncol=2,fontsize=8,frameon=False)
b.set_ylim(5,102)
save('Fig09')
n=pd.read_csv('noise.csv');q=pd.read_csv('range.csv')
fig,axes=plt.subplots(1,2,figsize=(8.2,3.1),layout='constrained');frame(axes)
a,b=axes
for i,gr in enumerate(['near','away']):
 x=n[(n.method=='bounded2')&(n.group==gr)&(n.sigma>0)]
 a.plot(x.sigma,100*x.signerr,['o-','s--'][i],lw=2,color=colors[i],label=[r'$|U|/T < 0.05$',r'$|U|/T \geq 0.05$'][i],ms=4)
a.set_title('a   Two references within range',loc='left')
a.set(xscale='log',xlabel=r'Depth noise $\sigma$',ylabel='Sign errors (%)',ylim=(-1,43))
a.legend(frameon=False,loc='upper left',fontsize=9)
b.plot(range(len(q)),q.invalid/200,'o-',lw=2,color=colors[1],ms=4)
b.set_xticks(range(len(q)),q['T']);b.set_ylim(-2,54)
b.set(xlabel='Total amplitude T',ylabel='Nonpositive denominators (%)')
b.set_title('b   Fixed triplet at σ = 0.01',loc='left')
save('Fig10')
