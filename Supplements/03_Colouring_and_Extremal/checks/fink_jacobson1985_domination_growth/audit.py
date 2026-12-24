# Tests exact constants and the finite joint probability inequality.
# The all-order result is the written argument, not this finite test.
from fractions import Fraction as F
from math import comb, factorial
from itertools import combinations, permutations
for m in range(3,1001):
    assert 480*m < (100*m)**8
# Verify per-layer joint bound by exact combinatorics on several small examples.
for N in (6,8,9,12,15,18,20,24):
    for s in range(3,N+1):
        if N%s:continue
        L=N//s
        for b in range(3,N):
            for a in range(1,L+1):
                if 3*a>b:continue
                # Positions of a fixed B are a uniform b-subset.
                p=F(0)
                # DP: choose at least three positions from each of a specified blocks.
                dp=[0]*(b+1);dp[0]=1
                for _ in range(a):
                    new=[0]*(b+1)
                    for x in range(b+1):
                        for y in range(3,min(s,b-x)+1):
                            new[x+y]+=dp[x]*comb(s,y)
                    dp=new
                p=F(sum(dp[x]*comb(N-a*s,b-x) for x in range(b+1) if 0<=b-x<=N-a*s),comb(N,b))
                bound=F(b*s,N-b)**(3*a)
                assert p<=bound
# Verify the graph reduction on small sample systems of partitions with (star).
samples=[[(0,1,2),(3,4,5)],[(0,1,2),(3,4,5),(0,3,4),(1,2,5)]]
for es in samples:
    n=6;D=len(es);N=n+D
    assert all(sum(len(set(e)&set(B))>=3 for e in es)<=len(B) for b in range(n+1) for B in combinations(range(n),b))
    A=[set() for _ in range(N)]
    for i,e in enumerate(es):
        for v in e:A[v].add(n+i);A[n+i].add(v)
    def dom(k):
        return next(b for b in range(N+1) if any(all(v in S or len(A[v]&S)>=k for v in range(N)) for S in map(set,combinations(range(N),b))))
    # Samples have only 1 or 2 partition layers, so no 3- or m-domination equality asserted.
    assert dom(3)>=D
print("PASS: exact constant bound, joint block probability DP, and finite reduction inequality.")
