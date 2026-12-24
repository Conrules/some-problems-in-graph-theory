from collections import deque
def test(l):
    n=2*l+1;w=2*l
    E={tuple(sorted((i,(i+1)%l))) for i in range(l)}
    E|={tuple(sorted((j,l+i))) for i in range(l) for j in ((i-1)%l,(i+1)%l)}
    E|={(l+i,w) for i in range(l)}
    assert len(E)==4*l
    def base(t):
        if t==0:
            v=[3]+[1+i%2 for i in range(l-1)]
            u=v[:];u[0]=3; e=(l,w)
        elif t==1:
            v=[3,3]+[1+i%2 for i in range(l-2)]
            u=v[:];u[0]=u[1]=2;e=(0,1)
        else:
            v=[1,3]+[2-i%2 for i in range(l-2)]
            u=v[:];u[1]=1;e=(0,l+1)
        return v+u+[3],e
    def sole(c,e):
        assert c[e[0]]==c[e[1]]
        c=[1 if t==c[e[0]] else t for t in c] if c[e[0]]==1 else [1 if t==c[e[0]] else c[e[0]] if t==1 else t for t in c]
        src,dst=e;c[dst]=4
        # choose internal path types 2,3 in increasing order.
        P=None
        for (a,b) in E:
            x=b if a==src else a if b==src else -1
            if x<0 or x==dst:continue
            for y in range(n):
                if y==src or y==dst or y==x:continue
                if tuple(sorted((x,y))) in E and tuple(sorted((y,dst))) in E:
                    P=(x,y);break
            if P:break
        assert P is not None
        if c[P[0]]>c[P[1]]:c=[3 if t==2 else 2 if t==3 else t for t in c]
        assert all(c[a]!=c[b] for a,b in E)
        arcs={(a,b) if c[a]<c[b] else (b,a) for a,b in E}
        adj=[[] for _ in range(n)]
        for a,b in arcs:adj[a].append(b)
        dep=set()
        for a,b in arcs:
            seen={a};queue=[x for x in adj[a] if x!=b]
            while queue:
                x=queue.pop()
                if x in seen:continue
                seen.add(x);queue.extend(adj[x])
            if b in seen:dep.add(tuple(sorted((a,b))))
        assert dep=={e},(l,e,dep,c)
    done=set()
    for t in range(3):
        c,e=base(t)
        assert all(c[a]!=c[b] for a,b in E if (a,b)!=e)
        for shift in range(l):
            for sign in (1,-1):
                def f(i):return i if i==w else i//l*l+(sign*(i%l)+shift)%l
                d=[0]*n
                for i in range(n):d[f(i)]=c[i]
                ep=tuple(sorted(map(f,e)));done.add(ep);sole(d,ep)
    assert done==E
    return len(done)
print('PASS explicit sole-dependent arc for all',sum(test(l) for l in range(5,50,2)),'edges, odd cycles 5..49')
