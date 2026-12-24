"""Independent exact vertex-color partition verifier; Python standard library only."""
from itertools import combinations

def fixture(h,k,l):
    n=h+k+l; a=0; b=h
    E=set(combinations(range(h),2))|set(combinations(range(h,h+k),2))|{(a,b)}
    E|={(x,z) for z in range(h+k,n) for x in (a,b)}
    return n,E

def bad_pairs(n,E):
    A=[set() for _ in range(n)]
    for u,v in E:
        A[u].add(v);A[v].add(u)
    return {(i,j) for i,j in combinations(range(n),2) if not A[i]&A[j]}

def criterion(n,E):
    B=bad_pairs(n,E); assert len(B)<=n*(n-1)//2
    if not B:return False
    if any(all((i,j) in B for i,j in combinations(t,2)) for t in combinations(range(n),3)):return False
    for (u,v),(x,y) in combinations(B,2):
        if len({u,v,x,y})!=4:continue
        edge=lambda a,b: tuple(sorted((a,b))) in E
        if not (edge(u,x) and edge(v,y) or edge(u,y) and edge(v,x)):return False
    return True

def partitions(n,merges):
    # Restricted-growth strings with exactly n-merges blocks.
    def rec(a,nb,left):
        if len(a)==n:
            if left==0:yield tuple(a)
            return
        if n-len(a)<left:return
        yield from rec(a+[nb],nb+1,left)
        if left:
            for j in range(nb):
                yield from rec(a+[j],nb,left-1)
    return rec([],0,merges)

def valid(E,col):
    pairs={tuple(sorted((col[u],col[v]))) for u,v in E}
    return len(pairs)==len(E)

count=0
for h in range(3,6):
 for k in range(h,6):
  for l in range(1,4):
    n,E=fixture(h,k,l);assert criterion(n,E)
    assert any(valid(E,col) for col in partitions(n,1))
    assert not any(valid(E,col) for col in partitions(n,2))
    for edge in E:
        F=E-{edge};assert not criterion(n,F),(h,k,l,edge)
        assert any(valid(F,col) for col in partitions(n,2)),(h,k,l,edge)
        # For n<=10 independently rule out even fewer colors.
        if n<=10:assert not any(valid(F,col) for col in partitions(n,3)),(h,k,l,edge)
        count+=1
    print(h,k,l,n,'PASS',len(E),flush=True)
print('PASS total edge deletions',count)
