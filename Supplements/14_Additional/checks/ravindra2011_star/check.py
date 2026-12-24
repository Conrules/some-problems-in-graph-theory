#!/usr/bin/env python3
"""Exact finite verification. Optional argv[1] is the path to nauty geng."""
from itertools import combinations
from subprocess import check_output
import sys

def graph(n,edges):
    A=[0]*n
    for u,v in edges:
        A[u]|=1<<v
        A[v]|=1<<u
    return A

def verts(S):
    while S:
        k=S&-S
        yield k.bit_length()-1
        S^=k

def masks(size,U):
    for s in combinations(verts(U),size):
        yield sum(1<<i for i in s)

def gamma_rho(A,V):
    N=[(a|(1<<i))&V for i,a in enumerate(A)]
    if not V: return 0,0
    G,R=None,None
    n=V.bit_count()
    for k in range(1,n+1):
        if G is None:
            for S in masks(k,V):
                U=0
                for i in verts(S): U|=N[i]
                if U==V: G=k;break
        if R is None:
            for S in masks(n+1-k,V):
                D=0
                for i in verts(S):
                    if D&N[i]: break
                    D|=N[i]
                else: R=n+1-k;break
        if G is not None and R is not None: return G,R
    raise AssertionError

def hole(A,S):
    if any((A[i]&S).bit_count()!=2 for i in verts(S)): return False
    X=S&-S
    while True:
        Y=X
        for i in verts(X): Y|=A[i]&S
        if Y==X: return X==S
        X=Y

def allowed(A):
    V=(1<<len(A))-1
    return not any(hole(A,S) for k in range(4,len(A)+1) if k%3
                   for S in masks(k,V))

def decode(buf):
    n=buf[0]-63
    A=[0]*n
    k=0
    for j in range(n):
        for i in range(j):
            if (buf[1+k//6]-63)&(32>>(k%6)):
                A[i]|=1<<j; A[j]|=1<<i
            k+=1
    return A

def sun3(A):
    V=(1<<len(A))-1
    for C in masks(3,V):
        a,b,c=verts(C)
        if not (A[a]>>b&1 and A[b]>>c&1 and A[c]>>a&1): continue
        D=[[],[],[]]
        for i in verts(V^C):
            T=C&A[i]
            for j,v in enumerate((a,b,c)):
                if T==C^(1<<v):D[j].append(i)
        if any(not (A[u]>>v&1 or A[u]>>w&1 or A[v]>>w&1)
               for u in D[0] for v in D[1] for w in D[2]): return True
    return False

def cycle(n):
    return [(i,(i+1)%n) for i in range(n)]

def witness12(m):
    n=2*m
    e=cycle(n)
    for i in range(m):
        a=n+2*i
        e.extend(((2*i,a),(a,a+1)))
    return graph(2*n,e)

A=graph(9,cycle(6)+[(u,v) for i in range(3)
                    for u,v in ((i,6+i),(i+1,6+i))])
assert gamma_rho(A,511)==(3,2) and allowed(A) and not sun3(A)
for k in range(3,10,2):
    assert all(any(A[i].bit_count()==2 for i in verts(S)) for S in masks(k,511)
               if hole(A,S))
assert {S.bit_count() for S in range(1,512) if hole(A,S)}=={3,6}
print('9 vertices: gamma=3, rho=2; only induced cycle lengths 3,6')

A=witness12(3)
V=(1<<len(A))-1
assert gamma_rho(A,V)==(5,4)
assert {S.bit_count() for S in range(1,V+1) if hole(A,S)}=={6}
c=[0,1,2,0,1,2,3,1,3,0,3,0]
for i in range(12):
    for j in range(i):
        if A[i]>>j&1 or A[i]&A[j]:
            assert c[i]!=c[j],(i,j)
for S in range(1,V):
    g,r=gamma_rho(A,S)
    assert g==r,S
    delta=max((A[i]&S).bit_count() for i in verts(S))
    assert r*(delta+1)>=S.bit_count(),S
print('12 vertices: gamma=5, rho=4, unique induced cycle C6; square 4-coloring exact')
print('All 4094 nonempty proper vertex subsets: gamma=rho and every product inequality holds')

if len(sys.argv)>1:
    geng=sys.argv[1]
    for n in range(1,9):
        total=0
        for line in check_output([geng,'-cq',str(n)]).splitlines():
            A=decode(line)
            if not allowed(A) or sun3(A): continue
            total+=1
            g,r=gamma_rho(A,(1<<n)-1)
            assert g==r,(n,line,g,r)
        print('non-induced-bound',n,total)
    for n in range(1,12):
        total=0
        for line in check_output([geng,'-ctfpq',str(n)]).splitlines():
            A=decode(line)
            if not allowed(A):continue
            total+=1
            g,r=gamma_rho(A,(1<<n)-1)
            assert g==r,(n,line,g,r)
        print('induced-bound',n,total)
