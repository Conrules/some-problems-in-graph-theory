from collections import deque
from itertools import combinations
adj=[{6},{6},{0,1,4},{0,1,5,6},{0,1,3},{0,1,2},{2}]
parts=[0,0,1,1,2,2,2]
for i,j in combinations(range(7),2):
    assert ((j in adj[i])+(i in adj[j]))==int(parts[i]!=parts[j])
def exact(s,k):
    d={s:0};q=deque([s])
    while q:
        u=q.popleft()
        for v in adj[u]:
            if v not in d:d[v]=d[u]+1;q.append(v)
    return {v for v in d if d[v]==k}
R=[exact(i,2) for i in range(7)]
assert R==[{2},{2},{3,6},{2},{5,6},{4,6},{0,1,4}]
assert min(len(S) for k in range(1,8) for S in combinations(range(7),k) if set.union(*(R[i] for i in S))==set(range(7)))==4
adj=[{2,3},{2,3},{4,5},{4,5},{0,1},{0,1}]
assert [exact(i,3) for i in range(6)]==[{1},{0},{3},{2},{5},{4}]
print('K223 2-step and K222 3-step exact-distance assertions verified')
