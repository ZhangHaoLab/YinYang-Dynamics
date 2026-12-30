"""Section A3. Equal-weight six-site controls with unit amplitude scale."""
import numpy as np
import csv
with open('harmonics.csv','w',newline='') as out:
 w=csv.writer(out)
 w.writerow(['clusters','offsets','rho','C1','C3','mean_eta','max_sampled_eta'])
 for k in (2,3):
  phi=np.repeat(2*np.pi*np.arange(k)/k,6//k)
  for n in (4096,8192):
   for rho in (.025,.05,.1,.2,.4,.8):
    q=rho*np.sin(phi+2*np.pi*np.arange(n)[:,None]/n)
    x=np.sqrt(1+q).sum(1)
    y=np.sqrt(1-q).sum(1)
    eta=abs(x*x-y*y)/(x*x+y*y)
    w.writerow([k,n,rho,*[abs(np.exp(1j*m*phi).mean()) for m in (1,3)],eta.mean(),eta.max()])
    if k==2: assert eta.max()<1e-14
    elif rho==.8: assert abs(eta.mean()-.01715954)<1e-8
