from itertools import combinations
from random import Random

def vertex_cover(n,E):
    return min(b.bit_count() for b in range(1<<n) if all(b>>u&1 or b>>v&1 for u,v in E))

def reduced(n,E):
    # independent reduced stable-cut optimization: enumerate variable AND partner colors,
    # compute unique majority clause colors and all leaf colors from their owners.
    C=2*n+1
    ds=[0]*n
    for u,v in E:ds[u]+=1;ds[v]+=1
    f=max(ds)*C
    best=10**9
    for b in range(1<<n):
        s=[b>>i&1 for i in range(n)]
        inside=[(s[u]+s[v]==0) for u,v in E]
        c=[0]*n
        for (u,v),z in zip(E,inside):
            if z:c[u]+=C;c[v]+=C
        for z in range(1<<n):
            p=[z>>i&1 for i in range(n)]
            ns=[C*ds[i]+c[i]+p[i] for i in range(n)]
            if not all((ns[i]<=C*ds[i]) if s[i] else (ns[i]>=C*ds[i]+1) for i in range(n)):continue
            # partner majority is already determined by its two opposite leaves.
            count=f+sum(s)+sum(pi+2*(1-pi) for pi in p)+C*sum(inside)
            best=min(best,count)
    assert best==f+n+2*vertex_cover(n,E),(n,E,best)

def physical(n,E,bipartite=False):
    C=2*n+1
    d=[0]*n
    for u,v in E:d[u]+=1;d[v]+=1
    f=C*max(d)
    if bipartite:f+=1
    A=list(range(f));x=list(range(f,f+n));p=list(range(f+n,f+2*n))
    H=[set() for _ in range(f+2*n)]
    X=set(A)
    b=min((b for b in range(1<<n) if all(b>>u&1 or b>>v&1 for u,v in E)),key=int.bit_count)
    def ed(u,v):H[u].add(v);H[v].add(u)
    def vertex():H.append(set());return len(H)-1
    for i in range(n):
        ed(x[i],p[i])
        if b>>i&1:X.add(x[i])
        else:X.add(p[i])
        for _ in range(2):
            l=vertex();ed(l,p[i])
            if b>>i&1:X.add(l)
        for a in A[:C*d[i]]:ed(x[i],a)
    for u,v in E:
        for _ in range(C):
            q=vertex();ed(q,x[u]);ed(q,x[v]);ed(q,f-1 if bipartite else 0)
    for a in A:
        L=f+3*n+1
        if (L+len(H[a]))%2==0:L+=1
        for _ in range(L):ed(a,vertex())
    assert all(len(S)%2 for S in H)
    if bipartite:
        side={0:0};Q=[0]
        for u in Q:
            for v in H[u]:
                if v not in side:side[v]=1-side[u];Q.append(v)
                else:assert side[v]!=side[u]
        assert len(side)==len(H)
    assert all(2*sum((u in X)!=(v in X) for v in S)>len(S) for u,S in enumerate(H))
    assert len(X)==f+n+2*b.bit_count()
    S=set()
    for u in sorted(X):
        assert len(H[u])-2*len(H[u]&S)>0
        S.add(u)
    print('physical',n,len(E),len(H),len(X),'bipartite',bipartite,'PASS')

if __name__=='__main__':
    rng=Random(382)
    count=0
    for n in range(2,6):
        E=list(combinations(range(n),2))
        for b in range(1<<len(E)):
            e=[uv for i,uv in enumerate(E) if b>>i&1]
            if len(set(sum(([u,v] for u,v in e),[])))<n:continue
            reduced(n,e);count+=1
    for n in range(6,9):
        for _ in range(15):
            e=[(i,(i+1)%n) for i in range(n)]+[(i,j) for i,j in combinations(range(n),2) if j-i>1 and (i,j)!=(0,n-1) and rng.random()<.25]
            reduced(n,e);count+=1
    for n in range(2,9):
        for bip in [False,True]:physical(n,list(combinations(range(n),2)),bip)
    print('PASS reduced instances',count)
