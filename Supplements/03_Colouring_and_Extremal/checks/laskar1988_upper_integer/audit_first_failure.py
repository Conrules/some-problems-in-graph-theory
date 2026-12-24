from itertools import combinations
from fractions import Fraction
q=5;M=104;k=3;K=4
X=list(range(2*q));Y=[];P=[];R=[];n=len(X)
for b in range(2):
    Y.append([[n+g*M+j for j in range(M)] for g in range(q)]);n+=q*M
for b in range(2):
    P.append([[n+g*M+j for j in range(M)] for g in range(q)]);n+=q*M
tris=list(combinations(X,3))
for b in range(2):
    R.append([n+j for j in range(len(tris))]);n+=len(tris)
sent=[n,n+1];n+=2
V=X+[y for b in Y for group in b for y in group]
allp=[p for b in P for group in b for p in group]
mask=lambda a:sum(1<<i for i in a)
ns=[1<<i for i in range(n)]
def edge(u,v):
    assert u!=v
    ns[u]|=1<<v;ns[v]|=1<<u
def clique(C):
    m=mask(C)
    for v in C:ns[v]|=m
clique(V);clique(allp)
for b in range(2):
    for g in range(q):
        for j in range(M):
            p=P[b][g][j]
            edge(p,Y[b][g][j]);edge(p,2*g);edge(p,2*g+1)
    for a,r in zip(tris,R[b]):
        for x in a:edge(r,x)
        for p in (p for g in P[b] for p in g):edge(r,p)
for s in sent:
    for v in V:edge(s,v)
assert n==2332 and len(V)==1050
Vm=mask(V); f=[(i in V) for i in range(n)]
row=[(N&Vm).bit_count() for N in ns]
tm=mask(i for i,w in enumerate(row) if w==k)
assert min(row)==k and all(ns[v]&tm for v in V)
for b in range(2):
    for a,r in zip(tris,R[b]):assert ns[r]==mask([r,*a,*(p for g in P[b] for p in g)])
    for g in range(q):
        for j in range(M):
            p=P[b][g][j];y=Y[b][g][j]
            assert ns[p]==mask(allp+R[b]+[2*g,2*g+1,y])
            assert ns[y]==mask(V+sent+[p])
for i in range(n):
    for j in range(i+1,n):assert bool(ns[i]>>j&1)==bool(ns[j]>>i&1)
for H in range(5):
    for t in range(5):
        if 3*t<H:continue
        bound=H if 2*t>=H else 4*H-7*t
        assert Fraction(bound)<=Fraction(5*H,3)
        if H==4:assert bound<=4
assert tuple([4+8+240*4+8,40+6+8*M,40+3+120*4+5*M,40+8+240*4])==(980,878,1043,1008)
print("PASS first failing level 3->4, n=",n,", edges=",(sum(x.bit_count() for x in ns)-n)//2,", lower=",sum(f),", upper=1043")
