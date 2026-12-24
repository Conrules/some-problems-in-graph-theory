#!/usr/bin/env python3
"""Exact arbitrary-order edge labeling for every odd ordinary prism C_n □ P_2, n >= 7.
No third-party dependencies. The AP and patch proofs are symbolic, not finite enumeration.
"""
# Exact arbitrary-order affine base_interval check; also numerical base_replay.
TABLES = {0: [((8, -8, 0), (0, -8, -3), (8, -8, 0), 0), ((0, 8, 3), (16, -8, -2), (16, 8, 8), 0), ((0, 8, 7), (24, -8, -6), (40, 8, 8), 0), ((16, 8, 7), (16, -8, -3), (48, 8, 8), 0), ((16, 8, 4), (24, -8, -4), (56, 8, 8), 0), ((16, 8, 8), (8, -8, -3), (32, 8, 8), 0), ((8, 8, 3), (-8, -8, -3), (8, 8, 8), 0), ((8, 8, 8), (8, 8, 8), (24, 8, 8), 0)], 7: [((8, 8, 8), (24, -8, 22), (48, 8, 48), 1), ((16, 8, 18), (24, -8, 21), (56, 8, 56), 1), ((16, 8, 17), (16, -8, 10), (32, 8, 32), 1), ((0, 8, 5), (0, -8, -2), (8, 8, 16), 1), ((8, 8, 13), (24, -8, 15), (40, 8, 40), 1), ((8, 8, 12), (-8, -8, -8), (0, 8, 8), 1), ((0, 8, 4), (16, 8, 20), (24, 8, 24), 1), ((8, -8, 0), (0, 8, 8), (16, 8, 24), 0)], 3: [((-8, -8, -6), (-24, 8, -9), (48, 8, 24), 1), ((-16, -8, -9), (-8, 8, -2), (32, 8, 16), 1), ((-8, -8, -5), (-8, 8, -3), (8, 8, 8), 1), ((8, -8, 0), (0, -8, -5), (8, -8, 0), 0), ((0, 8, 5), (-8, -8, -8), (24, 8, 16), 0), ((-16, -8, -13), (-24, 8, -7), (56, 8, 32), 0), ((-16, -8, -12), (-16, 8, -2), (40, 8, 24), 0), ((-8, -8, -10), (0, 8, 8), (16, 8, 16), 0)], 6: [((-24, 8, -13), (-16, -8, -19), (56, 8, 48), 1), ((-16, -8, -16), (-16, 8, -4), (32, 8, 24), 1), ((0, -8, -4), (0, 8, 2), (8, 8, 8), 1), ((8, 8, 10), (24, -8, 13), (48, 8, 40), 1), ((16, 8, 17), (16, -8, 6), (40, 8, 32), 1), ((8, 8, 9), (8, 8, 7), (24, 8, 16), 1), ((8, -8, 0), (-8, -8, -13), (0, 8, 8), 0), ((0, 8, 5), (0, -8, -8), (24, -8, 8), 0)]}
def base_add(x,y): return tuple(a+b for a,b in zip(x,y))
def base_mul(x,z): return tuple(a*z for a in x)
def base_F(x,t): # substitute t = t[0]*k + t[1]; return affine in k
    return (x[0]+x[1]*t[0],x[2]+x[1]*t[1])
def base_ge1(x): return x[0]>=0 and x[0]+x[1]>=1
def base_interval(x,l):
    A=base_F(x,(0,0));B=base_F(x,(1,l-1))
    if not base_ge1(A) or not base_ge1(B):
        x=base_mul(x,-1);A=base_F(x,(0,0));B=base_F(x,(1,l-1))
    assert base_ge1(A) and base_ge1(B)
    assert abs(x[1])==8
    if x[1]<0:A,B=B,A
    return A,B
