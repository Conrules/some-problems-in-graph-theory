"""Independent finite exercise of structural root selection and 4-colour extension.
Uses only stdlib; no finite tests are taken as proof of universal claim."""
# Import utilities without running the >=4 suite.
from itertools import combinations
from random import Random
from pathlib import Path
exec(Path(__file__).with_name('test.py').read_text().split('for D in (4,5,6,7,8):')[0])
rng=Random(7309)
def jgraph(G,r):
    return [(a,b) for a,b in combinations(sorted(G[r]),2) if (G[a]&G[b])-{r}]
def check3(G):
    n=len(G); assert connected(G) and not bip(G) and max(map(len,G))<=3
    if max(map(len,G))==2:
        order=[0,next(iter(G[0]))]
        while len(order)<n:order.append(next(iter(G[order[-1]]-{order[-2]})))
        C={v:(0 if i==0 else 1+i%2) for i,v in enumerate(order)}
        return C,'cycle'
    if n==4 and all(len(a)==3 for a in G):return dict(enumerate(range(4))),'K4'
    classes=twins(G);size={v:len(T) for T in classes for v in T}
    tris=[(r,a,b) for r in range(n) for a,b in combinations(G[r],2) if b in G[a]]
    r=None
    for v,a,b in tris:
        x=G[v]-{a,b}
        if not x or not (next(iter(x)) in G[a] or next(iter(x)) in G[b]):
            r=v;C={r:0,a:1,b:2}
            if x:C[next(iter(x))]=1
            typ='triangle';break
    if tris:assert r is not None
    if r is None:
        roots=[v for v in range(n) if jgraph(G,v) and len({frozenset(G[a]) for a in G[v]})==len(G[v])]
        if not roots:
            if not any(jgraph(G,v) for v in range(n)):return None,'girth'
            # canonical paired twin-class modules, contract cores.
            T=[A for A in classes if len(A)==2]
            pairs=[]
            for i,A in enumerate(T):
                for B in T[i+1:]:
                    if B<=G[next(iter(A))]:
                        p=G[next(iter(A))]-B;q=G[next(iter(B))]-A
                        assert len(p)<=1 and len(q)<=1 and p|q
                        pairs.append((A,B,p,q))
            gone=set().union(*(a|b for a,b,p,q in pairs));keep=sorted(set(range(n))-gone);idx={v:i for i,v in enumerate(keep)}
            E=[(idx[u],idx[v]) for u in keep for v in G[u] if v in idx and u<v]
            S=set()
            for A,B,p,q in pairs:
                assert not S&(A|B|p|q); S|=A|B|p|q
                if p and q:E.append((idx[next(iter(p))],idx[next(iter(q))]))
            F=build(len(keep),E)
            ans,kind=check3(F)
            if ans is None:return None,'contract-to-girth'
            C={u:ans[idx[u]] for u in keep}
            for A,B,p,q in pairs:
                if not p:A,B,p,q=B,A,q,p
                cp=C[next(iter(p))];cq=C[next(iter(q))] if q else next(iter(set(range(4))-{cp}))
                assert cp!=cq
                a={cq,next(iter(set(range(4))-{cp,cq}))};b=set(range(4))-a
                C.update(zip(sorted(A),sorted(a)));C.update(zip(sorted(B),sorted(b)))
            assert all(C[u]!=C[v] for u in range(n) for v in G[u])
            return C,'contract'
        r=roots[0];J=jgraph(G,r);N=set(G[r]);C={r:0}
        assert len(J) in (1,2,3)
        typ='square'+str(len(J))
        def common(a,b):return next(iter((G[a]&G[b])-{r}))
        if len(J)==1:
            a,b=J[0]; s=common(a,b);u=G[a]-{r,s};v=G[b]-{r,s}
            C.update({a:1,b:1,s:2});C.update((z,2) for z in u);C.update((z,3) for z in v)
            rem=N-{a,b}
            if rem:
                c=next(iter(rem)); ccolor=2
                # if c and u are endpoints of paired module, choose 3
                for A in classes:
                    if len(A)!=2 or not A<=G[c]:continue
                    for B in classes:
                        if len(B)==2 and B<=G[next(iter(A))]:
                            end=G[next(iter(B))]-A
                            if end&u:ccolor=3
                C[c]=ccolor
        elif len(J)==2:
            b=next(v for v in N if sum(v in x for x in J)==2);a,c=sorted(N-{b})
            s,t=common(a,b),common(b,c)
            C.update({a:1,b:1,c:1,s:2,t:3});C.update((z,2) for z in G[a]-{r,s});C.update((z,3) for z in G[c]-{r,t})
        else:
            a,b,c=sorted(N);S=(G[a]&G[b]&G[c])-{r};C.update((z,1) for z in N)
            if S:
                s=next(iter(S));C[s]=2
                X=sorted(set.union(*(G[z]-{r,s} for z in N)))
                C.update(zip(X,[2,3] if len(X)==2 else [0,2,3]))
                typ+='b'
            else:
                C.update(zip([common(a,b),common(a,c),common(b,c)],[0,2,3]));typ+='a'
    initial=set(C);F=set(C);assert all(C[u]!=C[v] for u in F for v in G[u]&F)
    crit=[(A,G[next(iter(A))]) for A in classes if len(A)==2 and len(G[next(iter(A))])==3]
    single=[];pairs=[]
    for i,(A,B) in enumerate(crit):
        ix=[j for j,(T,H) in enumerate(crit) if i!=j and T&B]
        if not ix:single.append((A,B));continue
        j=ix[0]
        if j<i:continue
        A1,B1=crit[j]
        pairs.append((A,A1,next(iter(B-A1)),next(iter(B1-A))))
    def forbid(H):return {C[v] for v in H}
    def cg(P,avail):
        assert len(P)<=len(avail),(typ,P,avail,G,C)
        for u,c in zip(sorted(P),sorted(avail)):C[u]=c
        F.update(P)
    while len(F)<n:
        done=False
        for A,B,p,q in pairs:
            if A|B<=F:continue
            if p not in F and q not in F:continue
            assert not (A|B)&F,(typ,'initial core',G,C)
            if p not in F:A,B,p,q=B,A,q,p
            if q not in F:cg({q},{1,2,3}-forbid(G[q]&F)-{C[p]})
            assert C[p]!=C[q]
            ca={C[q],next(iter(set(range(4))-{C[p],C[q]}))}
            cg(A,ca);cg(B,set(range(4))-ca);done=True;break
        if done:continue
        for A,B in single:
            if A&F or not B&F:continue
            avail={1,2,3}-forbid(B&F)
            cg(A,avail if len(avail)>=2 else set(range(4))-forbid(B&F));done=True;break
        if done:continue
        v=next(v for v in range(n) if v not in F and G[v]&F);H=G[v]&F
        P={i for i in range(n) if i not in F and G[i]&F==H}
        avail={1,2,3}-forbid(H)
        cg(P,avail if len(avail)>=len(P) else set(range(4))-forbid(H))
    assert all(C[u]!=C[v] for u in range(n) for v in G[u])
    # Root structural invariants and full rooted refinement (latter may be weaker than true pinning).
    if tris:
        if len(G[r])==2: cand=[u for u in range(n) if C[u]==0 and len(G[u])==2 and any(v in G[w] for v,w in combinations(G[u],2))]
        else:cand=[u for u in range(n) if C[u]==0 and len(forbid(G[u]))<len(G[u]) and any(v in G[w] for v,w in combinations(G[u],2))]
    else:cand=[u for u in range(n) if C[u]==0 and len(jgraph(G,u))==len(jgraph(G,r)) and len(G[u])==len(G[r]) and all(C[a]==C[b] for a,b in jgraph(G,u))]
    assert cand==[r],(typ,'root',G,C,cand,r)
    R=refine(G,[(C[i],i==r) for i in range(n)])
    assert len(set(R))==n,(typ,'pinning',G,C)
    return C,typ
if __name__=='__main__':
    from collections import Counter
    ct=Counter()
    # All labelled connected nonbipartite graphs through six points.
    for n in range(3,7):
        E=list(combinations(range(n),2))
        for bits in range(1<<len(E)):
            edges=[e for i,e in enumerate(E) if bits>>i&1]
            if len(edges)<n:continue
            G=build(n,edges)
            if max(map(len,G))>3 or not connected(G) or bip(G):continue
            _,kind=check3(G);ct[kind]+=1
    print('all labelled n<=6',dict(ct),flush=True)
    for n in range(7,45):
        for it in range(150):
            G=random_graph(n,3)
            if bip(G):continue
            _,kind=check3(G);ct[kind]+=1
    for D in [3]:
        for G in [pair_fixture(D,1),single_fixture(D)]:
            _,kind=check3(G);ct[kind]+=1
    print('PASS total',sum(ct.values()),dict(ct),flush=True)
