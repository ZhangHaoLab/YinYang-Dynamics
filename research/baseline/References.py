"""Reference count theorem. Run python References.py with the supplied CSVs.
All examples below use fractions, including the contrast transformation.
Column labels e_minus, e_zero, e_plus refer to signed probe differences."""
from fractions import Fraction as F
from math import isqrt
from itertools import product
import csv
def root(x):
    v=F(isqrt(x.numerator),isqrt(x.denominator))
    assert v*v==x
    return v
def read(t,u,h,a):
    assert t>0 and t>=abs(u) and h>=abs(a)
    return F(2*(t+h)*abs(u+a),(t+h)**2+(u+a)**2)
def b(e):
    return (e/(1+root(1-e*e)))**2
def invert(ee,h,c):
    bm,bo,bp=map(b,ee)
    H=root(2*c*c/(bm+bp-2*bo))
    return H-h,(bp-bm)*H**2/(4*c)
with open('references_test.csv','w',newline='') as out:
    w=csv.writer(out)
    w.writerow(['T','U','h','c','e_minus','e_zero','e_plus','recovered_T','recovered_U'])
    for h,c in [(1,1),(3,2)]:
        for x,y in product(range(10),repeat=2):
            if x+y==0:continue
            t,u=x+y,x-y
            ee=[read(t,u,h,j) for j in (-c,0,c)]
            recovered=invert(ee,h,c)
            assert (t,u)==recovered
            w.writerow([t,u,h,c,*ee,*recovered])
print('198 exact three-reading inversions verified')
probes=[(h,a) for h in range(5) for a in range(-h,h+1)]
count=0
with open('two_reading_collisions.csv','w',newline='') as out:
    w=csv.writer(out)
    w.writerow(['h','a','k','b','T1','U1','T2','U2','e1','e2'])
    for (h,a),(k,d) in product(probes,repeat=2):
        t0=abs(a)+2
        m=F(d-a,t0+k)
        eps=F(1,100)
        states=[]
        for r in (eps,-eps):
            v=r*(t0+h)/(1-r)
            states.append((t0+v,-a+m*v))
        assert states[0]!=states[1]
        ee=[[read(t,u,h,a),read(t,u,k,d)] for t,u in states]
        assert ee[0]==ee[1]
        w.writerow([h,a,k,d,*states[0],*states[1],*ee[0]])
        count+=1
print(count,'exact pairs of indistinguishable states verified')
for t,u in [(2,F(1,2)),(5,2)]:
    print(t,u,[str(read(t,u,1,j)) for j in (-1,0,1)])
