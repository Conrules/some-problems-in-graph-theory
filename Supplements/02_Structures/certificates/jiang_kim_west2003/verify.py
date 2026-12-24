from itertools import combinations
from collections import deque
import random

def connected(g):
    if not g: return False
    seen={0}; todo=[0]
    while todo:
        v=todo.pop()
        for w in g[v]-seen: seen.add(w);todo.append(w)
    return len(seen)==len(g)

def valid(g):
    return connected(g) and all(not all(len(g[v]&set(S))==2 for v in S)
       for k in (4,5) for S in combinations(range(len(g)),k))

def maxcliques(g):
    n=len(g); out=[]
    def rec(R,P,X):
        if not P and not X: out.append(frozenset(R));return
        for v in list(P):
            rec(R|{v},P&g[v],X&g[v]);P.remove(v);X.add(v)
    rec(set(),set(range(n)),set())
    return out

def build(g):
    n=len(g);M=maxcliques(g);m=len(M)
    Q=[set() for _ in M]
    for i,j in combinations(range(m),2):
        A,B=M[i],M[j]
        if A&B and not any(g[x]&(B-A) for x in A-B):Q[i].add(j);Q[j].add(i)
    assert connected(Q)
    T=[]; seen={0}; todo=[0]
    while todo:
        i=todo.pop()
        for j in Q[i]-seen:seen.add(j);todo.append(j);T.append((i,j))
    out=[set(s) for s in g]+[set() for _ in range(2*m)]
    def edge(a,b):out[a].add(b);out[b].add(a)
    for x in range(n):edge(x,n)
    for i,A in enumerate(M):
        for x in A:edge(x,n+1+i)
    for t,(i,j) in enumerate(T):
        p=n+1+m+t
        edge(p,n+1+i);edge(p,n+1+j)
        for x in M[i]&M[j]:edge(p,x)
    return out

def distances(g,s):
    d={s:0}; todo=deque([s])
    while todo:
        v=todo.popleft()
        for w in g[v]-d.keys():d[w]=d[v]+1;todo.append(w)
    return d

def bridged(g):
    D=[distances(g,v) for v in range(len(g))]
    # DFS induced paths, stopping when they close; check isometry.
    def visit(P):
        s,v=P[0],P[-1]
        for w in g[v]:
            if w<=s or w in P:continue
            adj=g[w]&set(P[:-1])
            if adj-{s}:continue
            if s in adj:
                k=len(P)+1
                if k>=4:
                    C=P+[w]
                    if all(D[x][y]==min(j-i,k-j+i) for i,x in enumerate(C) for j,y in enumerate(C) if i<j):
                        raise AssertionError(('isometric',C,g))
            else:
                if len(P)<9:visit(P+[w])
    assert max(max(d.values()) for d in D)<=4
    for s in range(len(g)):
        for v in g[s]:
            if v>s:visit([s,v])

def main():
    for n in range(1,7):
        E=list(combinations(range(n),2)); count=0
        for bits in range(1<<len(E)):
            g=[set() for _ in range(n)]
            for i,(a,b) in enumerate(E):
                if bits>>i&1:g[a].add(b);g[b].add(a)
            if valid(g):bridged(build(g));count+=1
        print('all eligible labelled inputs',n,count,'PASS',flush=True)
    random.seed(2003); counts={}
    for n in (7,8,10,12):
        count=0
        for t in range(1000):
            g=[set() for _ in range(n)];p=random.random()
            for a,b in combinations(range(n),2):
                if random.random()<p:g[a].add(b);g[b].add(a)
            if valid(g):bridged(build(g));count+=1
        print('random eligible inputs',n,count,'PASS',flush=True)
if __name__=='__main__': main()
