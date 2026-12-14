"""Cross-check ratios and signs using direct gamma residue polynomial and symbolic integration."""
from verify import projections
import sympy as s
x=s.symbols('x')
for n in range(2,13):
    t=n*(x-1)/2
    u=-n-t
    D=s.prod((1+t/j)**2 for j in range(1,n))
    C=s.cancel(D*n*t*u/((1+n)*(1+t)*(1+u)))
    for j,a,b in projections(n):
        def calc(f):
            q=s.Poly(s.expand(f)*s.legendre(j,x),x)
            return sum(c/s.Integer(i+1) for (i,),c in q.terms() if i%2==0)
        v,w=calc(D),calc(C)
        assert a>0 and v>0 and b*v==a*w
print("Direct projection agrees with integer recurrence, levels 2..12.")
