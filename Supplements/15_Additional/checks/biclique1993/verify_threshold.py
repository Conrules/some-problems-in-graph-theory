from itertools import combinations

def transpose(rows):
    return list(zip(*rows))

def circ_even(n, A):
    q, B = n - 1, {0, 1, 3}
    return [
        tuple(1 if v == q or (v-s) % q in A
              else 2 if (v-s) % q in B else 0 for v in range(n))
        for s in range(q)
    ]

seeds = {n: circ_even(n,set(A)) for n,A in {
    8: [2,4,5], 10: [2,6,7,8], 12: [2,4,5,8,9],
    14: [2,4,5,6,7,11]
}.items()}
n9 = ["21212100", "01021210", "02221122", "12211111", "22111112",
      "02122101", "22011221", "11111120", "12012202"]
seeds[9] = transpose([tuple(map(int,row)) for row in n9])
M = [(121,642),(833,26),(8,758),(132,842),(680,261),(290,525),
     (529,460),(788,195),(70,417),(411,32),(47,208)]
assert all(not (l&r) for l,r in M)
seeds[11] = [tuple(1 if l >> i & 1 else 2 if r >> i & 1 else 0
                   for l,r in M) for i in range(10)]
n13 = ["0122222102102","2021200011120","0122121010221","1202002210101"]
def cyc(v,s):
    return 12 if v == 12 else 3*(v//3)+(v+s)%3
seeds[13] = [tuple(int(col[cyc(v,s)]) for v in range(13))
             for col in n13 for s in range(3)]

for n in range(8,15):
    cols = seeds[n]
    assert len(cols) == n-1
    assert all(len(col) == n and 1 in col and 2 in col for col in cols)
    for u,v in combinations(range(n),2):
        assert sum(col[u]*col[v]==2 for col in cols) == 3, (n,u,v)
    print(n, "is verified")

