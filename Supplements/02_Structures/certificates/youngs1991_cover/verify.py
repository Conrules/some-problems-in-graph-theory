from collections import defaultdict
from itertools import combinations
import json

def bits(x):
    while x:
        b=x&-x; yield b.bit_length()-1;x-=b

def edges(A):
    return [(i,j) for i in range(len(A)) for j in bits(A[i]) if i<j]

def g6(A):
    b=[int(A[j]>>i&1) for j in range(len(A)) for i in range(j)]
    b+=[0]*(-len(b)%6)
    return chr(63+len(A))+''.join(chr(63+sum(b[i+j]<<(5-j) for j in range(6))) for i in range(0,len(b),6))

def signature(A):
    # sorting signatures by degrees and neighbor degrees only; equivalence always exact tested
    d=[x.bit_count() for x in A]
    return tuple(sorted((d[i],tuple(sorted(d[j] for j in bits(A[i])))) for i in range(len(A))))

def iso(A,B):
    n=len(A)
    if signature(A)!=signature(B):return False
    da=[x.bit_count() for x in A];db=[x.bit_count() for x in B]
    sa=[(da[i],tuple(sorted(da[j] for j in bits(A[i])))) for i in range(n)]
    sb=[(db[i],tuple(sorted(db[j] for j in bits(B[i])))) for i in range(n)]
    poss=[sum(1<<j for j in range(n) if sa[i]==sb[j]) for i in range(n)]
    def rec(P,avail):
        if not avail:return True
        new=[(p.bit_count(),i,p) for i,p in enumerate(P) if p>=0]
        cnt,i,p=min(new)
        if cnt==0:return False
        for j in bits(p):
            Q=P[:];Q[i]=-1
            bj=1<<j
            for u in range(n):
                if Q[u]>=0:
                    Q[u]&=(B[j] if A[i]>>u&1 else ~B[j])&~bj
            if rec(Q,avail^bj):return True
        return False
    return rec(poss,(1<<n)-1)

def maximal(A):
    n=len(A);full=(1<<n)-1
    for i,a in enumerate(A):
        seen=a|(1<<i)
        for j in bits(a):seen|=A[j]
        if seen!=full:return False
    return True

def extend(T): 
    n=len(T[0]);cats=defaultdict(list)
    for A in T:
        for S in range(1,1<<n):
            B=tuple((x&~S)|(1<<n) if S>>i&1 else x for i,x in enumerate(A))+(S,)
            if not maximal(B):continue
            sig=signature(B)
            if any(iso(B,C) for C in cats[sig]):continue
            cats[sig].append(B)
    return [A for C in cats.values() for A in C]

def col(A,k=3):
    n=len(A);full=(1<<n)-1
    def rec(rem,C):
        if not rem:return True
        i=min(bits(rem),key=lambda v:(sum(not(A[v]&x) for x in C),-(A[v]&rem).bit_count()))
        used_empty=False
        for j,x in enumerate(C):
            if A[i]&x:continue
            if x==0:
                if used_empty:continue
                used_empty=True
            C[j]|=1<<i
            if rec(rem^(1<<i),C):return True
            C[j]=x
        return False
    return rec(full,[0]*k)

def critical(A):
    out=[]
    seen=set()
    def rec(B):
        if B in seen:return
        seen.add(B)
        reducible=False
        for i,j in edges(B):
            C=list(B);C[i]^=1<<j;C[j]^=1<<i;C=tuple(C)
            if col(C):continue
            reducible=True;rec(C)
        if not reducible:out.append(B)
    rec(A)
    return out

