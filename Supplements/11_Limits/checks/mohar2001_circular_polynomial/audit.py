from fractions import Fraction as F
from math import factorial
from itertools import product
for r in range(2,1001):
    t=F(1,r)
    assert (1+t)**(2*r+1)-(1+t)>6
    n=2*r+1
    c=[r*j%n for j in range(n)]
    assert all(min((c[j]-c[(j+1)%n])%n,(c[(j+1)%n]-c[j])%n)==r for j in range(n))
for k in range(3,9):
    for m in range(1,5):
        for x in range(k,k+4):
            y=x-(k-3)
            choices=sum(a!=0 and b!=1 and a!=b for a,b in product(range(y),repeat=2))
            assert choices==y*y-3*y+3
    for q in (2,4,8,16,32):
        x=F(k-1)+F(1,q)
        fall=F(1)
        for j in range(k):fall*=x-j
        y=x-k+3
        e=y*y-3*y+3
        assert e>1
        m=1
        while fall*e**m<=factorial(k): m*=2
print("PASS: 999 odd cycles; complete ear formula and asymptotic witness check.")
