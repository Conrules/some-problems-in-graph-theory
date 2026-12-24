from itertools import combinations,product
def construct(n,clauses):
    S=['a','w','z']+[(i,t) for i in range(n) for t in ('x','y','r','s')]
    V=list(S); E=set()
    def edge(a,b): E.add(frozenset((a,b)))
    def outside(u,ns=()):
        assert u not in V;V.append(u)
        for v in ns:edge(u,v)
    for x,y in combinations(S,2):edge(x,y)
    outside('qz',['z']);outside('qa',['a']);outside('pw',['a','w'])
    outside('t0');edge('t0','qz');edge('t0','pw');edge('qa','pw');edge('qz','pw')
    for v in S:
        if v not in ('a','z'):
            outside(('g',v),['z',v])
    for i in range(n):
        x,y,r,s=((i,t) for t in ('x','y','r','s'))
        outside(('pair',i),[x,y]);outside(('anchors',i),[r,s])
        for h in (r,s):
            U=('U',h);outside(U,['a'])
            for l in (x,y):
                H=('H',h,l);outside(H,[h,l]);edge(U,H)
            edge(("H",h,x),("H",h,y))
    for j,ls in enumerate(clauses):
        outside(('clause',j),[(i,'x' if sign else 'y') for i,sign in ls])
    ids={x:i for i,x in enumerate(V)}
    N=[1<<i for i in range(len(V))]
    for x,y in E:
        i,j=ids[x],ids[y];N[i]|=1<<j;N[j]|=1<<i
    return S,V,N
def external(T,N):
    chosen=[i for i in range(len(N)) if T>>i&1]
    Dom=0
    for i in chosen:Dom|=N[i]
    P=[]
    for i in chosen:
        rest=0
        for j in chosen:
            if i!=j:rest|=N[j]
        p=N[i]&~rest
        if p:P.append(p)
    for u in range(len(N)):
        if T>>u&1:continue
        if N[u]&~Dom and not any(p&~N[u]==0 for p in P):
            return False
    return True
def audit(n,clauses):
    S,V,N=construct(n,clauses);m=len(S);full=(1<<m)-1
    exp={full}
    for bits in product([0,1],repeat=n):
        if all(any(bits[i]==sign for i,sign in c) for c in clauses):
            T=(1<<1)|(1<<2)
            for i,b in enumerate(bits):
                T|=(1<<(3+4*i+(0 if b else 1)))|(1<<(5+4*i))|(1<<(6+4*i))
            exp.add(T)
    got={T for T in range(1<<m) if external(T,N)}
    assert got==exp,(n,clauses,got^exp)
if __name__=='__main__':
    import random
    rng=random.Random(20261223)
    for n in (1,2,3):
        for j in range(40):
            clauses=[[(rng.randrange(n),rng.randrange(2)) for k in range(1+rng.randrange(3))] for _ in range(rng.randrange(8))]
            audit(n,clauses)
    print('PASS 120 formula instances, all subsets of S; n<=3')
