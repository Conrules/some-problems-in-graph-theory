from itertools import product
S=list(product(range(3), repeat=3))
def mat(f):return [[int(f(a,b)) for b in S] for a in S]
def third(a,b):return 3-a-b
def T(a,b):return all(x!=y for x,y in zip(a,b)) and len({third(x,y) for x,y in zip(a,b)})==3
M=mat(T)
def spoke(i,a,b):
 j,k=[x for x in range(3) if x!=i]
 return a[i]==b[i] and a[j]!=b[j] and a[k]!=b[k] and third(a[j],b[j])==third(a[k],b[k])
def hor(i,a,b):
 # columns 0 and 1 are joined at the two other tracks;
 # all colors on left of col0 and right of col1 specified.
 j,k=[x for x in range(3) if x!=i]
 c=0
 for p,q in product(range(3),repeat=2):
  if a[j]==p or a[k]==q or b[j]==p or b[k]==q:continue
  if len({a[i],third(a[j],p),third(a[k],q)})!=3:continue
  if len({b[i],third(b[j],p),third(b[k],q)})!=3:continue
  c+=1
 return c
def mul(A,B):
 return [[sum(x*y for x,y in zip(a,b)) for b in zip(*B)] for a in A]
I=[[int(i==j) for j in range(27)] for i in range(27)]
def trtw(A):return sum(A[i][S.index((a[0],a[2],a[1]))] for i,a in enumerate(S))
D=[mat(lambda a,b:spoke(i,a,b)) for i in (0,1)]
D += [[[hor(i,a,b) for b in S] for a in S] for i in (0,1)]
P=[I]
for n in range(1,31):P.append(mul(P[-1],M))
def counts(n):
 return [trtw(mul(Q,P[n-(1 if i<2 else 2)])) for i,Q in enumerate(D)]
for n in range(5,26,2):
 z=counts(n); assert all(x%18==0 for x in z);print(n,[x//18 for x in z])
# Exact fixed-size polynomial identity and sufficient initial values.
assert all(P[6][i][j]-5*P[4][i][j]+4*P[2][i][j]==0 for i in range(27) for j in range(27))
assert counts(5)==[108,90,36,54]
assert counts(7)==[396,378,180,198]
for n in range(5,26,2):
 assert counts(n)==[6*(2**(n-1)+2),6*(2**(n-1)-1),6*(2**(n-2)-2),6*(2**(n-2)+1)]
print('All odd n>=5 follow by the fixed 27-state polynomial identity and two initial evaluations.')
