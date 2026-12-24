M = [(121,642),(833,26),(8,758),(132,842),(680,261),(290,525),
     (529,460),(788,195),(70,417),(411,32),(47,208)]
assert len(M) == 11
assert all(0 <= L < 1024 and 0 <= R < 1024 and not (L & R) for L,R in M)
assert all(any(L >> k & 1 for L,R in M) and any(R >> k & 1 for L,R in M)
           for k in range(10))
for u,(L,R) in enumerate(M):
    for v,(U,V) in enumerate(M[u+1:],u+1):
        assert ((L & V) | (R & U)).bit_count() == 3, (u,v)
print("Verified 55 pairs; every edge multiplicity is exactly 3.")

