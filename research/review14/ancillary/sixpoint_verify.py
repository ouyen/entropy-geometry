"""Independent small exact checks plus finite-energy numerical tests. No collision data."""
import mpmath as mp
import sympy as sp
from itertools import permutations
mp.mp.dps=70
def R(H,v):
    a=mp.mpf(1)/H
    return mp.gammaprod([1-a*v,a-a*v],[1+a*v,a+a*v])
def B(H,x,y):return R(H,x)*R(H,y)/R(H,x+y)
def ray(H,b):
    w=b/6
    return R(H,b)*R(H,w)**3/(R(H,3*w)*R(H,2*w)**3),R(H,3*w)/R(H,w)**3
def by_B(H,b):
    w=b/6
    U,V,W=B(H,w,w),B(H,w,2*w),B(H,3*w,3*w)
    return U**2/(V*W),1/(U*V)
def pole(H):
    a=mp.mpf(1)/H
    return H*mp.gamma(1-a)/(mp.gamma(1+a)*mp.gamma(2*a)*R(H,mp.mpf(1)/3)**3)
def ordinary_disk(b):
    # Independent Selberg evaluation, right and left disks equal on the ray.
    x=y=b/3; t=-b/2
    def sel(g):
        return mp.gammaprod([x,y+1,x+g,y+1+g,1+2*g],[x+y+1+g,x+y+1+2*g,1+g])
    g=t-mp.mpf('0.5')
    fp=x*(x+t)*sel(t)
    fm=2*t*x*(x+g)/(x+y+1+2*g)*sel(g)
    s=lambda v:mp.sinpi(v)/mp.pi
    def K(sign):
        return s(x)*(s(x)+sign*s(x+2*t))/(x*(x+sign*(x+2*t)))
    return fp**2*K(1),fm**2*K(-1)
def exact():
    x,y,z=sp.symbols('x y z')
    assert sp.expand((x-y)+(y+z)-(x+z))==0
    # Projective spinors, omega^2+omega+1=0
    w=(-1+sp.sqrt(-3))/2
    W=[None,(1,1),(1,0),(0,1),(1,w),(1,w**2)]
    def pt(ids):
        return 1/sp.prod(W[i][0]*W[j][1]-W[i][1]*W[j][0] for i,j in zip(ids,ids[1:]+ids[:1]))
    l=sp.simplify(pt([1,3,2,4,5])/pt([1,2,3,4,5]))
    r=sp.simplify(pt([1,3,2,5,4])/pt([1,2,3,5,4]))
    assert sp.simplify(l+w**2)==sp.simplify(r+w)==0
    K=sp.Matrix([[-2,1],[1,-2]])/9
    X=sp.Matrix([[0,1],[1,0]])
    for sign in (1,-1):
        c=sp.simplify((sp.Matrix([[1,r]])*K*(sp.eye(2)+sign*X)*sp.Matrix([1,l]))[0]/2)
        assert c==-sp.Rational(1,6)
    print('Both field KLT weights per b^2 and common PT factor:',c)
    P=sp.Matrix([[0,-1,-1,1,1],[-1,0,3,-1,-1],[-1,3,0,-1,-1],[1,-1,-1,0,1],[1,-1,-1,1,0]])/3
    assert P*sp.ones(5,1)==sp.zeros(5,1) and P[:4,:4].det()<0
    print('Four-leg Gram determinant / b^4',P[:4,:4].det())
    # Exact homogeneous logarithm relations independent of a zeta basis.
    for j in range(3,202,2):
        b=lambda p,q:p**j+q**j-(p+q)**j
        assert -b(1,1)-b(1,2)==3**j-3
        assert 2*b(1,1)-b(1,2)-b(3,3)==6**j+3-3*2**j-3**j
    print('100 odd weights checked')
def main():
    exact()
    for s in ['0.144','0.74','1.63','2.31']:
        b=mp.mpf(s)
        assert max(abs(x-y) for x,y in zip(ordinary_disk(b),ray(2,b)))<mp.mpf('1e-62')
    print('Selberg times sine kernel vs ray, eight checks passed')
    x,y,z=map(mp.mpf,['0.037','0.072','-0.045'])
    for H in [2,mp.mpf('2.01'),mp.mpf('2.5'),3,mp.pi,4]:
        M=lambda p,q:B(H,p,q)
        eq=(x-y)*M(x,y)*M(x+y,z)+(y+z)*M(y,z)*M(x,y+z)-(x+z)*M(x,z)*M(y,x+z)
        assert abs(eq)<mp.mpf('1e-64')
        for b in [mp.mpf('.73'),mp.mpf('1.9')]:
            assert max(abs(p-q) for p,q in zip(ray(H,b),by_B(H,b)))<mp.mpf('1e-62')
        K=pole(H)
        for sign in (-1,1):
            b=2+sign*mp.mpf('1e-27')
            c=(2-b)*sum(by_B(H,b))/2
            assert abs(c-K)<mp.mpf('1e-23')
        print('H',mp.nstr(H,8),'(2-b) M5/M5Ein',mp.nstr(K,18),'allowed' if H==2 else 'forbidden', 'normalized illustration -K^2' if H!=2 else '',mp.nstr(-K**2,12) if H!=2 else '')
if __name__=='__main__':main()
