"""Finite exact rational checks of the critical interval repair; not the proof."""
from fractions import Fraction as Q
from math import floor,ceil
from itertools import product
from random import Random

def labels(x,t,d,delta):
    n=d*(len(x)-1)+2*t-1
    a=Q(-1,2);P=set();M=set()
    for xi in x:
        b=a+1+(t-1+delta)*max(xi,0)+(t-1-delta)*max(-xi,0)
        if xi:
            room=P if xi>0 else M
            room.update(range(max(0,floor(a)+1),min(n,ceil(b))))
        a=b+d-1
    assert a-(d-1)==n-Q(1,2)
    assert not P&M
    assert min((abs(p-m) for p in P for m in M),default=d)>=d
    return P,M

rng=Random(198904044);num=0;rep=0
for k in range(2,8):
 for t in range(2,9):
  for d in (1,2,3,5,11):
    raw=list(product(range(-2,3),repeat=k)) if k<=4 else []
    raw.extend(tuple(rng.randrange(-7,8) for _ in range(k)) for i in range(100))
    # Add exact sum-zero examples with independent sign composition.
    for xx in raw:
        p=sum(max(z,0) for z in xx);m=sum(max(-z,0) for z in xx)
        if not p or not m:continue
        x=[Q(max(z,0),p)-Q(max(-z,0),m) for z in xx]
        a,b=labels(x,t,d,Q(0))
        assert min(len(a),len(b))>=t-1 and max(len(a),len(b))>=t
        if min(len(a),len(b))<t:
            rep+=1
            sign=1 if len(a)<t else -1
            z=Q(sign,2)
            for j in range(80):
                A,B=labels(x,t,d,z)
                if min(len(A),len(B))>=t:break
                z/=2
            else:raise AssertionError(x)
        else:z=Q(0)
        A,B=labels(x,t,d,z);B1,A1=labels([-w for w in x],t,d,-z)
        assert (A,B)==(A1,B1) # exact equivariance
        num+=1
    print(k,t,d,'PASS',flush=True)
print('PASS rational samples',num,'deficient-side repairs',rep)
