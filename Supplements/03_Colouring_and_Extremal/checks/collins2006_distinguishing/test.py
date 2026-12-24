"""Constructive audit of the >=4 algorithm on random hosts and explicit twin modules."""
from itertools import combinations
from random import Random
rng=Random(1906)

def twins(G):
    D={}
    for u in range(len(G)):D.setdefault(frozenset(G[u]),set()).add(u)
    return list(D.values())

def inner4(G):
    ans=set()
    for C in twins(G):pass
    for v in range(len(G)):
        for T0 in combinations(G[v],3):
            B=set(T0)
            for A0 in combinations(set.intersection(*(G[b] for b in B)),3):
                A=set(A0)
                if A&B or v not in A:continue
                ex=[G[u]-B for u in A]
                if not all(len(x)==1 for x in ex):continue
                C=set.union(*ex)
                if len(C)!=3 or C&(A|B):continue
                for E0 in combinations(set.intersection(*(G[c] for c in C)),3):
                    E=set(E0)
                    if E&(A|B|C):continue
                    ans|=A|C
    return ans

def bip(G):
    C={0:0};Q=[0]
    for u in Q:
        for v in G[u]:
            if v in C:
                if C[v]==C[u]:return False
            else:C[v]=1-C[u];Q.append(v)
    return True

def connected(G):
    Q=[0];S={0}
    for u in Q:
        for v in G[u]-S:S.add(v);Q.append(v)
    return len(S)==len(G)

def refine(G,C):
    C=list(C)
    while True:
        keys=[(C[u],tuple(sorted(C[v] for v in G[u]))) for u in range(len(G))]
        ids={s:i for i,s in enumerate(sorted(set(keys)))}
        B=[ids[s] for s in keys]
        if len(set(B))==len(set(C)):return B
        C=B

