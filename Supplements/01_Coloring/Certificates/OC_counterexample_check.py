"""Exact structural and local color obstruction check of the 14-vertex graph.
The proof in the note works for all t>=7; this checks all relevant palette
sizes under the convention that all colors are used (t<=|E|).
"""
from pathlib import Path
from itertools import combinations
from collections import Counter,deque
import json
g=json.loads(Path('OC_counterexample.json').read_text())
V=g['vertices'];E=[tuple(e) for e in g['edges']];idx={v:i for i,v in enumerate(g['outerplane_circular_order'])}
assert len(V)==14 and len(E)==16 and set(idx)==set(V)
assert all(u!=v and u in idx and v in idx for u,v in E)
assert len({frozenset(e) for e in E})==len(E)
degree=Counter(x for e in E for x in e)
assert degree['u']==degree['v']==4 and degree['w']==3 and degree['z']==7
assert all(degree[x]==2 for x in ('a','ap','b','bp'))
assert all(degree['l'+str(i)]==1 for i in range(1,7))
adj={v:[] for v in V}
for u,v in E:adj[u].append(v);adj[v].append(u)
assert {frozenset(e) for e in E}=={frozenset(e) for e in [('u','v'),('v','w'),('w','u'),('u','a'),('a','ap'),('ap','u'),('v','b'),('b','bp'),('bp','v'),('w','z')]+[('z','l'+str(i)) for i in range(1,7)]}
seen={V[0]};q=deque([V[0]])
while q:
    for u in adj[q.popleft()]:
        if u not in seen:seen.add(u);q.append(u)
assert len(seen)==len(V)
# Straight chords in the supplied convex circular order; no alternating endpoints.
for e,f in combinations(E,2):
    if len(set(e+f))!=4:continue
    a,b=sorted(idx[u] for u in e);c,d=sorted(idx[u] for u in f)
    assert not (a<c<b<d or c<a<d<b),(e,f)
print('PASS connected simple outerplanar graph, n=14, m=16, Delta=7')
for t in range(7,len(E)+1):
    intervals4=[{(s+i)%t for i in range(4)} for s in range(t)]
    intervals3=[{(s+i)%t for i in range(3)} for s in range(t)]
    # At either pendant triangle, root edges are exactly c-1,c+1.
    for c in range(t):
        p={(c-1)%t,(c+1)%t}
        for I in intervals4:
            if p<=I:
                a,b=I-p
                assert c in {a,b} and (a-b)%t in (2,t-2)
    # By rotation normalize the central edge uv to color 0.
    A={2,t-2}
    for a,c in combinations(A,2):
        assert all(not {a,c}<=I for I in intervals3)
    print('PASS local contradiction t=',t)
print('Analytic proof covers all t>=7, even without the all-colors-used convention.')
