from itertools import combinations, permutations

n = 10
E = {tuple(sorted(e)) for e in ((0,2),(1,3))}
for i in range(5):
    j = (i+1)%5
    E |= {tuple(sorted((i,j))), (i,5+i), (j,5+i)}
def adj(i,j):
    return tuple(sorted((i,j))) in E
def vertices(S):
    return [i for i in range(n) if S>>i&1]
def bip(S):
    c = {}
    for a in vertices(S):
        if a in c:
            continue
        c[a]=0
        Q=[a]
        for u in Q:
            for v in vertices(S):
                if adj(u,v):
                    if v in c:
                        if c[u]==c[v]:
                            return False
                    else:
                        c[v]=1-c[u]
                        Q.append(v)
    return True
N=1<<n
cliques=[S for S in range(1,N)
          if all(adj(i,j) for i,j in combinations(vertices(S),2))]
triangles=[C for C in cliques if C.bit_count()==3]
assert max(map(int.bit_count,cliques))==3
A=[0]*N
T=[0]*N
for S in range(1,N):
    if bip(S):
        A[S]=S.bit_count()
    else:
        A[S]=max(A[S^(1<<i)] for i in vertices(S))
    low=S&-S
    T[S]=min(min(2,C.bit_count())+T[S^C] for C in cliques if C&low and C&S==C)
    # Core coloring 0,3 one color; 1,4 second; 2 third.
    # Wing vertices, each simplicial, can always extend any optimal coloring.
    if not S>>5:
        w=max(C.bit_count() for C in cliques if C&S==C)
        color=[0,1,2,0,1]
        assert all(color[i]!=color[j] for i,j in combinations(vertices(S),2) if adj(i,j))
        if w<3:
            assert bip(S)
assert (A[-1],T[-1])==(7,8)
assert all(a==b for a,b in zip(A[:-1],T[:-1]))
for k in range(3,n+1,2):
    for U in combinations(range(n),k):
        for p in permutations(U[1:]):
            V=(U[0],)+p
            if V[1]>V[-1] or not all(adj(V[i],V[(i+1)%k]) for i in range(k)):
                continue
            if not all(any(w not in U and adj(w,V[i]) and adj(w,V[(i+1)%k])
                           for w in range(n)) for i in range(k)):
                continue
            chords=[(i,j) for i,j in combinations(range(k),2)
                    if 1<j-i<k-1 and adj(V[i],V[j])]
            assert any(a<c<b<d or c<a<d<b for (a,b),(c,d) in combinations(chords,2)), V
print("Perfect 10-vertex graph; alpha2=7, theta2=8; no noncrossing winged odd cycle.")

