from functools import lru_cache
def ordinary(l, d, hooked=False):
    # Returns pairs (a,b) of positions with differences d..d+l-1.
    full=(1<<(2*l+int(hooked)))-1
    if hooked: full ^= 1<<(2*l-1)
    def dfs(j,U):
        if j<d:return [] if not U else None
        P=U&(U>>j)
        while P:
            b=P&-P;P^=b
            R=dfs(j-1,U^b^(b<<j))
            if R is not None:return [(b.bit_length(),b.bit_length()+j)]+R
        return None
    return dfs(d+l-1,full)
@lru_cache(None)
def doubles(l,d):
    if l==0:return ()
    if d==2 and l==1:return ((1,3,2,4),)
    if d==2 and l==2:return ((1,3,6,8),(2,5,4,7))
    hooked=(l%4 in (2,3)) if d==1 else (l%4 in (1,2))
    P=ordinary(l,d,hooked)
    assert P is not None
    M=sorted(P,key=lambda p:p[1]-p[0])
    return tuple((a,b,4*l+1-b,4*l+1-a) if hooked else (a,b,2*l+a,2*l+b) for a,b in M)
def construct(k,n):
    if n==1:return (0,{1: tuple(2*i for i in range(1,k+1))})
    s=(n+1)//2; q=2*k*n; H={}
    def push(low,anchor):
        H.setdefault(low,[]).append(s+anchor)
    for i in range(1,s+1):
        push(2*s,i+s)
        push(0,q-2*s+i)
    start=2*s
    d0=2 if n%2 else 1
    for l,c in [(s+1-d0,k-s),(s-d0,s)]:
        P=doubles(l,d0)
        for _ in range(c):
            for d,(a,b,c0,e) in enumerate(P,d0):
                assert b-a==e-c0==d
                push(s-d,start+a)
                push(s+d,start+e)
            start+=4*l
    if n%2:
        for i in range(1,k+1):
            push(s+1,start+2*i)
        start+=2*k
    assert start==q-2*s
    return s,H
def verify(k,n,h,H):
    q=2*k*n
    assert len(H)==n and all(len(L)==k for L in H.values())
    allv=[h]+list(H)+[x for L in H.values() for x in L]
    assert len(set(allv))==len(allv) and min(allv)==0 and max(allv)==q
    assert max([h]+list(H)) < min(x for L in H.values() for x in L)
    edges=[w for t,L in H.items() for x in L for w in (x-t,x-h)]
    assert sorted(edges)==list(range(1,q+1))
if __name__=="__main__":
    import sys
    K=int(sys.argv[1]) if len(sys.argv)>1 else 12
    for k in range(1,K+1):
        for n in range(1,2*k+1):
            h,H=construct(k,n);verify(k,n,h,H)
    print("PASS for",K*(K+1),"parameters; constructive check only; theorem is general")
