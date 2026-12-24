from fractions import Fraction as F
from functools import lru_cache
def radius2(n):
    best=F(1);arg=(n-1,0)
    for D in range(1,n):
        R=n-1-D
        for k in range(1,min(D,R)+1):
            a=1+R//k;b=1+(R+k-1)//k
            q=min(F(n-1,D),F(a),1+F(D-1,b))
            if k<D:q=min(q,F(D))
            if q>best:best,arg=q,(D,k)
    return best,arg
# independent recursion: rooted subtree of exact size s; root degree d with parent degree p.
# check feasibility by maximizing total degree of children, whose own states satisfy q.
def feasible(n,q):
    A=q.numerator;B=q.denominator
    @lru_cache(None)
    def subtree(s,d,p):
        if d==1:return s==1 and p*B>=A
        if s<d or d>n-1:return False
        return children(s-1,d-1,d)*B>=A*d-B*p
    @lru_cache(None)
    def children(s,k,p):
        if k==0:return 0 if s==0 else -10**6
        if s<k:return -10**6
        best=-10**6
        for a in range(1,s-k+2):
            for d in range(1,a+1):
                if subtree(a,d,p):
                    rest=children(s-a,k-1,p)
                    if rest>=0:best=max(best,d+rest)
        return best
    return any(children(n-1,d,d)*B>=A*d for d in range(1,n))
def ceil(fr):return -(-fr.numerator//fr.denominator)
def minorder(q):
    s=ceil(q);D=1+ceil((q-1)*s)
    k=ceil((q-1)*D/(s-1))
    return 1+D+(s-1)*k
if __name__=='__main__':
    for n in range(2,82):
        q,args=radius2(n)
        assert feasible(n,q)
        vals=sorted({F(p,d) for p in range(1,n) for d in range(1,p+1)})
        lo=vals.index(q);hi=len(vals)
        while hi-lo>1:
            mid=(lo+hi)//2
            if feasible(n,vals[mid]):lo=mid
            else:hi=mid
        assert vals[lo] == (F(2) if n == 8 else q)
        print(n,vals[lo],q,args,'radius2' if vals[lo]==q else 'nonradius2','PASS',flush=True)
    for d in range(1,14):
        for p in range(2*d+1,16*d):
            q=F(p,d);s=ceil(q)
            D=1+ceil((q-1)*s);k=ceil((q-1)*D/(s-1));n=minorder(q)
            assert k<=D and min(F(n-1,D),F(s),1+F(D-1,s),F(D))>=q
            assert 1+ceil(q*(D+1))>=n
    print('PASS low orders and rational threshold construction')
