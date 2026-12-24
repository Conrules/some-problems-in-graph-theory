"""Exact check of the direction obstruction on a 7-antihole."""
from itertools import product,combinations
# For C7, maximum independent sets (the complement's maximum cliques).
for n in (7,9,11):
    r=n//2
    q=[set(t) for t in combinations(range(n),r) if not any((i-j)%n in (1,n-1) for i,j in combinations(t,2))]
    assert len(q)==n and all(sum(i in c for c in q)==r for i in range(n))
    assert set(map(frozenset,q))=={frozenset((i+2*j)%n for j in range(r)) for i in range(n)}
    print('maximal cardinality cliques',n,'PASS')
# e_i directions must be three different types on every T_i.
assert not any(all(len({v[i],v[(i-2)%7],v[(i-4)%7]})==3 for i in range(7)) for v in product(range(3),repeat=7))
print('C7 direction assignments: PASS (all 2187 impossible)')
# minimal 4-wise Helly obstruction would create four distinct arcs, all four triples each using every direction; impossible.
assert not any(all(len({v[j] for j in range(4) if j!=i})==3 for i in range(4)) for v in product(range(3),repeat=4))
print('4-element minimal Helly obstruction: PASS')
