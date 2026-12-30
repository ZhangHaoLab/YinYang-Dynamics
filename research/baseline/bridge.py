"""Finite checks of the balance mapping, level identity and noncommuting operations."""
from fractions import Fraction as F
from itertools import product
def bal(x,y):
    return 1-F(abs(x-y),x+y)
def eta(x,y):
    return F(abs(x*x-y*y),x*x+y*y)
def check(x,y):
    r=1-bal(x,y)
    assert eta(x,y)==2*r/(1+r*r)
    assert eta(x,y)==1-bal(x*x,y*y)
p=[(x,y) for x,y in product(range(11),repeat=2) if x+y]
for x,y in p:
    check(x,y)
for (x,y),(a,b) in product(p,repeat=2):
    check(x+a,y+b)
    reduction=abs(x-y)+abs(a-b)-abs(x+a-y-b)
    assert reduction==(x+y+a+b)*bal(x+a,y+b)-(x+y)*bal(x,y)-(a+b)*bal(a,b)
print('exact merges:',len(p)**2)
print('sum amplitudes then square',eta(3,1),'square then sum',1-bal(5,1))
