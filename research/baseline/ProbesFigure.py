"""Analytic level sets for Section 3.4. T is the horizontal axis."""
import numpy as np
import matplotlib.pyplot as plt
t=np.linspace(0,6,1501)
blue,red,green='#003366','#aa392c','#00736c'
fig,ax=plt.subplots(1,2,figsize=(8.1,3.12),layout='constrained')
p=ax[0]
p.fill_between(t,-t,t,color='#e9f0f5')
for offset,r,c,lab in [(-1,1/6,blue,r'$e_-=12/37$'),(1,1/2,red,r'$e_+=4/5$')]:
 for sg in [1,-1]:
  u=sg*r*(t+1)-offset
  p.plot(t,np.where(abs(u)<=t,u,np.nan),lw=1.8,c=c,label=lab if sg==1 else None)
for T,U,s in [(2,.5,'P'),(5,2,'Q')]:
 p.plot(T,U,'o',color='#1e2730',ms=5,zorder=4)
 p.text(T-.1,U+.35,s,weight='bold')
p.set(xlim=(0,6),ylim=(-.45,3.6),xlabel='Amplitude sum  T',ylabel='Signed difference  U')
p.legend(fontsize=8,loc='upper left',frameon=False)
p.set_title('a   Two readings admit both states',loc='left',size=10.5,weight='bold')
p=ax[1]
v=np.linspace(-1,1,401)
for T,U,s,c in [(2,.5,'P',blue),(5,2,'Q',red)]:
 e=2*(T+1)*abs(U+v)/((T+1)**2+(U+v)**2)
 p.plot(v,e,c=c,label=s,lw=2)
 p.plot(v[::200],e[::200],'o',color=c,ms=5)
p.text(.09,.677,'3/5',fontsize=9,color=red)
p.text(.08,.248,'12/37',fontsize=9,color=blue)
p.set(xlim=(-1.1,1.1),ylim=(-.03,.91),xticks=[-1,0,1],xlabel='Reference difference  a',ylabel='Asymmetry after addition')
p.legend(loc='upper left',ncol=2,frameon=False,fontsize=9)
p.set_title('b   The balanced reference separates them',loc='left',size=10.3,weight='bold')
for p in ax:p.spines[['right','top']].set_visible(False);p.tick_params(labelsize=9)
fig.savefig('probes.png',dpi=300)
