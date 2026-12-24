# Check exact one-cycle means against small exhaustive random partitions
# for two layers on N=6 with block size 3.
from itertools import combinations, product
from fractions import Fraction as F
from math import factorial
N=6;s=3
R=set(range(N))
ps=[(set(a),R-set(a)) for a in combinations(range(N),s)]
def n4(p,q):
    # C4: two points in the same pair of blocks.
    return sum(len(x&y)*(len(x&y)-1)//2 for x in p for y in q)
observed=F(sum(n4(p,q) for p,q in product(ps,repeat=2)),len(ps)**2)
fall=lambda x,k:factorial(x)//factorial(x-k)
formula=F(fall(N,2)*2*(N//s)**2*fall(s,2)**2,4*fall(N,2)**2)
assert observed==formula==F(12,5)
limit=F(2*(s-1)**2,4)
assert limit==2
# Check Bonferroni sign via all finite possible counts.
from math import comb
for Z in range(50):
    for t in range(1,30,2):
        partial=sum((-1)**j*comb(Z,j) for j in range(min(Z,t)+1))
        assert partial<=int(Z==0)
for s1 in range(16,40):
    s2=s1*s1
    assert F(1,s1)+F(1,s2)<F(1,8)
print("PASS: exact C4 expectation, factorial-moment finite formula, Bonferroni sign and connectivity constants")
