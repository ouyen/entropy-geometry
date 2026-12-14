"""Independent inversion of angular integrals in a real helicity convention."""
from sympy import Symbol, Rational, legendre, jacobi, Poly, expand, simplify
from sympy.physics.wigner import clebsch_gordan
z=Symbol("z")
def inner(p):
    return sum(Rational(2,k+1)*a for (k,),a in Poly(p,z).terms() if k%2==0)
def check():
    n=0
    for j in range(0,13,2):
        P=legendre(j,z)
        for J in range(4,18):
            for lam in (4,-4):
                f=((1+z*lam/4)/2)**4
                D=f*jacobi(J-4,4-lam,4+lam,z)
                left=(2*J+1)*inner(P*f*D)/2
                right=clebsch_gordan(j,4,J,0,4,4)*clebsch_gordan(j,4,J,0,lam,lam)
                assert simplify(left-right)==0,(j,J,lam,left,right)
                n+=1
    print("Wigner/Jacobi integrals vs Clebsch products:",n)
if __name__=='__main__':check()
