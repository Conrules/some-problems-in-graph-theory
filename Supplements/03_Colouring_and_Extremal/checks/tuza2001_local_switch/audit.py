from itertools import combinations
def example(k,t):
    r=2*k
    A0,A1,B0,B1=[list(range(i*r,(i+1)*r)) for i in range(4)]
    N=4*r+2*t
    X=set(A0+A1+list(range(4*r,4*r+t)))
    Y=set(B0+B1+list(range(4*r+t,N)))
    E={(a,b) for a in A0 for b in B1}|{(a,b) for a in A1 for b in B0}
    for v in range(4*r,N):E.add((A0[0],v));E.add((B0[0],v))
    return E,X,Y
def cut(E,X):return sum((u in X)!=(v in X) for u,v in E)
def subsets(X,k):
    for i in range(k+1):
        for z in combinations(sorted(X),i):yield set(z)
def check(k,t):
    E,X,Y=example(k,t)
    best=cut(E,X)
    assert 2*best==len(E)+8*k*k
    assert len(X)==len(Y)
    actual_left=set(range(2*k))|set(range(4*k,6*k))
    assert cut(E,actual_left)==len(E)
    count=0
    for A in subsets(X,k):
        for B in subsets(Y,k):
            assert cut(E,(X-A)|B)<=best
            count+=1
    return count
if __name__=='__main__':
    for k,t in [(1,1),(1,8),(2,1),(2,3),(3,1)]:
        print(k,t,check(k,t),flush=True)
    print('PASS')