# Cover orientation: no directed cycles, no directed alternative path for any edge.
# Each acyclic orientation induced by some vertex total order.
# Use Boolean orientation recursion with cycle constraints: every undirected
# simple cycle has >=2 forward and >=2 backward directed edges.
def orient(A):
    E=edges(A);n=len(A);idx={e:i for i,e in enumerate(E)}
    cycs=[]
    def dfs(s,path,mask):
        v=path[-1]
        if len(path)>=4 and A[v]>>s&1 and path[1]<v:
            F=R=0
            for i,j in zip(path,path[1:]+[s]):
                if i<j:F|=1<<idx[i,j]
                else:R|=1<<idx[j,i]
            cycs.append((F,R))
        for w in bits(A[v]&~mask&~((1<<(s+1))-1)):dfs(s,path+[w],mask|1<<w)
    for s in range(n):dfs(s,[s],1<<s)
    # Assign edge bits; bit1 means smaller -> larger, bit0 means reverse.
    # For each cycle, at least two bits must agree with traversal and >=2 disagree.
    nodes=0
    def branch(P,Q):
        nonlocal nodes
        nodes+=1
        while True:
            p=q=0
            for F,R in cycs:
                a=((F&P)|(R&Q)).bit_count();b=((F&Q)|(R&P)).bit_count()
                U=(F|R)&~(P|Q);u=U.bit_count()
                if a+u<2 or b+u<2:return None
                if a+u==2:p|=F&U;q|=R&U
                if b+u==2:q|=F&U;p|=R&U
            if p&q or p&Q or q&P:return None
            if not ((p|q)&~(P|Q)):break
            P|=p;Q|=q
        avail=((1<<len(E))-1)&~(P|Q)
        if not avail:return P
        # prioritize edges in most nearly constrained cycles
        weights=[0]*len(E)
        for F,R in cycs:
            U=(F|R)&avail
            u=U.bit_count()
            if u:
                a=((F&P)|(R&Q)).bit_count();b=((F&Q)|(R&P)).bit_count()
                w=1<<(max(0,8-(u+min(a,b))))
                for j in bits(U):weights[j]+=w
        j=max(bits(avail),key=lambda j:weights[j]);t=1<<j
        x=branch(P|t,Q)
        return x if x is not None else branch(P,Q|t)
    # Global reversal yields symmetry; fix first edge forward.
    P=branch(1,0)
    arcs=None if P is None else [(i,j) if P>>h&1 else (j,i) for h,(i,j) in enumerate(E)]
    return arcs,nodes,len(cycs)

def direct_verify(A,arcs):
    n=len(A);D=[0]*n
    for i,j in arcs:D[i]|=1<<j
    for i,j in arcs:
        # delete direct arc and test reachability
        seen=1<<i;old=0
        while old!=seen:
            old=seen
            for x in bits(old):
                seen|=D[x]&~(1<<j) if x==i else D[x]
        assert not seen>>j&1
        # verify no reverse path (directed cycle)
        seen=1<<j;old=0
        while old!=seen:
            old=seen
            for x in bits(old):seen|=D[x]
        assert not seen>>i&1

T=[(2,1)]
expected={3:1,4:2,5:3,6:4,7:6,8:10,9:16,10:31,11:61,12:147}
out=[]
for n in range(3,13):
    T=extend(T)
    assert len(T)==expected[n],(n,len(T))
    non3=[A for A in T if not col(A)]
    print('n',n,'MTF',len(T),'non3',len(non3),flush=True)
    crit=[]
    for A in non3:
        for B in critical(A):
            if not any(iso(B,C) for C in crit):crit.append(B)
    for A in crit:
        arcs,nodes,cycles=orient(A)
        print(g6(A),len(edges(A)),'cover?',arcs is not None,'nodes',nodes,'cycles',cycles,flush=True)
        assert arcs is None, "unexpected small cover orientation"
        out.append(dict(n=n,g6=g6(A),edges=edges(A),arcs=arcs,nodes=nodes,cycles=cycles))
# known 13 point upper
n=13
A=tuple(sum(1<<((i+j)%n)for j in (1,5,8,12)) for i in range(n))
assert not col(A) and col(A,4)
arcs,nodes,cycles=orient(A);assert arcs is not None;direct_verify(A,arcs)
out.append(dict(n=n,g6=g6(A),edges=edges(A),arcs=arcs,nodes=nodes,cycles=cycles))
print('n13 upper witness',g6(A),'orientation checked',flush=True)
print('Upper bound arcs:', arcs)
