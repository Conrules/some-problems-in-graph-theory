"""Finite independent checks, not the asymptotic proof."""
from itertools import permutations, combinations
from math import factorial, comb, exp
from fractions import Fraction
import random

def good(p):
    n=len(p)
    return all(max(p[i:i+j])-min(p[i:i+j]) != j-1
               for j in range(3,n) for i in range(n-j+1))

def t(p):
    return sum(abs(x-y)==1 for x,y in zip(p,p[1:]))

def c(n,k):
    return comb(n,k) if 0<=k<=n else 0

def a(n,j):
    if not j: return Fraction(1)
    if j>=n: return Fraction(0)
    return sum(Fraction(2**k*c(j-1,k-1)*c(n-j,k)*factorial(n-j),
                        2**j*factorial(n)) for k in range(1,j+1))

def symmetry(p):
    n=len(p)
    inv=[0]*n
    for i,j in enumerate(p): inv[j]=i
    rc=lambda w:tuple(n-1-j for j in reversed(w))
    return {tuple(p),tuple(inv),rc(p),rc(inv)}

def quotient(p):
    blocks=[]
    i=0
    while i<len(p):
        j=i+2 if i+1<len(p) and abs(p[i]-p[i+1])==1 else i+1
        blocks.append(tuple(p[i:j]))
        i=j
    mins=[min(b) for b in blocks]
    ranks={v:i for i,v in enumerate(sorted(mins))}
    return tuple(ranks[v] for v in mins)

# Full, independent representation count: for each candidate first
# order use G to determine every comparison in the second, then test.
def matrix(p):
    return [[int((i-j)*(p[i]-p[j])<0) for j in range(len(p))]
            for i in range(len(p))]
def counts(p):
    G=matrix(p); n=len(p); r=0; relative=set()
    for A in permutations(range(n)):
        idx=[0]*n
        for i,x in enumerate(A): idx[x]=i
        # Pairwise ranks in B determined by A and the adjacency matrix.
        ranks=[0]*n
        for x in range(n):
            for y in range(x+1,n):
                before=(idx[x]<idx[y])^bool(G[x][y])
                ranks[y if before else x]+=1
        if len(set(ranks))==n:
            r+=1; relative.add(tuple(ranks[x] for x in A))
    return r,len(relative)

rng=random.Random(15018)
total=0
for n in range(2,9):
    moments=[0]*n
    good_count=good_sum=0
    for p in permutations(range(n)):
        T=t(p); total+=1
        for j in range(T+1): moments[j]+=comb(T,j)
        if n>=8 and good(p):
            q=quotient(p)
            assert len(q)==n-T
            assert all(max(q[i:i+j])-min(q[i:i+j]) != j-1
                       for j in range(2,len(q)) for i in range(len(q)-j+1))
            good_count+=1
    for j in range(n):
        assert Fraction(moments[j],factorial(n)*2**j)==a(n,j)
    E=sum((-1)**j*a(n,j) for j in range(n))
    assert E==sum(Fraction((-1)**j*moments[j],factorial(n)*2**j) for j in range(n))
    print(n,'permutations',factorial(n),'good at n>=8',good_count,'weighted moment',float(E))
checked=0
for n in range(6,9):
    sample=list(p for p in permutations(range(n)) if good(p) and n-t(p)>=4)
    rng.shuffle(sample)
    for p in sample[:min(12,len(sample))]:
        rc=len(symmetry(quotient(p)))
        r,u=counts(p)
        assert r==4*2**t(p),(p,r,t(p))
        if rc==4: assert u==4
        checked+=1
for n in [10,20,50,100,200]:
    E=sum((-1)**j*a(n,j) for j in range(n))
    print('exact E[(1/2)^T]',n,float(E),'limit',exp(-1))
print('PASS',total,'permutations moment test;',checked,'good permutations direct fibre count')
