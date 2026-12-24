def check(k):
    assert k>=3 and k%2
    if k==3:
        bases=[(10,3),(2,2),(8,3),(6,3),(2,1),(6,2),(10,4),(8,4),(5,2),(4,1),(1,1),(0,1)]
        C=[5*k+1,8*k+2]; trades=[2,0]
    elif k==5:
        bases=[(9,2),(1,2),(5,2),(9,3),(5,3),(7,3),(7,2),(1,3),(3,2),(0,1),(11,3),(4,2)]
        C=[11*k+2,k+1]; trades=[2,2]
    else:
        bases=[(9,2),(9,1),(4,1),(1,1),(1,2),(4,2),(6,1),(6,2),(8,1),(11,2),(0,1),(3,1)]
        C=[12*k+2,11*k+1]; trades=[5,5]
    def base(i):
        a,b=bases[i]
        return a*k+b
    h=(k-1)//2
    U,V,S,H,I,F=([] for _ in range(6))
    for t in range(k):
        p=t//2 if not t%2 else h+1+t//2
        q=(t+1)%k
        for j in (0,1):
            U.append(base(j)+2*p)
            V.append(base(2+j)+2*p)
            S.append(base(4+j)+2*p)
            H.append(base(6+j)+(2*q if j else 2*(k-1-p)))
            I.append(base(8+j)+k-1-q)
            F.append(base(10+j)+k-1-q)
    for j,count in enumerate(trades):
        for t in range(count):
            i=2*t+j
            I[i],F[i]=F[i],I[i]
    assert sorted(U+V+S+H+I+F+C)==list(range(1,12*k+3))
    W=[]
    for i in range(2*k):
        j,l=(i+1)%(2*k),(i+2)%(2*k)
        W.append(U[i]+U[j]+U[l]+V[i]+V[l]+S[i]+S[l]+H[i]+H[j]+I[i]+F[i])
    caps=[C[j]+sum(V[i]+I[i] for i in range(j,2*k,2)) for j in (0,1)]
    if k==5:
        W+=caps
    else:
        assert abs(caps[0]-caps[1])==6
    W.sort()
    assert W==[W[0]+6*i for i in range(len(W))]
for k in range(3,102,2):
    check(k)
print("50 odd values of k verified for d=6")

