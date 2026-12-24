def label(n):
    assert n>=3
    if n==3:
        return [[5,6,9],[1,10,15],[16,14,7],[3,13,11],[8,2,4],[18,17,12]]
    h=n//2
    A,B,C,D,e,f=[[] for _ in range(6)]
    for i in range(n):
        t=i//2; p=(t-1)%h; q=(t+1)%h; j=(i+1)%n
        A.append(3*(2*p if i%2==0 else 2*t+1)+3)
        B.append(3*(n+j)+3); C.append(3*(2*n-1-i)+2); D.append(3*(n+i)+1)
        e.append(6*t+1 if i%2==0 else 3*(n-1-2*t)+2)
        f.append(6*t+4 if i%2==0 else 3*(n-2-2*q)+2)
    if n%2:
        A[-1]=3*n; e[-1]=3*n-2; f[-1]=2
    E=e[-1:]+e[:-1]; F=f[-1:]+f[:-1]
    L=[A,B,C,D,E,F]
    assert sorted(sum(L,[])) == list(range(1,6*n+1))
    if n%2:
        patch={(0,0):3*n+3,(0,n-1):2,(1,0):4,(1,n-2):3*n+2,(1,n-1):6*n-1,(2,0):3*n,(2,n-1):3*n+6,(3,0):3*n-6,(3,n-1):3*n-5,(4,0):3*n-4,(4,1):3*n+1,(4,n-1):8,(5,0):3*n-2,(5,1):1,(5,n-2):6*n-2,(5,n-1):6*n}
        for (g,i),v in patch.items(): L[g][i]=v
    return L
def verify(n):
    L=label(n); A,B,C,D,E,F=L
    assert sorted(sum(L,[])) == list(range(1,6*n+1))
    W=[]
    for i in range(n):
        j=(i+1)%n
        W += [A[i]+E[i]+E[j],B[i]+F[i]+F[j],A[i]+C[i]+D[i],B[i]+C[j]+D[i]]
    assert sorted(W)==list(range(3*n+3,15*n+1,3)),(n,W)
if __name__=='__main__':
    for n in range(3,501): verify(n)
    print('PASS n=3..500 (498 parameters)')
