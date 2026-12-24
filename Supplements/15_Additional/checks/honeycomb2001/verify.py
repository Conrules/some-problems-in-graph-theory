def check(m, n, d):
    assert m*n > 1 and d in (3, 5)
    hb = int(n % 2 == 1)
    X = [(c,r) for c in range(1,n+2) for r in range(m+1)
         if (c,r) != (n+1,0 if hb else m)]
    Y = [(c,r) for c in range(n+1) for r in range(m+1)
         if (c,r) != (0,0)]
    H = [(c,r) for c in range(1,n+1) for r in range(m+1)]
    A = [(s,t) for s in range(n+1) for t in range(m+1)
         if (s,t) not in ((0,0),(n,0 if hb else m))]
    B = [(s,t) for s in range(n+1) for t in range(m)]
    F = [(c,r) for c in range(1,n+1) for r in range(m)]
    Rx = lambda c,r: (n+1-c)*(m+1)+m-r + int(hb and c == n+1)
    Ry = lambda c,r: (n-c)*(m+1)+m-r+1
    Rh = (lambda c,r: r*n+c) if d == 5 else (lambda c,r: (m-r)*n+c)
    Ra = lambda s,t: s*(m+1)+t-int(hb and s == n)
    Rb = (lambda s,t: (m-1-t)*(n+1)+s+1) if d == 5 else (lambda s,t: t*(n+1)+s+1)
    Rf = (lambda c,r: (n-c)*m+r+1) if d == 5 else (lambda c,r: (c-1)*m+m-r)
    labels = {}
    offset = 0
    for name, indices, rank in zip("XYHABF",(X,Y,H,A,B,F),(Rx,Ry,Rh,Ra,Rb,Rf)):
        ranks = [rank(*p) for p in indices]
        assert sorted(ranks) == list(range(1, 1+len(indices)))
        labels.update({(name,*p): offset+rank(*p) for p in indices})
        offset += len(indices)
    labels[("outer",)] = offset+1
    assert sorted(labels.values()) == list(range(1,offset+2))
    edge = {}
    for c,r in H: edge["H",c,r] = (("X",c,r),("Y",c,r))
    for s,t in A: edge["A",s,t] = (("Y",s,t),("X",s+1,t))
    for s,t in B:
        edge["B",s,t] = (("Y",s,t+(1-s%2)),("X",s+1,t+(s%2)))
    assert all(v in labels for uv in edge.values() for v in uv)
    assert len(set(frozenset(uv) for uv in edge.values())) == len(edge)
    incidences = {e:0 for e in edge}
    weights = {}
    for c,r in F:
        p = r+c%2
        verts = [("X",c,r),("Y",c,r),("X",c,r+1),("Y",c,r+1),
                 ("Y",c-1,p),("X",c+1,p)]
        ids = [("H",c,r),("H",c,r+1),("A",c-1,p),("A",c,p),("B",c-1,r),("B",c,r)]
        vertices = {u for e in ids for u in edge[e]}
        assert set(verts) == vertices and len(vertices) == 6
        assert all(sum(u in edge[e] for e in ids) == 2 for u in vertices)
        reached = {verts[0]}
        for _ in range(5):
            reached |= {u for e in ids if set(edge[e]) & reached for u in edge[e]}
        assert reached == vertices
        for e in ids: incidences[e] += 1
        weights[c,r] = sum(labels[k] for k in verts+ids+[("F",c,r)])
    assert all(x in (1,2) for x in incidences.values())
    assert sum(x == 1 for x in incidences.values()) == 4*(m+n)-2 > 6
    assert all(w == weights[1,0]-d*(m*(c-1)+r) for (c,r),w in weights.items())
for m in range(1,31):
    for n in range(1,31):
        if m*n > 1:
            for d in (3,5): check(m,n,d)
print("1,798 cases checked")

