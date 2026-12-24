#!/usr/bin/env python3
"""Independent certificate replay: only simple adjacency sets and integer comparisons."""
from itertools import combinations
from pathlib import Path
from hashlib import sha256
p=Path(__file__).resolve().parent

def read(s):
    n=ord(s[0])-63
    bits=[(ord(c)-63)>>b&1 for c in s[1:] for b in range(5,-1,-1)]
    E={ (i,j) for k,(i,j) in enumerate((i,j) for j in range(n) for i in range(j)) if bits[k] }
    return n,E

def adjacent(E,i,j):return i!=j and tuple(sorted((i,j))) in E

def ramsey(g):
    n,E=g
    for S in combinations(range(n),4):
        e=sum(adjacent(E,i,j) for i,j in combinations(S,2))
        assert 0<e<6

n,E=read('L?y_bLyQcMTGmc');assert n==13 and len(E)==32
C=[0,0,0,1,1,2,0,1,2,2,3,2,3]
assert all(C[i]!=C[j] for i,j in E)
raw=(p/'r44_15.g6').read_bytes()
assert sha256(raw).hexdigest()=='53a46ba21cb16805eb07775b60746f783864388538368955e72cbdae5ae8f4e1'
L=raw.decode().splitlines(); M=(p/'maps15.tsv').read_text().splitlines()
assert len(L)==len(M)==640
for k,(s,row) in enumerate(zip(L,M)):
    g=read(s);ramsey(g)
    i,c,*f=map(int,row.split());assert i==k and c in (0,1) and len(f)==n and all(0<=x<15 for x in f)
    assert all(f[a]!=f[b] and (adjacent(g[1],f[a],f[b]) != bool(c)) for a,b in E)

# Separate fixed-order recursion with AC, represented by sets.
G=[{j for j in range(n) if adjacent(E,i,j)} for i in range(n)]
def nohom(T):
    m,O=T;A=[{j for j in range(m) if adjacent(O,i,j)} for i in range(m)]
    def solve(D):
        while True:
            changed=False
            for a,b in E:
                for u,v in [(a,b),(b,a)]:
                    z={i for i in D[u] if A[i]&D[v]}
                    if not z:return False
                    if z!=D[u]:D[u]=z;changed=True
            if not changed:break
        cand=[i for i in range(n) if len(D[i])>1]
        if not cand:return True
        u=min(cand,key=lambda i:(len(D[i]),-len(G[i]),i))
        for i in sorted(D[u]):
            Q=D.copy();Q[u]={i}
            if solve(Q):return True
        return False
    return not solve([set(range(m)) for _ in range(n)])
T=read((p/'f14.g6').read_text().strip());ramsey(T)
m,O=T;assert nohom(T) and nohom((m,set(combinations(range(m),2))-O))
print('PASS: 640 explicit map rows, 4-coloring, and independent lower-bound search')
