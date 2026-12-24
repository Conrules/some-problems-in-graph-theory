"""All labeled split presentations through seven vertices, exact subset predicates."""
def audit(c,b,edges):
    n=c+b
    allm=(1<<n)-1
    C=(1<<c)-1
    I=allm^C
    rows=[C for _ in range(c)]+[1<<j for j in range(c,n)]
    for i in range(c):
        for j in range(b):
            if (edges>>(i*b+j))&1:
                rows[i]|=1<<(c+j)
                rows[c+j]|=1<<i
    dom=[]
    count=[]
    for T in range(1<<n):
        owners=0
        uncovered=False
        for N in rows:
            x=N&T
            if not x: uncovered=True
            elif not (x&(x-1)): owners|=x
        dom.append(not uncovered)
        count.append(owners.bit_count())
    er=[]
    for T in range(1<<n):
        er.append(all(count[T|(1<<v)]<=count[T] for v in range(n) if not (T>>v)&1))
    def minimal(T,prop):
        U=(T-1)&T
        while U!=T:
            if prop[U]: return False
            if U==0: break
            U=(U-1)&T
        return True
    min_e=[]
    for T in range(1<<n):
        E=False
        AA=T&C
        if AA and not (AA&(AA-1)):
            c0=(AA.bit_length()-1)
            R=T&I
            if rows[c0]&I&~R==0:
                Z=sum(1<<i for i in range(c) if not rows[i]&R)
                E=bool(Z) and all(rows[j]&Z==Z for j in range(c,n) if not (R>>j)&1)
        assert (dom[T] or E)==er[T]
        assert minimal(T,er)==(minimal(T,dom) if dom[T] else True) if er[T] else True
        if er[T] and minimal(T,er): min_e.append(T.bit_count())
    alpha=max(T.bit_count() for T in range(1<<n) if all((T&rows[i]).bit_count()==1 for i in range(n) if (T>>i)&1))
    assert min(min_e)==min(T.bit_count() for T in range(1<<n) if dom[T])
    assert max(min_e)==alpha

if __name__=='__main__':
    for n in range(1,8):
        N=0
        for c in range(n+1):
            b=n-c
            for E in range(1<<(c*b)):
                audit(c,b,E)
                N+=1
        print(n,N,flush=True)
