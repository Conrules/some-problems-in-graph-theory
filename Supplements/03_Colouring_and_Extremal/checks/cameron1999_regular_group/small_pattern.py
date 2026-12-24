from fractions import Fraction as F
from math import factorial
from itertools import combinations
# Invariant pattern on one nontrivial orbit (r external neighbors,
# each attached to all s points). For C2 and C3, the only invariant
# internal simple graphs are empty and complete.
def constant(d,s,complete,normalizer):
 e=s*(s-1)//2 if complete else 0
 r=d-(s-1 if complete else 0)
 if r<0 or s>d:return None
 q=s*r;m=e+q
 c=F(factorial(d)**s*(factorial(d)//factorial(d-s))**r,d**m*factorial(r)*normalizer)
 return m-s-r,c
for d in range(3,15):
 a=constant(d,2,True,2);b=constant(d,2,False,2)
 expected=F(factorial(d),2)*F(d-1,d)**(d-1)*(1+F(d-1,d))
 assert a[0]==b[0]==d-2 and a[1]+b[1]==expected
 # normalizer of the unique cyclic permutation group of order3 in S3 is S3
 p=constant(d,3,True,6);q=constant(d,3,False,6)
 assert p[0]==2*d-4 and q[0]==2*d-3 and 3*(d-2)>p[0]
 print(d,a,b,'C2 coefficient',expected,'C3 triangle exponent',p[0])
print('PASS')
