# Exact, dependency-free proof checker for K_(3,2,2).
from itertools import combinations
M=16
U=set(range(M))
def edge_sums(A,B,C):
    return [x+y for X,Y in ((A,B),(A,C),(B,C)) for x in X for y in Y]
# All normalized cases; swapping endpoints and multiplying by an odd unit
# allows the two labels of B to be 0 and gcd(d,16).
expected={1:[((5,11,15),(2,9)),((2,6,12),(8,15))],2:[],4:[],8:[]}
for b in (1,2,4,8):
    rows=[]
    for C in combinations(sorted(U-{0,b}),2):
        F={0,b,*C}
        E={(x+y)%M for x in (0,b) for y in C}
        if len(E)!=4:continue
        # Exact covers by three translates of F.
        L={a:{(a+x)%M for x in F} for a in U-F}
        for A in combinations(sorted(L),3):
            if len(E|L[A[0]]|L[A[1]]|L[A[2]])==M: rows.append((A,C))
    assert set(rows)==set(expected[b]), (b,rows)
    for A,C in rows:
        minspan=M*2
        for u in range(1,M,2):
            for t in range(M):
                X,Y,Z=[[(u*x+t)%M for x in L] for L in (A,(0,b),C)]
                s=edge_sums(X,Y,Z)
                assert len(set(z%M for z in s))==M
                minspan=min(minspan,max(s)-min(s))
                assert max(s)-min(s)>M-1
        assert minspan==17
print('Normalized cases:',expected,'all affine inverse images non-sequential')
