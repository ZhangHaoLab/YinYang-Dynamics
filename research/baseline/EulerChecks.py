"""Exact checks for Eqs. (1)–(4) and the rotary interpretation of Eq. (7).
A point on the unit circle is represented by two rational coordinates.
Python 3.9 or later. No numerical quadrature or floating-point tolerances.
"""
from fractions import Fraction as F
from itertools import product
import csv

def check(a,b,x,y):
    assert x*x+y*y==1 and a>=0 and b>=0 and a+b>0
    t,u=a+b,a-b
    p,m=F(t,2),F(u,2)
    cart=a*x,b*y
    rot=p*x+m*x,p*y-m*y
    assert cart==rot
    norm=cart[0]**2+cart[1]**2
    assert norm==F(t*t+u*u,4)+F(t*u,2)*(x*x-y*y)
    q=F(a*a-b*b,a*a+b*b)
    assert q==F(2*t*u,t*t+u*u)
    assert (u==0)==(q==0)
    assert (abs(u)==t)==(abs(q)==1)
    return cart

def run():
    sites=[s for s in product(range(5),repeat=2) if sum(s)]
    points=[(F(1),F(0)),(F(0),F(1)),(F(-1),F(0)),(F(0),F(-1))]
    points += [(F(3*i,5),F(4*j,5)) for i,j in product((-1,1),repeat=2)]
    weights=[(F(1),F(1)),(F(1,3),F(2,3)),(F(0),F(1))]
    rows=0
    with open('rotary_checks.csv','w',newline='') as out:
        w=csv.writer(out)
        w.writerow('A1 B1 A2 B2 w1 w2 T U forward reverse D D_half'.split())
        for (a,b),(c,d),(v,h) in product(sites,sites,weights):
            X,Y=v*a+h*c,v*b+h*d
            t,u=v*(a+b)+h*(c+d),v*(a-b)+h*(c-d)
            assert (t,u)==(X+Y,X-Y)
            loss=v*abs(a-b)+h*abs(c-d)-abs(u)
            half=v*abs(F(a-b,2))+h*abs(F(c-d,2))-abs(u/2)
            assert loss==2*half and loss>=0
            for x,y in points:
                r1=check(a,b,x,y)
                r2=check(c,d,x,y)
                r=check(X,Y,x,y)
                assert r==tuple(v*i+h*j for i,j in zip(r1,r2))
                rows+=1
            w.writerow([a,b,c,d,v,h,t,u,t/2,u/2,loss,half])
    assert rows==13824
    print('Ordered pairs:',len(sites)**2,'Weighted sums:',rows//len(points),'Sum-phase checks:',rows)

if __name__=='__main__':
    run()
