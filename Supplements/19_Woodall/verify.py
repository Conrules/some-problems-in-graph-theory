"""Check the archived graph and enumerate all x-y paths in one 79-vertex copy.
Run python verify.py with assertions enabled. Python standard library only.
"""
import json
from pathlib import Path
from collections import Counter

data=json.loads(Path(__file__).with_name('graph.json').read_text())
C=data['longest_cycle']
I=data['outside_independent_set']
assert data['n']==224 and len(C)==88 and len(I)==136
assert C==list(range(45))+list(range(87,44,-1))
assert I==list(range(88,224))

# Reconstruct the path and the 34 pairs in the order-independent specification.
D=[]
p=0
for s in (1,1,8,3,8,3,8,3,8,1,1):
    D.append(list(range(p,p+s)))
    p+=s
assert p==45
links=[]
for i in (2,4,6,8):
    u=D[i]
    links.append((u[1],u[3]))
    links.extend((a,0 if i in (2,6) else 44) for a in u if a not in (u[1],u[3]))
for i in (3,5,7):
    links.append((D[i][0],D[i][-1]))
for i,j in ((1,5),(1,9),(3,7)):
    links.append((D[i][len(D[i])//2],D[j][len(D[j])//2]))
assert len(links)==34 and {x for e in links for x in e}==set(range(45))

# Direct path enumeration in the uncontracted graph, without any block bound.
adj=[set() for _ in range(79)]
for i in range(44):
    adj[i].add(i+1)
    adj[i+1].add(i)
for t,e in enumerate(links,45):
    for a in e:
        adj[t].add(a)
        adj[a].add(t)
hist=Counter()
def visit(v,seen,size):
    if v==44:
        hist[size]+=1
        return
    for u in adj[v]:
        if not (seen>>u)&1:
            visit(u,seen|(1<<u),size+1)
visit(0,1,1)
assert sum(hist.values())==32350 and max(hist)==45
print('Paths:',sum(hist.values()),'maximum order:',max(hist))

# Verify all edges of the two-copy graph up to permutation of the exterior vertices.
V=set(range(224))
E={tuple(sorted(e)) for e in data['edges']}
assert len(E)==len(data['edges'])==360
G=[set() for _ in V]
for u,v in E:
    assert 0<=u<v<224
    G[u].add(v)
    G[v].add(u)
assert {(u,v) for u,v in E if v<88}=={
    tuple(sorted(e)) for e in zip(C,C[1:]+C[:1])}
assert all(len(G[t])==2 and G[t]<=set(C) for t in I)
expected=Counter()
for order in [list(range(45)), [0]+list(range(45,88))+[44]]:
    for a,b in links:
        expected[tuple(sorted([order[a],order[b]]))]+=2
assert Counter(tuple(sorted(G[t])) for t in I)==expected
assert all(len(G[v]&set(I))>=2 for v in C)
for deleted in V:
    root=next(iter(V-{deleted}))
    seen={root}
    todo=[root]
    while todo:
        for w in G[todo.pop()]-seen-{deleted}:
            seen.add(w)
            todo.append(w)
    assert seen==V-{deleted}
print('Verified 224 vertices, 360 edges, 88-cycle, 136 independent vertices.')
print('Every single-vertex deletion is connected.')
