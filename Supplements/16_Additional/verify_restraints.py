"""Exhaustive test of all nonconstant 4-restraints for the 37-vertex graph.
Run with Python 3.10 or later. No external dependencies.
"""
from itertools import combinations
from collections import defaultdict
from functools import lru_cache

cells = [(0,1,2),(3,4,5),(6,7),(8,9),(10,11)]
rings = [cells[i] + cells[(i+2)%5] for i in range(5)]
rings = [r if len(r)==5 else r+(r[0],) for r in rings]
edges = {(min(u,v),max(u,v)) for i,A in enumerate(cells)
         for u in A for v in cells[i-1]}
assert len(edges)==29
back = [[u for u,v in edges if v==i] for i in range(12)]
colours = range(4)

def extend(c):
    if len(c)==12:
        yield c
    else:
        for a in colours:
            if all(c[j]!=a for j in back[len(c)]):
                yield from extend(c+(a,))

cores = list(extend(()))
assert len(cores)==18600
# The obstruction to freeness already occurs in the core.
bad = (2,1,0, 0,2,1, 0,2, 0,1, 2,0)
assert not any(c[8]==1 and all(x!=y for x,y in zip(c,bad)) for c in cores)

avoid = [[0]*4 for _ in range(12)]
blocked = defaultdict(int)
options = []
for num,c in enumerate(cores):
    bit = 1 << num
    for v,x in enumerate(c):
        avoid[v][x] |= bit
    choices = []
    for i,R in enumerate(rings):
        for a,b in combinations(colours,2):
            if all(c[v] in (a,b) for v in R):
                key = (i,tuple(a+b-c[v] for v in R))
                blocked[key] |= bit
                choices.append(key)
    options.append(choices)

# Bit masks group uncovered core colourings by number of available
# witnesses. Any of the uncovered colourings can be used for branching.
@lru_cache(None)
def buckets(free):
    groups = [0]*16
    for num,choices in enumerate(options):
        size = sum((free>>i)&1 for i,_ in choices)
        groups[size] |= 1 << num
    return groups

nodes = trivial = cases = 0
def search(M,free,nonconstant):
    global nodes,trivial
    nodes += 1
    if not M:
        if nonconstant or free:
            raise AssertionError("nonconstant cover")
        trivial += 1
        return
    for size,group in enumerate(buckets(free)):
        S = M & group
        if S:
            break
    if size==0:
        return
    index = (S & -S).bit_length()-1
    for i,pattern in options[index]:
        if (free>>i)&1:
            search(M & ~blocked[i,pattern],free ^ (1<<i),
                   nonconstant or any(pattern))

first = {A[0] for A in cells}
def restrictions(v,last,used,M):
    global cases
    if v==12:
        cases += 1
        search(M,31,used>1)
    else:
        for x in range(0 if v in first else last, min(4,used+1)):
            restrictions(v+1,x,max(used,x+1),M & ~avoid[v][x])

restrictions(0,0,0,(1<<len(cores))-1)
print(len(cores),cases,nodes,trivial)
assert (cases,nodes,trivial)==(50663,600730,1)
