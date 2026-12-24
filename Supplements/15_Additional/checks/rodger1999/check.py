from collections import Counter, deque
from itertools import combinations

def e(u,v):
    return tuple(sorted((u,v)))

def odd(m, offsets=None):
    offsets = offsets or {}
    F={(i,r):set() for i in range(m) for r in (0,1)}
    for i in range(m):
        for j in range(1,(m+1)//2):
            u,v=(i-j)%m,(i+j)%m
            for r in (0,1):
                for a in (0,1):
                    b=a^r^offsets.get((i,j),0)
                    F[i,r].add(e(2*u+a,2*v+b))
    return F

def frame(n):
    if n==2:
        raise ValueError("No factorization for n=2")
    if n%2:
        return odd(n)
    if n==4:
        a=[(1,2),(3,6),(5,7)]
        g=lambda x:2*(x%4)+x//4
        return {(i,r):{e(g((u+i+4*r)%8),g((v+i+4*r)%8)) for u,v in a}
                for i in range(4) for r in (0,1)}
    m=n-1
    L=[[] for _ in range(m)]
    tags={}
    for i in range(m):
        for j in (1,2):
            u,v=(i-j)%m,(i+j)%m
            tags[e(u,v)]=(i,j)
            L[u].append(v)
            L[v].append(u)
    todo=[0]
    circuit=[]
    while todo:
        u=todo[-1]
        if L[u]:
            v=L[u].pop()
            L[v].remove(u)
            todo.append(v)
        else:
            circuit.append(todo.pop())
    cyc=circuit[::-1][:-1]
    assert len(cyc)==2*m
    cnt=Counter()
    lifts=[]
    for u in cyc:
        lifts.append(2*u+cnt[u])
        cnt[u]+=1
    assert sorted(lifts)==list(range(2*m))
    modified={}
    flips={}
    extra=[set(),set()]
    for k,(u,v) in enumerate(zip(lifts,lifts[1:]+lifts[:1])):
        i,j=tags[e(u//2,v//2)]
        r=j-1
        flips[i,j]=r^(u%2)^(v%2)
        modified[i,r]=u,v
        extra[k%2].add(e(u,v))
    F=odd(m,flips)
    for (i,r),(u,v) in modified.items():
        F[i,r].remove(e(u,v))
        F[i,r].add(e(u,2*m))
        F[i,r].add(e(v,2*m+1))
    F[m,0],F[m,1]=extra
    return F

def verify(n):
    F=frame(n)
    assert set(F)=={(i,r) for i in range(n) for r in (0,1)}
    actual=Counter()
    for (i,r),M in F.items():
        M=set(M)|{(2*i,2*i+1)}
        assert sorted(x for E in M for x in E)==list(range(2*n))
        assert sum(u//2==v//2 for u,v in M)==1
        actual.update(M)
    expected=Counter(combinations(range(2*n),2))
    expected.update((2*i,2*i+1) for i in range(n))
    assert actual==expected

if __name__=="__main__":
    for n in range(1,101):
        if n!=2:
            verify(n)
    print("Exact factorization checks passed for n=1 and n=3,...,100.")

