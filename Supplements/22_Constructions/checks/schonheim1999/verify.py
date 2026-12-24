"""Construct the BCC17.15 replacement for any valid cyclic signed word."""
from itertools import combinations
from random import Random

def matching(S):
    m=len(S); M=2*m+1
    S=set(S)
    right={}
    def dfs(x,seen):
        for h in range(1,m+1):
            if h in seen or {(x+h)%M,(x-h)%M}<=S: continue
            seen.add(h)
            if h not in right or dfs(right[h],seen):
                right[h]=x
                return True
        return False
    assert all(dfs(x,set()) for x in sorted(S))
    return {x: h if (x+h)%M not in S else -h for h,x in right.items()}

def fill(b):
    m=len(b); M=2*m+1
    p=[0]
    for x in b: p.append((p[-1]+x)%M)
    assert p[-1]==0 and len(set(p[:-1]))==m
    assert sorted(min(x%M,(-x)%M) for x in b)==list(range(1,m+1))
    f=matching(p[:-1])
    return [f[x] for x in p[:-1]]

def check(b):
    m=len(b); M=2*m+1
    c=fill(b)
    assert sorted(map(abs,c))==list(range(1,m+1))
    for i in range(m):
        seq=b[i+1:]+b[:i]+[c[i]]
        assert len(seq)==m
        T={0};x=0
        for z in seq:
            x=(x+z)%M
            assert x not in T
            T.add(x)

def example(m):
    if m%4 in (0,3):
        r=(m+1)//4
        v=[i//2 if i%2==0 else m-i//2-int(i//2>=r) for i in range(m)]
    else:
        q=(m+1)//2 if m%4==1 else m//2
        v=[0]+[m+2-i//2 if i%2==0 else (i+1)//2+int(i>=q) for i in range(2,m+1)]
    M=2*m+1
    return [((v[(i+1)%m]-v[i]+m)%M)-m for i in range(m)]

if __name__=="__main__":
    for m in range(1,8):
        for S in combinations(range(2*m+1),m):
            F=matching(S)
            assert sorted(map(abs,F.values()))==list(range(1,m+1))
            assert all((x+F[x])%(2*m+1) not in S for x in S)
    for m in range(3,201):
        check(example(m))
    r=Random(357)
    for m in [20,35,42,62,100]:
        for _ in range(20):matching(r.sample(range(2*m+1),m))
    print("Pass: all half-sets m<=7; cyclic-word replacements m=3..200.")

