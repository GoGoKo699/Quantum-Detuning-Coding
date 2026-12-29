from math import comb,pi,sqrt
from itertools import combinations
from cmath import exp
for n in range(4,11):
    weights=[x.bit_count() for x in range(2**n)]
    assert sum(comb(n,j) for j in range(0,n+1,2))==2**(n-1)
    assert max(abs(exp(1j*pi*j)-1) for j in weights if j%2==0)<1e-12
    assert abs(sum(exp(1j*pi*j) for j in weights))<1e-9
v=[exp(0.61j*j.bit_count()) for j in range(16)]
z=sum(v)/16
for L in [2,3,4]:
    mse=sum(abs(sum(g)/L-z)**2 for g in combinations(v,L))/comb(16,L)
    assert abs(mse-(1-abs(z)**2)*(16-L)/(15*L))<1e-12
print('Parity separation and finite population variance verified.')
