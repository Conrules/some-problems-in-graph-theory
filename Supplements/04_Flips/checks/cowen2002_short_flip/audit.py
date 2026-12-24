from itertools import combinations
from random import Random
def solve(n,E):
    N=[[] for _ in range(n)]
    for u,v in E:N[u].append(v);N[v].append(u)
    X=set()
    def gain(v):return sum(1 if ((u in X)==(v in X)) else -1 for u in N[v])
    while True:
        if len(X)>n-len(X): X=set(range(n))-X
        g=[gain(v) for v in range(n)]
        v=next((v for v in range(n) if g[v]>0),None)
        if v is None:v=next((v for v in X if g[v]==0),None)
        if v is None:break
        X.symmetric_difference_update({v})
    assert len(X)<=n//2 and all(gain(v)<0 for v in X)
    target=X.copy();X=set()
    for v in sorted(target):
        assert gain(v)>0
        X.add(v)
    assert all(gain(v)<=0 for v in range(n))
    return len(X)
if __name__=='__main__':
    count=0
    for n in range(1,7):
        E=list(combinations(range(n),2))
        for b in range(1<<len(E)):
            solve(n,[e for i,e in enumerate(E) if b>>i&1]);count+=1
    rng=Random(382)
    for n in range(7,100):
        for _ in range(20):
            E=[(u,v) for u,v in combinations(range(n),2) if rng.random()<.2]
            solve(n,E);count+=1
    print('PASS',count,'graphs')
