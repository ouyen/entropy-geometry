"""Numerical diagnostics and exact identities, not a proof of the limiting theorem."""
import math
import sympy as sp
from math import log, log1p, sqrt, acosh, lgamma, exp
z=sp.Symbol('z')
a,b=5,7
for n in range(1,11):
    q=sp.chebyshevt(n,z-6)/sp.chebyshevt(n,-6)
    g=q/sp.prod(1+z/sp.Integer(l) for l in range(1,n+1))
    assert g.subs(z,0)==1
    residues=[]
    for l in range(1,n+1):
        r=sp.cancel(g*(z+l)).subs(z,-l)
        assert abs(r)==l*sp.binomial(n,l)*abs(q.subs(z,-l))
        residues.append(r)
    assert sp.cancel(g-sum(r/(z+l) for l,r in enumerate(residues,1))).is_constant()
    series=sp.series(sp.cancel(g),z,0,6).removeO()
    for m in range(1,6):
        assert series.coeff(z,m)==-sum(r/(-l)**(m+1) for l,r in enumerate(residues,1))
print("Exact checks passed: n=1..10, origin, residues, partial fractions and 5 Taylor coefficients")
rho=(sqrt(b)+sqrt(a))/(sqrt(b)-sqrt(a))
def logcosh(x):
    return x+log1p(exp(-2*x))-log(2)
print("I=[5,7] log rho =",log(rho))
print("n   log(M_k)   log(M_k)/(n log n)    upper bound log(norm)       k=6, cutoff=8")
for n in (16,64,256,1024,4096,16384,65536):
    s=logcosh(n*acosh(6))
    terms=[-5*log(l)+lgamma(n+1)-lgamma(l+1)-lgamma(n-l+1)+logcosh(n*acosh(6+l))-s for l in range(9,n+1)]
    peak=max(terms)
    lm=peak+log(sum(exp(x-peak) for x in terms))
    print(n,round(lm,2),round(lm/(n*log(n)),5),round(log(sqrt(b-a))-s,2))
print("Previous rational escape: j, lower bound on log10 M(j,6), H=3")
for j in [2,10,100,1000,10000]:
    p=3*(j**4+1)
    print(j,round((-5*log(p)+math.ceil(j*log(j))*log(p*p/j-1))/log(10),3))
