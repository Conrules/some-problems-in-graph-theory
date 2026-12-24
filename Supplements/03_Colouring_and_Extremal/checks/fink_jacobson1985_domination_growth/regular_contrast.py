from fractions import Fraction as F
from math import comb
def tail(n,p,k):
    return sum((comb(n,i)*p**i*(1-p)**(n-i) for i in range(k,n+1)),F(0))
p=F(3,7);r=tail(6,p,3);s=tail(5,p,3);t=tail(6,s,4)
gap=r-p-(1-p)*t
assert r==F(60561,117649) and s==F(6183,16807)
assert gap==F(1173404068312606583006976,157775382034845806615042743)
assert gap>F(1,140)
print('PASS regular contrast:',gap)
