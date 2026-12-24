from audit import cut,subsets
def example(k,N,odd):
    a,b=0,1
    ZA=list(range(2,2+N+odd))
    ZB=list(range(2+N+odd,2+2*N+odd))
    X={a,*ZA};Y={b,*ZB}
    E={(b,u) for u in ZA}|{(a,v) for v in ZB}
    for Z,root,j in [(ZA,a,k),(ZB,b,k-odd)]:
        E|={(Z[2*i],Z[2*i+1]) for i in range(j)}
        E|={(root,z) for z in Z[2*j:]}
    if odd:E.add((a,b))
    return E,X,Y
def check(k,N,odd):
    E,X,Y=example(k,N,odd);c=cut(E,X)
    assert 2*c-len(E)==2*k
    for A in subsets(X,k):
        for B in subsets(Y,k):assert cut(E,(X-A)|B)<=c
if __name__=='__main__':
    for k in (1,2,3):
        for odd in (0,1):
            check(k,2*k+1,odd)
            print(k,odd,'PASS')
