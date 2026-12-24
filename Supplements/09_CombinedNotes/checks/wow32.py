from collections import deque
C={sum(((a&t).bit_count()%2)<<(a-1) for a in range(1,8)) for t in range(8)}
assert len(C)==8 and all(x.bit_count()%2==0 for x in C)
assert all((x^y).bit_count()==4 for x in C for y in C if x<y)
V=set(range(128))-C
N={x:{x^(1<<i) for i in range(7)}&V for x in V}
for x in V:
    d={x:0}
    Q=deque([x])
    while Q:
        u=Q.popleft()
        for v in N[u]:
            if v not in d:
                d[v]=d[u]+1
                Q.append(v)
    assert d=={y:(x^y).bit_count() for y in V}
s=[[1 if i==-1 or not(x>>i&1) else -1 for x in sorted(V)] for i in range(-1,7)]
assert all(sum(a*b for a,b in zip(s[i],s[j]))==120*(i==j) for i in range(8) for j in range(8))
L=sorted(x for x in V if not x.bit_count()%2)
assert len(L)==56 and all(x^1 in N[x] for x in L) and len({x^1 for x in L})==56
print('120 vertices; exact spectrum 420 (1), -60 (7), 0 (112); matching number 56.')
