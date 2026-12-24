"""BCC16.24(b)(c), standard-library constructor and checker."""
from itertools import permutations

SMALL = {
    1: [0,1], 4: [0,4,2,5,6], 5: [0,5,2,4,3,7],
    8: [0,8,2,9,4,7,5,6,10], 9: [0,9,2,10,4,8,5,7,6,11],
}
def construct(n):
    """Return one unsigned cyclic order and the signed words for every rotation."""
    m=n+1
    fix=None
    if n in SMALL:
        p=SMALL[n]
    elif n%4 in (2,3):
        # An explicit graceful C_m: jump one high label after floor((m+1)/4).
        r=(m+1)//4
        v=[i//2 if i%2==0 else m-i//2-int(i//2>=r) for i in range(m)]
        assert sorted(abs(v[i]-v[i-1]) for i in range(m))==list(range(1,m+1))
        p=[v[0]]+v[:0:-1]
    else:
        # Barrientos's nearly graceful C_m.
        q=(m+1)//2 if m%4==1 else m//2
        v=[0]+[m+2-i//2 if i%2==0 else (i+1)//2+int(i>=q) for i in range(2,m+1)]
        assert sorted(abs(v[i]-v[i-1]) for i in range(m))==list(range(1,m))+[m+1]
        p=[v[0]]+v[:0:-1]
        d=next(d for d in range(1,n+1) if d%2==(n+1)%2 and 3*d>n-3)
        fix=d
    b=[y-x for x,y in zip(p,p[1:])]
    a=list(map(abs,b))
    assert sorted(a)==list(range(1,n+1))
    for j in range(n):
        z=b[j:]+b[:j]
        if fix is not None and j in (n-2,n-1):
            i=z.index(fix)
            z[i]=-z[i]
        yield a[j:]+a[:j],z

def check(n):
    latin=[]
    for a,s in construct(n):
        assert list(map(abs,s))==a
        S={0};x=0
        for b in s:
            x=(x+b)%(2*n+1)
            assert x not in S,(n,a,s)
            S.add(x)
        latin.append(a)
    target=set(range(1,n+1))
    assert all(set(row)==target for row in latin)
    assert all(set(col)==target for col in zip(*latin))

def signs_exist(a):
    n=len(a); M=2*n+1
    def go(i,last,used):
        if i==n:return True
        for sign in (-1,1):
            q=(last+sign*a[i])%M
            if not used>>q&1 and go(i+1,q,used | 1<<q):return True
        return False
    return go(1,a[0],1|1<<a[0])

if __name__=="__main__":
    for n in (*range(1,251),999,1000,1001,1002):
        check(n)
    assert all(signs_exist(a) for n in range(1,7) for a in permutations(range(1,n+1)))
    assert not signs_exist((1,7,6,2,4,3,5))
    print("Pass: (b)(c) n=1..250, 999..1002; (a) short witness verified.")

