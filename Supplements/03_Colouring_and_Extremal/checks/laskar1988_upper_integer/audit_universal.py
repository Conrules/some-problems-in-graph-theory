from math import comb
for k in range(3,51):
    p=k*k;m=p*(k-1);B=comb(m,k);K=k+1;M=(m+2*B+10)*K
    old=m+2*p*M
    bounds=[(2*B+5)*K,m*K+2*k+2*(p-1)*M,m*K+k+B*K+p*M,m*K+2*K+2*B*K]
    assert max(bounds)<old
    assert 2*(k-1)>=K and (k-1)*K==p-1 and B>k
print("PASS arithmetic for k=3..50 (universal structural proof independent)")
