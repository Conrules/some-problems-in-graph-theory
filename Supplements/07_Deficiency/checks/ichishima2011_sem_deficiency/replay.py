from itertools import combinations
from collections import defaultdict

def sums(a,b): return [x+y for x in a for y in b]

def explicit(L):
    A=(L,3*L);B=tuple(y for b in (4,5,8,9) for y in range((b-1)*L+1,b*L+1))
    C=(2*L,6*L);D=tuple(y for b in (11,12,13,14) for y in range((b-1)*L+1,b*L+1))
    vertices=A+B+C+D;edge_sums=sums(A,B)+sums(C,D);p=8*L+4;q=16*L;M=14*L
    assert len(vertices)==p==len(set(vertices));assert min(vertices)>=1 and max(vertices)==M
    assert len(edge_sums)==q and sorted(edge_sums)==list(range(4*L+1,20*L+1))
    used=set(vertices);allv=used.union(set(range(1,M+1))-used)
    assert allv==set(range(1,M+1));a=min(edge_sums);edges=[M+q+a-x for x in edge_sums]
    assert sorted(edges)==list(range(M+1,M+q+1))
    assert M-p==6*L-4 < (8*L-3)
for r in range(1,501):explicit(r)

# Exact lower for 2 K_(2,4), M=12 or 13:
# each component is identified by its 2-side (A) and 4-side (B).
# Enumerate *all* choices on [M], then cover the 16 edge-sum interval by two disjoint such types.
def exclusion(M):
    L=set(range(1,M+1));components=[]
    for A in combinations(sorted(L),2):
        for B in combinations(sorted(L-set(A)),4):
            Q=sums(A,B)
            if len(set(Q))==8 and max(Q)-min(Q)<=15:
                vm=sum(1<<(x-1) for x in A+B)
                em=sum(1<<x for x in Q)
                components.append((vm,em,min(Q),max(Q)))
    ntests=0
    for lo in range(3,2*M-16+1):
        I=((1<<16)-1)<<lo;can=defaultdict(list)
        for v,e,a,b in components:
            if a>=lo and b<=lo+15:can[e].append(v)
        for e,vs in can.items():
            for v in vs:
                for w in can.get(I^e,[]):
                    ntests+=1
                    assert v&w, (M,lo,e,v,w)
        print('M',M,'interval',lo,'component candidates',sum(map(len,can.values())), 'unique sum masks',len(can))
    print('M',M,'valid local components',len(components),'complete sum complementary pairs',ntests,'NO')
for M in (12,13):exclusion(M)
print('PASS: infinite formula 500 examples, exact finite exclusion for M=12,13')
for r in range(3,503):
    A=(r+1,2*r+1); B=tuple(range(1,r+1))+tuple(range(2*r+2,3*r+2))+tuple(range(7*r+2,8*r+2))
    C=(2*r,7*r); D=(r+2,)+tuple(range(3*r+3,6*r+2))
    E=A+B+C+D
    assert len(B)==len(D)==3*r and len(set(E))==6*r+4 and min(E)==1 and max(E)==8*r+1
    assert sorted(sums(A,B)+sums(C,D))==list(range(r+2,13*r+2))
print('PASS: 500 instances of the improved 3r formula')