def base_symbolic(r,table):
    # Each label residue is covered by consecutive affine rank intervals.
    L={j:[] for j in range(2,10)};W=[]
    for j,(S,R,C,l) in enumerate(table):
        nextS=table[(j+1)%8][0]
        if j==7:nextS=(nextS[0],nextS[1],nextS[2]+nextS[1])
        v=base_add(base_add(S,R),nextS)
        assert C==v or C==base_mul(v,-1)
        for x in ((S[0],S[1],S[2]-1),(S[0],S[1],S[2]+1),R):
            A,B=base_interval(x,l)
            assert A[0]%8==B[0]%8==0 and A[1]%8==B[1]%8
            c=(A[1]-2)%8+2
            L[c].append(((A[0]//8,(A[1]-c)//8),(B[0]//8,(B[1]-c)//8)))
        A,B=base_interval(C,l)
        assert A[0]%8==A[1]%8==B[0]%8==B[1]%8==0
        W.append(((A[0]//8,A[1]//8),(B[0]//8,B[1]//8)))
    for c,I in L.items():
        I.sort(key=lambda x:x[0][0]+x[0][1]);cur=(0,0)
        for A,B in I:
            assert A==cur,(r,c,A,cur)
            cur=(B[0],B[1]+1)
        assert cur==(3,(3*r+1-c)//8+1),(r,c,cur)
    W.sort(key=lambda x:x[0][0]+x[0][1]);cur=(0,1)
    for A,B in W:
        assert A==cur
        cur=(B[0],B[1]+1)
    assert cur==(8,r+1)
    # At the very last position, nextS is virtual and must vanish.
    if r:assert base_F(table[r][0],(1,0))==(0,0)
    else:assert base_F(table[0][0],(1,0))==(0,0)
def base_replay(r,k,table):
    S=[];R=[]
    for t in range(k+1):
        for X,Y,Z,l in table:
            if t<k+l:
                S.append(X[0]*k+X[1]*t+X[2]);R.append(Y[0]*k+Y[1]*t+Y[2])
    m=8*k+r
    assert len(S)==len(R)==m
    assert sorted(sum(([abs(s-1),abs(s+1),abs(v)] for s,v in zip(S,R)),[]))==list(range(2,3*m+2))
    assert sorted(abs(s+t+v) for s,t,v in zip(S,S[1:]+[0],R))==list(range(8,8*m+1,8))
    # Direct construction at the original prism level, using antipodal complement.
    c=3*m+2; n=2*m+1; A=[s+1 for s in S];D=[s-1 for s in S];J=1
    # coordinates -m,...,m and reflection + swap
    top={};rung={0:c}
    for i in range(m):
        top[i]=c+A[i];top[-i-1]=c-D[i]
        rung[i+1]=c+R[i];rung[-i-1]=c-R[i]
    top[m]=c+J
    bottom={i:2*c-top[(m if i==m else -i-1)] for i in top}
    assert sorted(list(top.values())+list(bottom.values())+list(rung.values()))==list(range(1,3*n+1))
    W=[]
    for i in range(-m,m+1):
        p=m if i==-m else i-1
        W.extend([top[p]+top[i]+rung[i],bottom[p]+bottom[i]+rung[i]])
    assert sorted(W)==list(range(m+4,m+4+8*n,4))

PATCHES={
1:(0,2,5,0,5,[((0,2),(16,6),1),((16,2),(16,-4),-3),((0,0),(0,6),1),((16,2),(16,-2),1),((24,3),(24,3),1),((16,-3),(16,8),-3),((24,-5),(0,8),1),((8,0),(-16,5),1),((0,-3),(-16,3),1)]),
2:(0,3,5,1,1,[((0,3),(16,1),1),((0,-4),(-16,1),1),((0,7),(16,5),1),((16,0),(24,1),-3),((0,0),(16,0),1),((24,6),(24,2),1),((16,-5),(24,-1),1),((8,0),(-16,5),1),((16,5),(24,3),1),((24,5),(16,-2),1),((24,-5),(16,8),1)]),
4:(3,1,4,1,1,[((-16,-9),(-8,-6),1),((-24,-10),(-24,-13),1),((0,0),(-16,-6),1),((-8,-3),(0,-2),1),((8,4),(8,7),1),((-8,0),(16,4),1),((0,-4),(-24,-12),1)])
}
def patch_at(z,k,t):
    a,b,c=z; return a*k+b*t+c
def t_aff(z,t):
    a,b,c=z; return a+b*t[0],c+b*t[1]
def patch_add(*z):return tuple(sum(x) for x in zip(*z))
def patch_pos(x):
    a,c=x
    if (a,c)<(0,0):a,c=-a,-c
    assert a>=0 and a+c>=1,x
    return a,c
def patch_action(r):
    b,L,F,E,J,Q=PATCHES[r]; T=TABLES[b]
    base_symbolic(b,T)
    P=Q[L+E+1:][::-1]; U=Q[:L+E]; end=Q[L+E]
    assert len(P)==F+r-b-E and end[0]==(0,0) and end[2]==1
    return b,L,F,E,J,T,P,U,end[1]
def patch_split_prefix(T,F):
    return [(t_aff(x,(0,0)),t_aff(y,(0,0)),1) for x,y,_,_ in T[:F+1]]
def patch_split_suffix(T,L):
    return [(t_aff(x,t),t_aff(y,t),1) for t in [(1,-1),(1,0)] for x,y,w,l in T if t[1]<l][-L-1:]
def patch_check(r):
    b,L,F,E,J,T,P,U,end=patch_action(r)
    prefix=patch_split_prefix(T,F); tail=patch_split_suffix(T,L)
    os=[(x,e) for x,y,e in prefix[:-1]+tail[1:]]
    ns=[(x,e) for x,y,e in P+U]
    def mags(s):return [patch_pos(patch_add(x,(0,sgn*e))) for x,e in s for sgn in [-1,1]]
    old_labels=mags(os)+[patch_pos(y) for x,y,e in prefix[:-1]+tail]+[(24,c) for c in range(3*b+2,3*r+2)]+[(0,1)]
    new_labels=mags(ns)+[patch_pos(y) for x,y,e in P+U]+[patch_pos(end),(0,abs(J))]
    assert sorted(old_labels)==sorted(new_labels),(old_labels,new_labels)
    def weights(p,t):
        return [patch_pos(patch_add(x,y,z)) for (x,y,e),(z,_,f) in zip(p,p[1:]+t)]
    ow=weights(prefix[:-1],prefix[-1:])+weights(tail,[((0,0),(0,0),1)])+[(64,c) for c in range(8*b+8,8*r+1,8)]
    # Tail patch records each incoming rung, plus the separately listed final rung.
    SS=[tail[0][0]]+[x for x,y,e in U]+[(0,0)]
    RR=[y for x,y,e in U]+[end]
    nw=weights(P,prefix[-1:])+[patch_pos(patch_add(x,y,z)) for x,y,z in zip(SS,SS[1:],RR)]
    assert sorted(ow)==sorted(nw),(ow,nw)
    eps=[e for x,y,e in P]+[1]+[e for x,y,e in U]+[J]
    assert eps[0]==1 and all(abs(x+y)==2 for x,y in zip(eps,eps[1:])),eps
def patch_make(r,k):
    b,L,F,E,J,T,P,U,end=patch_action(r)
    old=[(patch_at(x,k,t),patch_at(y,k,t),1) for t in range(k+1) for x,y,w,l in T if t<k+l]
    p=[(patch_at((x[0],0,x[1]),k,0),patch_at((y[0],0,y[1]),k,0),e) for x,y,e in P]
    u=[(patch_at((x[0],0,x[1]),k,0),patch_at((y[0],0,y[1]),k,0),e) for x,y,e in U]
    S=[x for x,y,e in p+old[F:-L]+u]
    H=[e for x,y,e in p+old[F:-L]+u]
    R=[y for x,y,e in p+old[F:-L-1]+u]+[end[0]*k+end[1]]
    return S,R,H,J
def patch_replay(r,k):
    S,R,H,J=patch_make(r,k);m=8*k+r;n=2*m+1;c=3*m+2
    assert len(S)==len(R)==len(H)==m
    top={m:c+J};rung={0:c}
    for i,(s,w,h) in enumerate(zip(S,R,H)):
        top[i]=c+s+h;top[-i-1]=c-s+h
        rung[i+1]=c+w;rung[-i-1]=c-w
    bottom={i:2*c-top[(m if i==m else -i-1)] for i in top}
    assert sorted(list(top.values())+list(bottom.values())+list(rung.values()))==list(range(1,3*n+1))
    P=[]
    for i in range(-m,m+1):
        q=m if i==-m else i-1
        P.extend([top[q]+top[i]+rung[i],bottom[q]+bottom[i]+rung[i]])
    assert sorted(P)==list(range(m+4,m+4+8*n,4)),(r,k,P)

five_S=[[1,9,-1,-1,1],[0,5,1,-1,1],[1,8,1,1,1],[2,13,1,1,1],[2,14,1,1,1],[2,18,-1,1,0],[0,6,1,1,0],[1,13,1,-1,0]]
five_R=[[0,2,1,-1,1],[1,11,1,-1,1],[0,3,-1,1,1],[1,5,-1,1,1],[2,16,1,1,1],[0,8,1,1,0],[0,9,1,-1,0],[2,18,1,-1,0]]
five_UP=[(-24,-14),(-24,-15),(-24,-11),(-8,-3),(16,8)]
five_UR=[(-8,-5),(-16,-11),(-8,-6),(-8,-10),(0,3),(8,8)]
def five_form(z):
    b,c,d,s,l=z
    return 8*s*(b+(d<0)), 8*s*d, s*(c+(8*(l-1) if d<0 else 0))
def five_add(*z): return tuple(sum(a) for a in zip(*z))
def five_ab(a,c,b=0,l=0):
    s=1 if (a,c)>(0,0) else -1
    a,c,b=s*a,s*c,s*b
    if b<0:
        assert a+b>=0 and a+c+b*l>=0
    else:
        assert a>=0 and a+c>=0
    return a,c,b
def five_fix(five_S,five_R):
    ss=five_S[:-5]+five_UP;rr=five_R[:-6]+five_UR
    return ss,rr
def five_groups(lines,start,co,end,residues=range(8)):
    for u in residues:
        z=[]
        for a,b,c,l in lines:
            a,c,b=five_ab(a,c,b,l)
            if c%8!=u: continue
            if b==-8: a,c=a-8,c-8*(l-1)
            assert abs(b)==8
            z.append(((a,c),(a+8,c+8*l)))
        z.sort()
        cur=(0,start+(u-start)%8)
        for ini,fin in z:
            assert ini==cur,(u,z,cur,ini)
            cur=fin
        assert cur==(co,end-(end-u)%8+8),(u,z,cur)
def five_at(z,k,t):
    a,b,c=five_form(z)
    return a*k+b*t+c
def five_tail(z,s):
    a,b,c=five_form(z);return a+b,c+b*s
def five_symbolic():
    labels=[];weights=[]
    for j in range(8):
        a,b,c=five_form(five_S[j])
        labels.extend(((a,b,c-1,five_S[j][-1]),(a,b,c+1,five_S[j][-1]),(*five_form(five_R[j]),five_R[j][-1])))
        aa,bb,cc=five_form(five_S[(j+1)%8])
        weights.append((*five_add(five_form(five_S[j]),five_form(five_R[j]),(aa,bb,cc+(bb if j==7 else 0))),five_S[j][-1]))
    five_groups(labels,2,24,16)
    five_groups(weights,8,64,40,[0])
    ss=[five_tail(five_S[7],-1)]+[five_tail(z,0) for z in five_S[:5]]
    rr=[five_tail(five_R[7],-1)]+[five_tail(z,0) for z in five_R[:5]]
    virt=five_tail(five_S[5],0)
    tt,uu=five_fix(ss,rr)
    def labels(s,r):
        return sorted([five_ab(*five_add(x,(0,d))) for x in s[1:] for d in (-1,1)]+[five_ab(*x) for x in r])
    def weights(s,r,v):
        return sorted([five_ab(*five_add(x,y,z)) for x,y,z in zip(s,s[1:]+[v],r)])
    assert labels(ss,rr)==labels(tt,uu), (labels(ss,rr),labels(tt,uu))
    assert weights(ss,rr,virt)==weights(tt,uu,(0,0)), (weights(ss,rr,virt),weights(tt,uu,(0,0)))
def five_build(k):
    s=[five_at(z,k,t) for t in range(k+1) for z in five_S if t<k+z[-1]]
    r=[five_at(z,k,t) for t in range(k+1) for z in five_R if t<k+z[-1]]
    return s[:-5]+[a*k+c for a,c in five_UP], r[:-6]+[a*k+c for a,c in five_UR]

SMALL={
    3: ([6,9,5],[9,2,3]),
    4: ([-4,3,9,10],[-7,12,13,6]),
    5: ([-7,-15,-14,-3,4],[-10,-11,-7,-9,12]),
    6: ([-7,-15,-14,-8,4,3],[-18,-19,-10,-12,17,-11]),
    7: ([-8,-14,-21,-11,-7,4,3],[-18,-21,-16,-14,19,17,-11])
}

def signed_data(m):
    assert m>=3
    if m in SMALL:
        S,R=SMALL[m]
        return S,R,[1]*m,1
    if m==10:
        return [19,29,30,8,12,18,24,2,7,13],[24,21,26,-12,2,14,22,15,-4,27],[1]*9+[-3],5
    k,r=divmod(m,8)
    if r in PATCHES:
        return patch_make(r,k)
    if r==5:
        S,R=five_build(k)
        return S,R,[1]*m,1
    T=TABLES[r]
    S=[a*k+b*t+c for t in range(k+1) for (a,b,c),_,_,l in T if t<k+l]
    R=[a*k+b*t+c for t in range(k+1) for _,(a,b,c),_,l in T if t<k+l]
    return S,R,[1]*m,1

def construction(n):
    """Return edge-label dictionary keyed by (row, cyclic start) or ('rung', column).
    Rows are 0 and 1; columns are -m,...,m with m's successor equal to -m.
    """
    assert n>=7 and n%2==1
    m=n//2;c=3*m+2
    S,R,H,J=signed_data(m)
    assert len(S)==len(R)==len(H)==m
    top={m:c+J};rung={0:c}
    for i,(s,w,h) in enumerate(zip(S,R,H)):
        top[i]=c+s+h;top[-i-1]=c-s+h
        rung[i+1]=c+w;rung[-i-1]=c-w
    bottom={i:2*c-top[(m if i==m else -i-1)] for i in top}
    return {(row,i):f[i] for row,f in [(0,top),(1,bottom),('rung',rung)] for i in f}

def verify_original(n):
    m=n//2
    label=construction(n)
    assert sorted(label.values())==list(range(1,3*n+1))
    W=[]
    for i in range(-m,m+1):
        prev=m if i==-m else i-1
        for row in range(2):
            W.append(label[row,prev]+label[row,i]+label['rung',i])
    assert sorted(W)==list(range(m+4,m+4+8*n,4)),n

def proof_certificate():
    for r,T in TABLES.items():
        base_symbolic(r,T)
    for r in PATCHES:
        b,L,F,E,J,_=PATCHES[r]
        k_min=2 if r==2 else 1
        assert 8*k_min+b>F+L
        patch_check(r)
    five_symbolic()
    for m in [3,4,5,6,7,10]:
        verify_original(2*m+1)

if __name__=='__main__':
    import sys
    proof_certificate()
    print('Symbolic proof certificate: all 8 residue classes and all exceptional m passed.')
    for m in range(3,1201):
        verify_original(2*m+1)
    print('Independent original-graph replay: every odd n from 7 through 2401 passed.')
    if len(sys.argv)>1:
        n=int(sys.argv[1]); print(construction(n))

