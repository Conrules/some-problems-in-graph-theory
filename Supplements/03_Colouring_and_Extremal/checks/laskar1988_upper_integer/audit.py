from itertools import combinations
from fractions import Fraction
K=15; M=50
X=list(range(8)); Y=[]; P=[]; R=[]; n=8
for b in range(2):
    Y.append([[n+g*M+j for j in range(M)] for g in range(4)]);n+=4*M
for b in range(2):
    P.append([[n+g*M+j for j in range(M)] for g in range(4)]);n+=4*M
tris=list(combinations(X,3))
for b in range(2):
    R.append([n+j for j in range(len(tris))]);n+=len(tris)
sent=[n,n+1];n+=2
V=X+[y for b in Y for group in b for y in group]
allp=[p for b in P for group in b for p in group]
ns=[{i} for i in range(n)]
def edge(u,v):
    assert u!=v
    ns[u].add(v);ns[v].add(u)
def clique(C):
    for u,v in combinations(C,2):edge(u,v)
clique(V);clique(allp)
for b in range(2):
    for g in range(4):
        for j in range(M):
            p=P[b][g][j]
            edge(p,Y[b][g][j]);edge(p,2*g);edge(p,2*g+1)
    for a,r in zip(tris,R[b]):
        for x in a:edge(r,x)
        for p in (p for g in P[b] for p in g):edge(r,p)
for s in sent:
    for v in V:edge(s,v)
assert n==922 and len(V)==408
f=[0]*n
for v in V:f[v]=5
weights=[sum(f[v] for v in N) for N in ns]
assert min(weights)==15
assert all(any(weights[w]==15 for w in ns[v]) for v in V)
assert sum(f)==2040
for b in range(2):
    for a,r in zip(tris,R[b]):
        assert ns[r]=={r,*a,*(p for g in P[b] for p in g)}
    for g in range(4):
        for j in range(M):
            p=P[b][g][j];y=Y[b][g][j]
            assert ns[p]==set(allp)|set(R[b])|{2*g,2*g+1,y}
            assert ns[y]==set(V)|set(sent)|{p}
assert tuple([16+32+112*16+2*16,128+30+36*M,128+15+56*16+20*M,128+32+112*16])==(1872,1958,2039,1952)
print("PASS graph n=",n,"edges=",sum(len(N)-1 for N in ns)//2,"old weight",sum(f),"new upper",2039)
# exact arithmetic on the third-smallest cases
for H in range(17):
    for t in range(17):
        if 3*t<H:continue
        bound=H if 2*t>=H else 3*H-5*t
        assert Fraction(bound)<=Fraction(4*H,3)
        if H==16:assert bound<=18
        if H==15 and t>=6:assert bound<=15
print("PASS scalar bound all integral (H,t) in [0,16]")
