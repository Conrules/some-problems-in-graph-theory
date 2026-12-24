from itertools import combinations
E=[(0,1),(1,2)]
for side,center in enumerate((0,2)):
    for i in range(5):
        s=3+side*10+2*i; E.extend([(center,s),(s,s+1)])
assert len(E)==22 and len({v for e in E for v in e})==23
P=[0,0,1]+[i for j in range(5) for i in (2+j,2+(j+1)%5)]+[i for j in range(5) for i in (2+j,2+(j+2)%5)]
Q=[0,2,1]+[i for ab in zip([1,2,3,4,5],[0,3,4,5,2]) for i in ab]+[i for ab in zip([0,2,3,4,5],[1,4,5,2,3]) for i in ab]
def complete(c,k):
    return set(combinations(range(k),2)) <= {tuple(sorted((c[u],c[v]))) for u,v in E}
assert complete(P,7) and sum(P[u]==P[v] for u,v in E)==1
assert complete(Q,6) and all(Q[u]!=Q[v] for u,v in E)
print('PASS 23-point known witness, pseudo-7/proper-6; nonexistence of proper-7 is the degree argument in the proof.')
