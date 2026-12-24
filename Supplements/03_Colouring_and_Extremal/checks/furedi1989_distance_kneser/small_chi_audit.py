"""Exact finite coloring tests; independent of topological proof."""
from itertools import combinations

def adj(t,d,N):
    sets=list(combinations(range(N),t))
    a=[set() for _ in sets]
    for i,A in enumerate(sets):
        for j in range(i):
            if all(abs(x-y)>=d for x in A for y in sets[j]):
                a[i].add(j);a[j].add(i)
    return sets,a

def colorable(a,k):
    # Only use DSATUR branching, with first-use color symmetry.
    R=set(range(len(a)));C={}
    def rec(used):
        if not R:return True
        v=max(R,key=lambda i:(len({C[j] for j in a[i] if j in C}),len(a[i]&R),i))
        forbidden={C[j] for j in a[v] if j in C}
        R.remove(v)
        for c in range(min(k,used+1)):
            if c in forbidden:continue
            C[v]=c
            if rec(max(used,c+1)):return True
            del C[v]
        R.add(v);return False
    return rec(0)

def remove_dominated(a):
    live=set(range(len(a)))
    while True:
        order=sorted(live,key=lambda i:len(a[i]&live))
        gone=False
        for ix,v in enumerate(order):
            if v not in live: continue
            A=a[v]&live
            if any(w in live and A<=a[w] for w in order[ix+1:]):
                live.remove(v);gone=True
        if not gone:break
    vs=sorted(live);rep={v:i for i,v in enumerate(vs)}
    return [{rep[u] for u in a[v]&live} for v in vs]

count=0
for t in (2,3):
 for d in (1,2,3):
    for k in (2,3,4):
        N=d*(k-1)+2*t-1
        S,a=adj(t,d,N)
        def up(A):
            return min(k-1,min(A)//d)
        assert all(up(S[i])!=up(S[j]) for i in range(len(a)) for j in a[i])
        b=remove_dominated(a)
        assert not colorable(b,k-1),(t,d,k,N,len(b))
        print(t,d,k,N,len(a),len(b),'PASS');count+=1
print('PASS',count,'finite instances')
