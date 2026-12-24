from itertools import combinations
count=0
for n in range(1,5):
    edges=list(combinations(range(n),2))
    for mask in range(1<<len(edges)):
        ns=[1<<i for i in range(n)]
        for j,(u,v) in enumerate(edges):
            if mask>>j&1: ns[u]|=1<<v;ns[v]|=1<<u
        full=(1<<n)-1
        def union(S,N):
            a=0
            for v,Nv in enumerate(N):
                if S>>v&1:a|=Nv
            return a
        G=[ns[i]|(1<<(i+n)) for i in range(n)] + [(1<<i)|(1<<(i+n)) for i in range(n)]
        feasible={S for S in range(1<<(2*n)) if all(Nv & ~union(S&~(1<<v),G) for v,Nv in enumerate(G))}
        dom={D for D in range(1<<n) if union(D,ns)==full}
        assert feasible=={(full^D)<<n for D in dom}
        md={D for D in dom if all(D&~(1<<v) not in dom for v in range(n) if D>>v&1)}
        ms={S for S in feasible if all(S|(1<<v) not in feasible for v in range(2*n) if not S>>v&1)}
        assert ms=={(full^D)<<n for D in md}
        assert min(map(int.bit_count,ms))==n-max(map(int.bit_count,md))
        assert max(map(int.bit_count,ms))==n-min(map(int.bit_count,md))
        count+=1
print("PASS",count,"labelled hosts (n<=4), all feasible and maximal sets")
