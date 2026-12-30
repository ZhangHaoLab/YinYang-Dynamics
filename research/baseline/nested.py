"""Exact checks for the nested protocol. Standard library only (Python >=3.9).
The finite cases check the implementation, not priority or stability with noise.
Input: aligned nonnegative amplitudes, an identical frozen state in each reading.
No measurement of total intensity is used.
"""
from fractions import Fraction as F
from math import isqrt
from itertools import product
import csv

def root(x):
    y=F(isqrt(x.numerator),isqrt(x.denominator))
    assert y*y==x
    return y

def g(e):
    return e/(1+root(1-e*e))

def reading(t,u,h,a):
    assert t>=abs(u) and t>0 and h>=abs(a)
    return F(2*(t+h)*abs(u+a),(t+h)**2+(u+a)**2)

def recover_abs(h,k,e1,e2):
    assert k>h>=0
    x,y=g(e1),g(e2)
    if not x:
        assert not y
        return F(0)
    return (k-h)*x*y/(x-y)

def recover_state(h,k,b,c,e1,e2,e3):
    w=recover_abs(h,k,e1,e2)
    z=g(e3)
    if not w:
        return abs(c)/z-b, F(0)
    t=w/g(e1)-h
    return t, ((t+b)**2*z*z-w*w-c*c)/(2*c)

def verify():
    total=0
    # All 120 nonempty integer amplitude pairs from 0 to 10.
    states=[(x+y,x-y) for x,y in product(range(11),repeat=2) if x+y]
    # Original depth, then one balanced addition, then an unbalanced one
    # are a special case of the more general two-balanced protocol.
    with open('nested_checks.csv','w',newline='') as stream:
        w=csv.writer(stream)
        w.writerow('T U h k b c e1 e2 e3 recovered_abs recovered_T recovered_U'.split())
        for (t,u),(h,k),(b,c) in product(states,[(0,1),(1,3),(2,5)],[(1,1),(2,-1),(5,3)]):
            e=[reading(t,u,h,0),reading(t,u,k,0),reading(t,u,b,c)]
            m=recover_abs(h,k,*e[:2])
            tt,uu=recover_state(h,k,b,c,*e)
            assert (m,tt,uu)==(abs(u),t,u)
            w.writerow([t,u,h,k,b,c,*e,m,tt,uu]);total+=1
    probes=[(h,a) for h in range(5) for a in range(-h,h+1)]
    # A pair is useful for |U| exactly when both are balanced with distinct totals.
    good=bad=0
    with open('pairs.csv','w',newline='') as stream:
        w=csv.writer(stream)
        w.writerow('h a k b class T1 U1 T2 U2'.split())
        for (h,a),(k,b) in product(probes,repeat=2):
            if a==b==0 and h!=k:
                for t,u in states:
                    x,y=sorted([h,k])
                    assert recover_abs(x,y,reading(t,u,x,0),reading(t,u,y,0))==abs(u)
                w.writerow([h,a,k,b,'identifying','','','',''])
                good+=1;continue
            if a==b:
                if a==0:
                    p1,p2=(h+2,1),(3*h+4,2)
                else:
                    p1,p2=(abs(a)+2,-a+1),(abs(a)+2,-a-1)
            else:
                swapped=(a==0)
                if swapped:h,k,a,b=k,h,b,a
                t0=abs(a)+2
                m=F(b-a,t0+k)
                def state(r):
                    s=r*(t0+h)/(1-r)
                    return t0+s,-a+m*s
                p1,p2=state(F(1,100)),state(F(-1,100))
                if swapped: h,k,a,b=k,h,b,a
            assert abs(p1[1])!=abs(p2[1])
            for p in [(h,a),(k,b)]:assert reading(*p1,*p)==reading(*p2,*p)
            w.writerow([h,a,k,b,'ambiguous',*p1,*p2]);bad+=1
    print('Full reconstructions:',total)
    print('Two-reference choices:',good+bad,'Identifying |U|:',good,'Collision witnesses:',bad)
    assert (total,good,bad)==(1080,20,605)
if __name__=='__main__':verify()
