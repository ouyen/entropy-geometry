"""Cross-check the contour argument against orthogonal projection by exact quadrature moments."""
from fractions import Fraction as F
from bounds import H
from math import factorial, comb,prod
import sympy as S
x=S.Symbol('x')
def coeffs(poly,J):
    p=S.Poly(poly*S.legendre(J,x),x)
    return (2*J+1)*sum(F(int(c.p),int(c.q))/(i+1) for (i,),c in p.terms() if not i%2)
def proj(N,A,J):
    b=1-(N+1-A)/2
    D=N+1+J
    L=H(F(0),D+1)
    # U=1+ sum -[x^p+q] x/L for p,q >=1
    V={(0,0):F(1)}
    for j in range(J):
        W=V.copy()
        for (p,q),v in V.items():
            for a in range(1,D-p-q):
                for e in range(1,min(J-q,D-p-q-a)+1):
                    w=p+a,q+e
                    W[w]=W.get(w,0)-v*L[a+e]
        V=W
    h=H(b,D);r=N+1-J
    value=sum(v*comb(r+J-q-l-1,J-q-l)*h[D-p-q-l]*h[l]
              for (p,q),v in V.items() for l in range(min(J-q,D-p-q)+1))
    return value*2*(2*J+1)*factorial(J)/A**(J+1)
def central(N,A):
    return S.prod(S.Rational(1,2)*(S.Rational(A)*x+2*i-N+1) for i in range(N))/S.factorial(N)
def verify():
    cases=0
    for N in range(0,13,2):
        for a in [F(1,4),F(1,3),F(1,2),F(7,3)]:
            A=N+2*a
            for j in range(0,N+1,2):
                ref=coeffs(central(N,A),j)
                assert proj(N,A,j)==ref,(N,A,j,ref,proj(N,A,j))
                cases+=1
    print('Exact angular integrations vs two-variable formula',cases)
    c=S.Symbol('c')
    for n in range(1,12):
        q=S.prod((x+4*i-2*n+2)**2-c**2 for i in range(n))
        b=sum(comb(n,k)*S.prod((2*i+1)**2-c**2 for i in range(n-k))*S.prod(x*x-(2*i+1)**2 for i in range(k)) for k in range(n+1))
        assert S.expand(q-b)==0
    print('Newton identities in two indeterminates through n=11 passed')
if __name__=='__main__':verify()
