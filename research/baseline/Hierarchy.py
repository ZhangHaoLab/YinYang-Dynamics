"""Figure 4 and exact checks for aggregating two four-site arrangements."""
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle
from fractions import Fraction as F
navy,red,grey='#003366','#9b312f','#546b79'
f,axs=plt.subplots(1,2,figsize=(8.65,2.95))
for ax,seq,title in zip(axs,[[1,-1,1,-1],[1,1,-1,-1]],['a    Cancellation within pairs','b    Cancellation between pairs']):
 ax.set(xlim=(-.6,3.6),ylim=(-.65,2.97));ax.axis('off')
 ax.text(-.46,2.72,title,fontsize=11,weight='bold',c=navy)
 for x in range(4):ax.plot([x,x//2*2+.5],[2.03,1.22],color='#8196a5',lw=1,zorder=-1)
 for x in (.5,2.5):ax.plot([x,1.5],[1.22,.38],color='#8196a5',lw=1,zorder=-1)
 layer=[(3,u) for u in seq]; losses=[]
 for i in range(3):
  for j,(t,u) in enumerate(layer):
   x=(j+.5)*2**i-.5;y=2.03-.82*i
   c=navy if u>0 else red if u<0 else grey
   ax.text(x,y,'('+str(t)+', '+('+' if u>0 else '−' if u<0 else '')+str(abs(u))+')',ha='center',va='center',fontsize=10,color='white',bbox=dict(boxstyle='round,pad=.32',fc=c,ec='none'))
  if i==2:break
  next_layer=[(a+c,b+d) for (a,b),(c,d) in zip(layer[::2],layer[1::2])]
  losses.append(sum(abs(b) for a,b in layer)-sum(abs(b) for a,b in next_layer))
  layer=next_layer
 assert layer==[(12,0)] and sum(losses)==4
 ax.text(1.5,-.34,'Loss at first merge = %d     •     final merge = %d'%tuple(losses),ha='center',fontsize=9.5,c=grey)
f.subplots_adjust(left=.01,right=.99,top=.97,bottom=.02,wspace=.08)
f.savefig('tree.png',dpi=300)
# Exact small cases, including either amplitude equal to zero.
from itertools import product
def eta(t,u): return F(2*t*abs(u),t*t+u*u)
states=[(a+b,a-b) for a,b in product(range(5),repeat=2) if a+b]
for (t,u),(s,v) in product(states,repeat=2):
 assert eta(t+s,u+v)<=max(eta(t,u),eta(s,v))
 if (t,u)==(s,v):continue
 h=abs(u)+1
 k=-u if u!=v else 1-u
 assert abs(k)<=h and eta(t+h,u+k)!=eta(s+h,v+k)
print('Checked',len(states)**2,'ordered pairs, including endpoints.')
