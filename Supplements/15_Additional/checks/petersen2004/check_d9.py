def make(k):
    h = (k-1)//2
    big = [(2,2),(4,2),(10,1),(4,1),(8,2),(6,2),(2,1),(8,1),(6,1),(10,2),(1,1),(0,1)]
    small = [(2,3),(4,3),(2,4),(4,4),(6,3),(8,3),(8,4),(6,4),(10,3),(10,4),(0,2),(1,2)]
    five = [(2,2),(4,2),(2,3),(4,3),(6,3),(8,3),(8,2),(6,2),(10,2),(10,3),(0,1),(1,1)]
    table, caps, trades = {
            3:(small,[1,8],[(0,2),(1,2)]),
            5:(five,[62,11],[(1,1),(1,0)]),
            7:(small,[16,1],[(3,0),(1,3)]),
            9:(small,[1,20],[(2,0),(1,2)])}.get(k,
                   (big,[12*k+2,12*k+1],[(4,6),(2,0)]))
    def base(i):
        a,b = table[i]
        return a*k+b
    def p(t):
        return t//2 if not t%2 else h+1+t//2
    def q(t):
        return (t+1)%k
    U,V,S,I,H,F = ([] for _ in range(6))
    for t in range(k):
        for j in (0,1):
            for idx, dest in enumerate((U,V,S,I)):
                dest.append(base(2*idx+j)+2*p(t))
            H.append(base(8+j) + (2*(k-1-p(t)) if j==0 else 2*p(q(t))))
            F.append(base(10+j)+q(t))
    A = [t for t in range(k) if not t%2 and t<k-1]
    B = [t for t in range(k) if t not in A]
    for j,(a,b) in enumerate(trades):
        assert a<=len(A) and b<=len(B)
        for t in A[:a]+B[:b]:
            i=2*t+j
            I[i],F[i]=F[i],I[i]
    assert sorted(U+V+S+I+H+F+caps)==list(range(1,12*k+3))
    ws=[]
    for i in range(2*k):
        j,l=(i+1)%(2*k),(i+2)%(2*k)
        ws.append(U[i]+U[j]+U[l]+V[i]+V[l]+H[i]+H[j]+S[i]+S[l]+I[i]+F[i])
    wc=[caps[j]+sum(V[i]+I[i] for i in range(j,2*k,2)) for j in (0,1)]
    if k==5:
        ws+=wc
    else:
        assert abs(wc[0]-wc[1])==9
    ws.sort()
    assert ws == [ws[0]+9*i for i in range(len(ws))]
    return ws,wc
for k in range(3,102,2):
    make(k)
print("50 odd cases checked")

