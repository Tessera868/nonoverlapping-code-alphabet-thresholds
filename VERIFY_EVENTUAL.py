"""Reproduce exact elementary rational certificates, supplementary to analytic theorem."""
from fractions import Fraction as F
from math import comb
N=564
# Nonnegative polynomials for n>=a via substitution n=m+a.
def shifted_nonnegative(p,a):
    c=[sum(p[j]*comb(j,i)*a**(j-i) for j in range(i,len(p))) for i in range(len(p))]
    assert all(x>=0 for x in c),c
    return c
checks=[
('grid first',[144,-56,1],N),
('grid second',[-81,1],N),
('q lower',[-12,1],N),
('u squared tightening',[-3578,21],N), # 121(n-18)-100(n+14)
('A-u tightening',[-130,1],N), # .5+7/n <= .6(1-10/n)
('upper b',[-(15+145)*2,3],N), # 145(n-1)-(143.5 n+15)
('b upper tightening',[-1450,3],N), # n/2+145 <= .8n
('quadratic denominator',[-630,0,1],N), # n²/6-15 >= n²/7
('log lower',[-27,78,-66,6,1],18),
]
for label,p,a in checks:print(label,'shifted coeffs',shifted_nonnegative(p,a))
assert F(33,10)*F(121,100)/2<2
assert N>=112 and N>=100 and N>F(21,2)*15
assert F(99,100)/F(16,25)>1
for n in [N,N+1,1000,4000,3000000,10**9]:
    assert F(n*n,2)-2*n>=F(n*n,3) and F(n*n,2)+143*n<=n*n
    x=F(2,n*(n-3));y=F(2,n-1)
    low=(n-1)*(x-x*x/2)-y-y*y/2-y**3/(3*(1-y))
    assert low==F(4*n**3-18*n*n+6,3*n*n*(n-3)**2*(n-1)**2)>=F(1,n**3)
    assert (F(1,2)+F(7,n))/(1-F(10,n))<=F(3,5)
    assert (1+F(14,n))/(1-F(18,n))<=F(121,100)
    assert F(n,2)+145<=F(4,5)*n<=n-2
    assert F(n*n,6)-15>=F(n*n,7)
print('PASS exact rational and shifted-polynomial checks, cutoff',N)
