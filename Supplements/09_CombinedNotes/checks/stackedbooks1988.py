def labels(n):
    small = {
        1: ((2,1,3), [(5,0,6)]),
        2: ((8,0,3), [(4,6,1),(5,9,2)]),
        4: ((12,4,17), [(10,0,7),(11,1,8),(16,14,19),(5,15,20)]),
    }
    if n in small:
        return small[n]
    q = 5*n+2
    if n%2:
        k = (n-1)//2
        C,B0,B1 = 4*k+2,6*k+3,7*k+4
        u,v,w = 5*k+3,4*k+2,5*k+2
        p = [(3*k,3*k+1,6*k+2)]
    else:
        k = (n-2)//2
        C,B0,B1 = 4*k+4,6*k+6,7*k+7
        u,v,w = 5*k+5,4*k+4,5*k+4
        p = [(4*k+3,3*k+1,2*k),(10*k+11,6*k+4,3*k+2)]
    p += [(2*j+d,B+k-1-j,C+2*j+d)
          for d,B in enumerate((B0,B1)) for j in range(k)]
    return (u,v,w), [((a-u)%q,(b-v)%q,(c-w)%q) for a,b,c in p]

def verify(n):
    (u,v,w), pages = labels(n)
    q = 5*n+2
    assert len(pages) == n
    vertex = [u,v,w]
    edges = [(u+v)%q,(v+w)%q]
    for x,y,z in pages:
        vertex.extend((x,y,z))
        edges.extend(sum(e)%q for e in [(u,x),(v,y),(w,z),(x,y),(y,z)])
    assert len(vertex) == len(set(vertex)) == 3*n+3
    assert all(0<=a<q for a in vertex)
    assert sorted(edges) == list(range(q))

for n in range(1,1003):
    verify(n)
print("Verified n=1,...,1002; the general proof is by interval tiling.")

