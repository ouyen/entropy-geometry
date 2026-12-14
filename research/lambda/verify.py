"""Finite algebra checks supplementary to the analytic proof. Run with SymPy."""
import sympy as s
from math import factorial
x,y,z,h,l,u=s.symbols('x y z h lambda u')
def F(x,y):
    return 1-l*x*y*(x+y)/((1+x)*(1+y)*(1-x-y))
X=x+y+z
f12=F(x,y)*F(x+y,z)
f23=F(y,z)*F(x,y+z)
rhs=l*(l+2)*x*y*z*(x-z)*X*(X+y)/((1+x)*(1+y)*(1+z)*(1-X)*(1-(x+y)**2)*(1-(y+z)**2))
assert s.cancel(f12-f23-rhs)==0
eq=(x-y)*f12+(y+z)*f23-(x+z)*F(x,z)*F(y,x+z)
res=s.factor(eq.subs({x:h,y:2*h,z:3*h}))
print('Six-point obstruction after removal of common V1 product:',res)
assert s.cancel(res/h**7).subs(h,0).expand()==(1872*l*(l+2)).expand()
assert s.cancel(F(x,y)-(1+l/2-l/2*s.prod((1-q)/(1+q) for q in [x,y,-x-y])))==0
def C(N,n):
    return s.prod((n*z+2*i-N+1)/2 for i in range(N))/factorial(N)
def proj(poly,j):
    g=s.Poly(poly*s.legendre(j,z),z)
    return s.factor((2*j+1)*sum(v/s.Integer(i+1) for (i,),v in g.terms() if i%2==0))
for n in range(2,13):
    c=C(n-1,n)
    R=s.cancel(c*c*F(s.Integer(n),n*(z-1)/2))
    if n>=3:
        e=C(n-3,n)
        mu=l*n/(n+1)
        assert s.cancel(R-c*((1+mu)*c-mu*e/(n-2)))==0
    for lam in [-1,s.Rational(3,4)]:
        vals=[proj(R.subs(l,lam),j) for j in range(0,2*n,2)]
        if n<=3:
            print('n',n,'lambda',lam,'even coefficients',vals)
        assert min(vals)>=0
print('Exact direct wave and factor comparison passed, n=2..12.')
for D in range(2,21):
    def hi(b,i):
        return s.integrate(s.expand(s.rf(u,i)),(u,b-1,b))/factorial(i)
    ratio=hi(2,D-2)/hi(1,D)
    if D==2: assert ratio==s.Rational(12,5)
    else: assert ratio<=s.Rational(18*D*(D-1),10*D-3)<=2*(D-1)
print('Projection kernel bounds checked, D=2..20.')
