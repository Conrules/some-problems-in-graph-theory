"""Finite checks for the distance-labelling paper. Standard Python 3.10+.

Parameters: t labels per vertex, minimum separation d=r+1,
N=2t+2r+i slots, numbered from 0. The target cycle has 2m+1 vertices,
m=ceil(t/i). No external graph library, SAT solver or data file is needed.
"""
from collections import Counter
from itertools import combinations, product
from math import comb


def check(condition, detail):
    if not condition:
        raise ValueError(detail)


def consecutive(start, length):
    return tuple(range(start, start+length))


def cycle_labelling(t, r, i):
    """Cycle -> universal graph. This direction needs only r>=0, 1<=i<=t."""
    N = 2*t+2*r+i
    m = (t+i-1)//i
    result = [consecutive(0, t), consecutive(N-t, t)]
    for j in range(1, m+1):
        u = min(t, j*i)
        result.append(consecutive(r+u, t))
        if j < m:
            result.append(consecutive(0, u) + consecutive(N-t+u, t-u))
    check(len(result) == 2*m+1, (t,r,i))
    for A,B in zip(result, result[1:] + result[:1]):
        check(len(set(A)) == t and min(A) >= 0 and max(A) < N, A)
        check(all(abs(a-b)>r for a in A for b in B), (A,B))
    return result


def position(A, t, r, i):
    """Universal graph -> cycle. A is a sorted zero-based tuple."""
    N = 2*t+2*r+i
    m = (t+i-1)//i
    a,b = A[0],A[-1]
    if a >= r+1 and b <= N-r-2:
        return 2 * min(m, (a-r+i-1)//i)
    if a <= i and b >= N-1-i:
        for z in range(1,t):
            if A[z]-A[z-1]-1 >= t+2*r:
                return 2 * min(m-1, (z+i-1)//i) + 1
        return 0  # isolated
    if b < N-t-r:
        return 0
    if a >= t+r:
        return 1
    return 0 if a == 0 else 1


def examine(t, r, i, direct=False):
    N = 2*t+2*r+i
    m = (t+i-1)//i
    V = list(combinations(range(N), t))
    check(len(V)==comb(N,t), N)
    phi = {A: position(A,t,r,i) for A in V}
    edges, runs = Counter(), Counter()
    for A in V:
        pool = [b for b in range(N) if all(abs(a-b)>r for a in A)]
        for B in combinations(pool, t):
            if A >= B:
                continue
            x,y = sorted((phi[A],phi[B]))
            check(y-x in (1, 2*m), (t,r,i,A,B,x,y))
            edges[x,y] += 1
            order = sorted(A+B)
            z = 1 + sum((a in A)!=(b in A) for a,b in zip(order,order[1:]))
            runs[z] += 1
    if direct:
        # A different edge scan: test every unordered pair of vertices.
        total = 0
        for A,B in combinations(V,2):
            if all(abs(a-b)>r for a in A for b in B):
                total += 1
                check((phi[A]-phi[B]) % (2*m+1) in (1,2*m), (A,B))
        check(total==sum(edges.values()),total)
        print("direct unordered pairs",comb(len(V),2))
        print("runs",sorted(runs.items()))
        print("edges between cycle positions",sorted(edges.items()))
    print(f"t={t} d={r+1} N={N} i={i}  V={len(V)} E={sum(edges.values())} C={2*m+1}")
    return len(V),sum(edges.values())


def interval_samples():
    """Exact integer arithmetic for a rational grid on the sphere.
    A finite sanity check only. The topological argument is in the paper.
    """
    count=0
    for k in range(2,6):
        for x in product(range(-3,4),repeat=k):
            S=sum(max(a,0) for a in x)
            if sum(x)!=0 or S==0:
                continue
            for t,d in product(range(1,6),range(1,5)):
                N=d*(k-1)+2*t-1
                den=2*S
                plus,minus=set(),set()
                left=0
                for a in x:
                    width=(2*t-1)*abs(a)
                    if a:
                        mark=plus if a>0 else minus
                        mark.update(v for v in range(1,N+1)
                                    if left<den*v<left+width+den)
                    left+=width+d*den
                check(len(plus)>=t and len(minus)>=t,(x,t,d))
                check(all(abs(a-b)>=d for a in plus for b in minus),(x,t,d))
                count+=1
    print("sphere samples with exact arithmetic",count)


if __name__ == "__main__":
    print("Main gap, indices 0 through 16")
    check(examine(4,3,3,True)==(2380,3507),"main case")
    print("C5 using 16 slots",cycle_labelling(4,3,2))
    cases=0
    for t in range(2,6):
        for r in range(1,5):
            for i in range(1,min(t-1,r)+1):
                if (t,r,i)==(4,3,3):
                    continue
                examine(t,r,i)
                cases+=1
    print("additional homomorphism checks",cases)
    n=0
    for t,r in product(range(1,21),range(21)):
        for i in range(1,t+1):
            cycle_labelling(t,r,i)
            n+=1
    print("cycle constructions",n)
    interval_samples()
    print("All checks passed.")

