from itertools import combinations
def irr(S,ns):
    return all(any((nw&S)==1<<v for nw in ns) for v in range(len(ns)) if S>>v&1)
def maxsets(ns):
    n=len(ns)
    F={s for s in range(1<<n) if irr(s,ns)}
    return F,[s for s in F if all(s|(1<<v) not in F for v in range(n) if not s>>v&1)]
def union(S,ns):
    out=0
    while S:
        b=S&-S;out|=ns[b.bit_length()-1];S-=b
    return out
count=0
for n in range(1,4):
    edges=list(combinations(range(n),2))
    for mask in range(1<<len(edges)):
        H=[1<<v for v in range(n)]
        for j,(u,v) in enumerate(edges):
            if mask>>j&1:H[u]|=1<<v;H[v]|=1<<u
        F,ms=maxsets(H);IR=max(s.bit_count() for s in F)
        G=[1<<i for i in range(5*n)]
        # indices a_i=i,b_i=n+i,p_i=2n+i,q_i=3n+i,leaf_i=4n+i
        def edge(u,v):
            G[u]|=1<<v;G[v]|=1<<u
        for i in range(n):
            edge(i,n+i);edge(i,2*n+i);edge(2*n+i,4*n+i)
            for j in range(n):
                if H[i]>>j&1:edge(n+i,3*n+j)
        FG,MG=maxsets(G)
        for D in F:
            S=D|(D<<n)
            assert S in FG
            ext=[s for s in MG if S&s==S]
            assert ext and all(not (union(s,G)&(D<<4*n)) for s in ext)
        Ds=set()
        for s in MG:
            D=((~union(s,G))>>4*n)&((1<<n)-1)
            assert D in F
            assert (s&D)==D and (s&(D<<n))==D<<n
            Ds.add(D.bit_count())
        assert max(Ds)==IR
        count+=1
print("PASS",count,"labelled hosts; all irredundant/maximal sets")
