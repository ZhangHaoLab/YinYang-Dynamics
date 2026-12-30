"""Figure 2: two aligned ellipses and their circular sum, on identical axes."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
from matplotlib.lines import Line2D
blue,red,teal,grey='#003366','#ae382e','#12847c','#8a9aa6'
th=np.pi/4
phi=np.linspace(0,2*np.pi,601)
fig,axes=plt.subplots(1,3,figsize=(8.7,3.48))
fig.subplots_adjust(left=.015,right=.985,bottom=.174,top=.836,wspace=.09)
def arrow(ax,base,end,color):
    if abs(end-base)>1.e-9:
        ax.add_patch(FancyArrowPatch((base.real,base.imag),(end.real,end.imag),arrowstyle='-|>',mutation_scale=12,linewidth=2,color=color,shrinkA=0,shrinkB=0,zorder=5))
for i,(ax,A,B,title,coef) in enumerate(zip(axes,[2,1,3],[1,2,3],['a    Unit P','b    Unit Q','c    P + Q'],['+0.5','−0.5','0'])):
    T=A+B;U=A-B
    ax.set(xlim=(-3.48,3.48),ylim=(-3.47,3.47),aspect='equal');ax.axis('off')
    ax.text(.5,1.15,title,weight='bold',ha='center',transform=ax.transAxes,fontsize=12,color=blue)
    ax.text(.5,1.025,f'(A, B) = ({A}, {B})',transform=ax.transAxes,ha='center',fontsize=11,color='#324659')
    ax.axvline(0,color='#cad4db',lw=.8)
    ax.axhline(0,color='#cad4db',lw=.8)
    for k in [-3,-2,-1,1,2,3]:
        ax.plot([k,k],[-.07,.07],color=grey,lw=.65)
        ax.plot([-.07,.07],[k,k],color=grey,lw=.65)
    ax.plot(A*np.cos(phi),B*np.sin(phi),color=teal,lw=1.9)
    x=T/2*np.exp(1j*th);y=U/2*np.exp(-1j*th)
    assert np.isclose(x+y,A*np.cos(th)+1j*B*np.sin(th))
    arrow(ax,0j,x,blue);arrow(ax,x,x+y,red)
    ax.scatter([(x+y).real],[(x+y).imag],s=24,c=teal,edgecolors='white',lw=.65,zorder=7)
    ax.text(.5,-.085,f'T/2 = {T/2:g}      U/2 = {coef}',transform=ax.transAxes,ha='center',color=blue,fontsize=10.5)
fig.legend(handles=[Line2D([0],[0],c=c,lw=2.2,label=t) for c,t in [(blue,'Forward term'),(red,'Reverse term'),(teal,'Path of the sum of the terms')]],loc='lower center',frameon=False,ncol=3,fontsize=10.2,borderaxespad=.05)
fig.savefig('rotary.png',dpi=340,bbox_inches='tight',pad_inches=.06)
