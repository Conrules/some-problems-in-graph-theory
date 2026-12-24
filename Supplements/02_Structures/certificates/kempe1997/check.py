from itertools import product
from collections import Counter
# Explicit oriented triangulation. Face orientations chosen consistently.
faces=[('o','a0','a1'),('o','a1','a2'),('o','a2','a0'),
('a1','a0','b0'),('a1','b0','b1'),('a2','a1','b1'),('a2','b1','b2'),
('a0','a2','b2'),('a0','b2','b3'),('a0','b3','b4'),('a0','b4','b0'),
('b1','b0','c0'),('b1','c0','c1'),('b2','b1','c1'),('b3','b2','c1'),
('b3','c1','c2'),('b4','b3','c2'),('b4','c2','c0'),('b0','b4','c0'),
('c0','c2','c1')]
# Verify closed orientable sphere: each edge twice in opposite directions,
# each vertex link is one cycle, connected, Euler characteristic 2.
D=Counter((f[i],f[(i+1)%3]) for f in faces for i in range(3))
assert all(d==1 and D[v,u]==1 for (u,v),d in D.items())
E={frozenset(uv) for uv in D}
V=set().union(*E)
assert len(V)==12 and len(E)==30 and len(faces)==20 and len(V)-len(E)+len(faces)==2
N={u:{v for v in V if frozenset((u,v)) in E} for u in V}
for u in V:
    links={v:set() for v in N[u]}
    for f in faces:
        if u in f:
            v,w=[v for v in f if u!=v];links[v].add(w);links[w].add(v)
    assert all(len(x)==2 for x in links.values())
    Q=[next(iter(links))];S=set(Q)
    for x in Q:
        for y in links[x]-S:S.add(y);Q.append(y)
    assert len(S)==len(links)
Q=['o'];S=set(Q)
for x in Q:
    for y in N[x]-S:S.add(y);Q.append(y)
assert S==V
# Verify layers induced and consecutive-only edges.
A=['a0','a1','a2'];B=['b'+str(i) for i in range(5)];C=['c0','c1','c2']
layer={v:i for i,P in enumerate([['o'],A,B,C]) for v in P}
assert all(abs(layer[u]-layer[v])<=1 for u,v in D)
for P in (A,B,C):
    assert all(N[v]&set(P)=={P[i-1],P[(i+1)%len(P)]} for i,v in enumerate(P))
F=set(range(4));old={'o':3,'a0':0,'a1':1,'a2':2}
L=[F-{old[u] for u in N[v]&old.keys()} for v in B]
count=0;feasible=0;witness=None
for b in product(*[sorted(x) for x in L]):
    if any(b[i]==b[(i+1)%5] for i in range(5)):continue
    color=old|dict(zip(B,b))
    lists=[F-{color[u] for u in N[v]&color.keys()} for v in C]
    ext=[c for c in product(*[sorted(x) for x in lists]) if len(set(c))==3]
    if len(set(b))<=3:
        count+=1;print(b,lists,'no extension');assert not ext
    if ext:
        feasible+=len(ext);witness=color|dict(zip(C,ext[0]))
assert count==6 and feasible>0 and all(witness[u]!=witness[v] for u,v in D)
print('triangulated sphere verified; ordinary 4-colouring exists:',witness)
