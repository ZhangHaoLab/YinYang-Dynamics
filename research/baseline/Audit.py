"""Independent checks of spatial filtering, phase quadrature and cancellation.
All comparisons use the same final fields for the different readouts."""
import numpy as np, pandas as pd
from Field import step
from scipy.ndimage import convolve
from scipy.optimize import brentq
grid=np.array([.34,.35,.36,.37,5/14])
def aggregate(z,d):
 for _ in range(1000):z=step(z,d)
 def filt(v):
    return (convolve(v,np.ones((1,3,3))/9,mode='wrap'),convolve(v,np.array([[[0,1,0],[1,1,1],[0,1,0]]])/5,mode='wrap'))
 box,cross=filt(z)
 def avg(v):return v.mean((1,2))
 # linear response from full unit phasors
 linear=np.array([avg(abs((1-l)*box+l*cross)) for l in grid]).T
 m=np.zeros((len(z),len(grid),3))
 for it in range(128):
    q=.8*(z*np.exp(1j*it*np.pi/128)).imag
    A,B=filt(np.sqrt(1+q));C,D=filt(np.sqrt(1-q))
    for j,l in enumerate(grid):
        a=(1-l)*A+l*B;b=(1-l)*C+l*D
        e=abs(a*a-b*b)/(a*a+b*b)
        m[:,j,0]+=avg(e)/128
        if it%8==0:m[:,j,1]+=avg(e)/16
        if it%2==0:m[:,j,2]+=avg(e)/64
 return m,linear,box,cross
rows=[]
for seed in [20261225,310109]:
 z=np.exp(2j*np.pi*np.random.default_rng(seed).random((12,64,64)))
 a,l,x,y=aggregate(z,4)
 b,r,u,v=aggregate(z,8)
 for i in range(12):
    def f(t):return np.mean(abs((1-t)*u[i]+t*v[i])-abs((1-t)*x[i]+t*y[i]))
    lin=brentq(f,.3,.4)
    gap=b[i]-a[i];assert (gap[1]>0).all() and (gap[2]<0).all()
    roots=.35+.01*gap[1]/(gap[1]-gap[2])
    rows.append([seed,i,lin,*roots,*gap[-1],l[i,-1],r[i,-1]])
df=pd.DataFrame(rows,columns=['seed','trial','phase_root','eta128','eta16','eta64','gap128','gap16','gap64','C4','C8'])
df=df.merge(pd.read_csv('roots.csv'),on=['seed','trial'])
df.to_csv('audit.csv',index=False)
print(df.groupby('seed').mean().T)
for x,y in [('eta16','interpolated'),('eta128','eta16'),('eta128','eta64'),('eta128','phase_root')]:
 t=(df[x]-df[y]);print(x,y,t.min(),t.mean(),t.max(),abs(t).mean())
