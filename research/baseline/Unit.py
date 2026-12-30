"""Figure 1. Frozen carrier orbits and an independently specified amplitude exchange."""
import numpy as np
import matplotlib.pyplot as plt
navy,red,grey,teal='#003366','#9b312f','#617585','#14736d'
plt.rcParams.update({'font.size':10,'text.color':navy,'axes.labelcolor':navy,'axes.edgecolor':grey,'xtick.color':grey,'ytick.color':grey})
fig=plt.figure(figsize=(8.4,3.55))
theta=np.linspace(0,2*np.pi,401)
for i,(a,b) in enumerate([(0,1),(1,2),(1,1),(2,1),(1,0)]):
 ax=fig.add_axes([.026+i*.194,.627,.17,.278]); ax.set_aspect('equal');ax.set(xlim=(-1.2,1.2),ylim=(-1.2,1.2))
 ax.axhline(0,c='#d1dae0',lw=.9);ax.axvline(0,c='#d1dae0',lw=.9)
 ax.plot(a*np.cos(theta)/max(a,b),b*np.sin(theta)/max(a,b),lw=2.4,c=[red,red,teal,navy,navy][i])
 ax.set_title('(%d, %d)'%(a,b),size=10,pad=1)
 ax.text(0,-1.44,[r'$\eta=1$',r'$\eta=0.6$',r'$\eta=0$',r'$\eta=0.6$',r'$\eta=1$'][i],ha='center',va='top')
 ax.axis('off')
t=np.linspace(0,2*np.pi,501);q=.8*np.cos(t);a=np.sqrt(1+q);b=np.sqrt(1-q)
for x,ys,title,colors,labels in [(.065,[a,b],'Component amplitudes',[navy,red],['A','B']),(.558,[q,abs(q)],'Signed contrast and asymmetry',[navy,red],['$q$',r'$\eta$'])]:
 ax=fig.add_axes([x,.116,.406,.287])
 for off in [.25,.75]:ax.axvline(off,c='#d0dbdf',lw=.85)
 ax.axhline(0,c='#d0dbdf',lw=.8)
 for i,y in enumerate(ys):ax.plot(t/(2*np.pi),y,label=labels[i],lw=2,c=colors[i],ls='--' if i else '-')
 ax.set_title(title,size=10,pad=5,loc='left',weight='bold')
 ax.set(xlim=(0,1),xticks=np.arange(5)/4,xticklabels=['0','¼','½','¾','1'],ylim=(-1,1) if x>.5 else (0,1.6),yticks=[-.8,0,.8] if x>.5 else [0,.7,1.4])
 ax.legend(frameon=False,ncol=2 if x<.5 else 1,loc='lower center' if x<.5 else 'lower left',fontsize=9,handlelength=1.7,columnspacing=1,labelspacing=.17,borderaxespad=.1)
 ax.tick_params(length=2,labelsize=9);ax.spines[['right','top']].set_visible(False)
fig.text(.51,.002,'Fraction of one amplitude cycle',ha='center',fontsize=9)
fig.savefig('unit.png',dpi=330,bbox_inches='tight',pad_inches=.05)
