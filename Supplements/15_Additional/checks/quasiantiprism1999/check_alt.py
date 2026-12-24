def label(n):
    assert n>=3
    if n==3:
        return [[17,11,16],[14,3,12],[15,8,13],[2,10,1],[7,18,4],[5,9,6]]
    k=n//2
    a=[0,0,1,2,1,2,2,3,0,3,3,1]
    r=[1,2,3,3,1,1,2,2,3,3,1,2]
    markers={1:(1,2),2:(0,0),3:(1,4)}
    L=[[0]*n for _ in range(6)]
    for g in range(6):
        for i in range(2*k):
            e=2*g+i%2
            u=i//2
            b=u if g in (1,4) else k-1-u
            c=sum(x<=a[e] for x in markers[r[e]]) if n%2 else 0
            L[g][i]=3*(k*a[e]+b+c)+r[e]
    if n%2:
        patch=[(3,9*k+8,12*k+3),(6*k+1,6*k+7,3*k+3),
               (3*k+6,6*k+4,8),(3*k-2,9*k+5,12*k+4),
               (2,12*k+6,9*k+3),(5,3*k+8,3*k+1)]
        for row,data in zip(L,patch):
            row[0],row[2*k-1],row[2*k]=data
    return L

def verify(n):
    X,Y,D,V,Z,T=label(n)
    assert sorted(X+Y+D+V+Z+T)==list(range(1,6*n+1))
    W=[]
    for i in range(n):
        j=(i+1)%n
        W.extend((X[i]+X[j]+Y[i],Y[i]+D[i]+V[j],Z[i]+D[i]+V[i],T[i]+T[j]+Z[i]))
    assert sorted(W)==[3*n+3+3*t for t in range(4*n)]

if __name__=='__main__':
    for n in range(3,1002):
        verify(n)
    print('999 augmented antiprisms verified')


