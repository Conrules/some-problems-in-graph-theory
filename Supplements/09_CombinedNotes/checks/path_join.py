"""Exhaust all translated label-set pairs for the join of two 4-vertex paths."""
from itertools import combinations, permutations

def path_masks(S):
    result = set()
    for a,b,c,d in permutations(S):
        if a < d:
            w = { (a+b)%22, (b+c)%22, (c+d)%22 }
            if len(w)==3:
                result.add(sum(1<<i for i in w))
    return result

def cross(S):
    return [sum(1 << ((a+b)%22) for a in S) for b in range(22)]

count=pass_cross=0
full=(1<<22)-1
for T in combinations(range(1,22),3):
    A=(0,)+T
    C=cross(A)
    left=path_masks(A)
    for B in combinations([i for i in range(1,22) if i not in A],4):
        count+=1
        u,v,w,z=B
        mask=C[u]|C[v]|C[w]|C[z]
        if mask.bit_count()!=16: continue
        pass_cross+=1
        R=path_masks(B)
        for a in left:
            assert (a & mask) or (full ^ mask ^ a) not in R
assert count==4069800
print("PASS: disjoint path-label sets",count,"with distinct cross sums",pass_cross,"solutions 0")
