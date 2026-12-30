"""Exact arithmetic checks of window counterexample and supplementary proposal.
All quantities are dimensionless, h=3 and c=2."""
from fractions import Fraction as F
import itertools
from math import isqrt
def root(a):
    x=F(isqrt(a.numerator),isqrt(a.denominator))
    assert x*x==a
    return x
def eta(t,u):return F(2*t*abs(u),t*t+u*u)
def inv(e):return e/(1+root(1-e*e))
for h,c in [(3,2),(1,1)]:
 for a,b in itertools.product(range(10),repeat=2):
    if a+b==0:continue
    t,u=a+b,a-b
    y0,yp,ym=[inv(eta(t+h,u+j))**2 for j in [0,c,-c]]
    k=root(2*c*c/(yp+ym-2*y0))
    assert (k-h,(yp-ym)*k*k/(4*c))==(t,u)
print("198 fixed-probe examples passed")
for factor in (1,2):
    ans=[]
    for checker in (True,False):
        t=u=0
        for i,j in itertools.product([-1,0,1],repeat=2):
            w=1 if i*j else 2
            g=factor if i==j==1 else 1
            sign=1-2*((i+j if checker else i)%2)
            t+=w*g;u+=w*g*sign
        ans.append(F(u,t))
    print('Corner amplitude multiplier',factor, 'weighted sign means:',*ans)