def check(G):
    n=len(G);D=max(map(len,G));assert D>=4 and connected(G) and not bip(G)
    classes=twins(G);kin=[next(len(T) for T in classes if v in T) for v in range(n)]
    inner=inner4(G) if D==4 else set()
    allow={v for v in range(n) if kin[v]>=D-2 or v in inner}
    colors=set(range(2*D-2));ordinary=colors-{0}
    if len(allow)==n:
        assert D==4 and all(len(c)==2 for c in classes)
        # quotient odd cycle, each class size two.
        C=[-1]*n
        def Qne(i):return {j for j,T in enumerate(classes) if G[next(iter(classes[i]))]&T}
        assert all(len(Qne(i))==2 for i in range(len(classes)))
        path=[0];prev=-1
        while len(path)<len(classes):
            nx=Qne(path[-1])-{prev,0}
            if prev==-1:nx=Qne(0)
            if len(path)==len(classes)-1:nx-=set(path)
            t=next(iter(nx));prev=path[-1];path.append(t)
        for i,j in enumerate(path):
            c=2 if i==0 else i%2
            for z,v in enumerate(sorted(classes[j])):C[v]=2*c+z
        assert all(C[u]!=C[v] for u in range(n) for v in G[u])
        return
    r=min(set(range(n))-allow)
    C={r:0}
    for c,v in enumerate(sorted(G[r]),1):C[v]=c
    F=set(C)
    crit=[(set(T),set(G[next(iter(T))])) for T in classes if len(T)==D-1 and len(G[next(iter(T))])==D]
    paired=[];single=[]
    for i,(A,B) in enumerate(crit):
        inds=[j for j,(T,H) in enumerate(crit) if j!=i and B&T]
        assert len(inds)<=1
        if not inds:single.append((A,B));continue
        j=inds[0]
        if j<i:continue
        A1,B1=crit[j];p=next(iter(B-A1));p1=next(iter(B1-A))
        assert G[p]&A==A and G[p1]&A1==A1 and p1 not in G[p]
        paired.append((A,A1,p,p1))
    def color_group(P,available):
        assert len(P)<=len(available)
        for u,c in zip(sorted(P),sorted(available)):C[u]=c
        F.update(P)
    def forbid(H):return {C[v] for v in H}
    while len(F)<n:
        progressed=False
        for A,A1,p,p1 in paired:
            if (A|A1|{p,p1})<=F:continue
            if p1 in F and p not in F:A,A1,p,p1=A1,A,p1,p
            if p not in F:continue
            assert (not A&F or A<=F) and (not A1&F or A1<=F)
            if A<=F:
                used={C[v] for v in A};left=colors-used
                assert p1 not in F and not A1&F
                c=min(used-{0}-forbid((G[p1]-A1)&F))
                C[p1]=c;F.add(p1);color_group(A1,left)
            else:
                assert not A1&F and (G[p]-A)<=F
                if p1 not in F:
                    C[p1]=min(ordinary-{C[p]}-forbid(G[p1]&F));F.add(p1)
                assert C[p]!=C[p1]
                ca={C[p1]}|set(sorted(colors-{C[p],C[p1]})[:D-2])
                color_group(A,ca);color_group(A1,colors-ca)
            progressed=True;break
        if progressed:continue
        for A,B in single:
            if A&F or not B&F:continue
            assert len(B&F)<D,(D,'bad critical invariant')
            color_group(A,colors-forbid(B&F));progressed=True;break
        if progressed:continue
        v=min(i for i in range(n) if i not in F and G[i]&F);H=G[v]&F
        P={i for i in range(n) if i not in F and G[i]&F==H}
        g=len(P);h=len(H)
        assert g<=D-1
        avail=ordinary-forbid(H)
        if g<=len(avail):color_group(P,avail);continue
        if P<=allow and len(colors-forbid(H))>=g:
            color_group(P,colors-forbid(H));continue
        assert h==g==D-1,(D,h,g,'uncovered')
        assert len(avail)==g-1
        for a,b in combinations(sorted(P),2):
            if b in G[a] or G[a]==G[b]:continue
            Z=P-{a,b};col=[min(avail)]+sorted(avail-{min(avail)})
            cand={a:col[0],b:col[0],**dict(zip(sorted(Z),col[1:]))}
            x=next(iter(G[a]-H),None);y=next(iter(G[b]-H),None)
            new=F|P;fixed=F|Z
            if x is None or y is None or x in Z or y in Z or (G[x]&fixed)!=(G[y]&fixed):
                C.update(cand);F|=P;progressed=True;break
            assert x!=y and x not in new and y not in new
            C.update(cand)
            xx=ordinary-forbid(G[x]&new);yy=ordinary-forbid(G[y]&new)
            pair=next(((i,j) for i in xx for j in yy if i!=j),None)
            if pair:
                C[x],C[y]=pair
                F|=P|{x,y};progressed=True;break
            for u in P:del C[u]
        assert progressed,(D,'failed near group')
    assert set(C)==set(range(n)) and all(C[u]!=C[v] for u in range(n) for v in G[u])
    assert all(C[v]!=0 for v in set(range(n))-allow-{r})
    # Seed with established unique root and use ordinary color refinement.
    R=refine(G,[(C[i],i==r) for i in range(n)])
    assert len(set(R))==n,(D,n,'pinning')
def build(n,E):
    G=[set() for i in range(n)]
    for u,v in E:G[u].add(v);G[v].add(u)
    return G
def random_graph(n,D):
    e=[(i,i+1) for i in range(n-1)]
    G=build(n,e)
    # sparse random connected host with varying degrees
    for _ in range(n*D*2):
        u,v=rng.sample(range(n),2)
        if len(G[u])<D and len(G[v])<D and rng.random()<0.6:
            G[u].add(v);G[v].add(u)
    return G
def pair_fixture(D,links):
    g=D-1;A=list(range(g));B=list(range(g,2*g));p=2*g;p1=p+1
    E=[(a,b) for a in A for b in B]+[(p,a) for a in A]+[(p1,b) for b in B]
    # attach both outer vertices through a triangle / common junction
    j=2*g+2;E.extend([(p,j),(p1,j+1),(j,j+1),(j+1,j+2),(j+2,j)])
    return build(j+3,E)
def single_fixture(D):
    g=D-1;A=list(range(g));B=list(range(g,g+D));z=g+D
    E=[(a,b) for a in A for b in B]+[(b,z+i) for i,b in enumerate(B)]
    # connect the external tips into a nonbip cycle with a triangle.
    E += [(z+i,z+i+1) for i in range(D-1)]+[(z,z+2)]
    return build(z+D,E)
for D in (4,5,6,7,8):
    check(pair_fixture(D,1));check(single_fixture(D))
    cnt=0
    for n in range(D+1,40):
        for it in range(10):
            G=random_graph(n,D)
            if max(map(len,G))!=D or bip(G):continue
            check(G);cnt+=1
    print(D,'PASS random',cnt,'plus modules',flush=True)
