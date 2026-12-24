#!/usr/bin/env python3
"""Independent set-based lower check and four-color verification for 12, 13, 15."""
from pathlib import Path
from itertools import combinations
P=Path(__file__).parent

def decode(s):
    n=ord(s[0])-63
    bits=[(ord(c)-63)>>b&1 for c in s[1:] for b in range(5,-1,-1)]
    E={ (i,j) for k,(i,j) in enumerate((i,j) for j in range(n) for i in range(j)) if bits[k] }
    return n,E

def test(G,T,col):
    n,E=G; m,O=T
    Gadj=[set() for _ in range(n)]
    for u,v in E:Gadj[u].add(v);Gadj[v].add(u)
    assert len(col)==n and all(0<=c<4 for c in col) and all(col[u]!=col[v] for u,v in E)
    for S in combinations(range(m),4):assert 0<sum((u,v) in O for u,v in combinations(S,2))<6
    assert any(all((u,v) in O for u,v in combinations(S,2)) for S in combinations(range(m),3))
    for c in (0,1):
        A=[set() for _ in range(m)]
        for u,v in combinations(range(m),2):
            if ((u,v) in O)!=bool(c):A[u].add(v);A[v].add(u)
        nodes=0
        def search(D,active=None):
            nonlocal nodes
            nodes+=1
            q=list(range(n)) if active is None else [active]
            waiting=set(q)
            while q:
                v=q.pop(0);waiting.remove(v);support=set().union(*(A[i] for i in D[v]))
                for w in Gadj[v]:
                    z=D[w]&support
                    if not z:return False
                    if z!=D[w]:
                        D[w]=z
                        if w not in waiting:q.append(w);waiting.add(w)
            cand=[i for i in range(n) if len(D[i])>1]
            if not cand:return True
            u=min(cand,key=lambda i:(len(D[i]),-len(Gadj[i]),i))
            for i in sorted(D[u]):
                Q=D.copy();Q[u]={i}
                if search(Q,u):return True
            return False
        assert not search([set(range(m)) for _ in range(n)])
        print(n,m,c,nodes,'PASS no hom')

test(decode('L?w_bLIOCMTGa_'),decode((P/'f11.g6').read_text().strip()),[1,1,1,0,0,3,1,0,2,0,2,2,2])
test(decode((P/'g13.g6').read_text().strip()),decode((P/'f12.g6').read_text().strip()),[0,0,0,0,0,0,0,0,1,2,1,2,1,2,1,3,1,3,2,0,3,1,2,2,1,2,2,2,1])
test(decode('L?y_bLyQcMTGmc'),decode((P/'f14.g6').read_text().strip()),[0,0,0,1,1,2,0,1,2,2,3,2,3])
