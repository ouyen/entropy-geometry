"""Physical off-locus check via Schlotterer-Stieberger (3.11),and Bjerrum-Bohr et al. (2.16)."""
import mpmath as m
m.mp.dps=32
def bracket(a,b):return a[0]*b[1]-a[1]*b[0]
def gamma(x):return m.gamma(1+x)
def row(a,b,c,d,e):
    u=d-a-b;v=e-b-c
    fac=gamma(a)*gamma(b)*gamma(c)*gamma(d)/(gamma(a+b)*gamma(c+d))
    return [fac*m.hyper([a,1+d,-v],[1+a+b,1+c+d],1),fac*u*v*m.hyper([1+a,1+d,1-v],[2+a+b,2+c+d],1)/((1+a+b)*(1+c+d))]
def evaluate(eps):
    # Order A i j B C. Constant angle spinors keep both PT factors regular.
    angles=[(1,0),(-3,2),(-4,5),(0,1),(1,1)]
    dots=[None,(1,0),(1,eps),None,(0,1)]
    for k in (0,3):
        dots[k]=tuple(-sum(angles[i][k//3]*dots[i][j] for i in [1,2,4]) for j in range(2))
    assert all(abs(sum(angles[i][k]*dots[i][j] for i in range(5)))<m.mpf('1e-28') for j in range(2) for k in range(2))
    def pt(order):return 1/m.mpf(m.fprod(bracket(angles[i],angles[j]) for i,j in zip(order,order[1:]+order[:1])))
    def s(i,j):return m.mpf(bracket(angles[i],angles[j]))*bracket(dots[i],dots[j])/50
    def ordered(order):
        a,b,c,d,e=[s(i,j) for i,j in zip(order,order[1:]+order[:1])]
        return m.fdot(row(a,b,c,d,e),[pt(order),pt([order[0],order[2],order[1],*order[3:]])])
    left=[[0,1,2,3,4],[0,2,1,3,4]]
    # cyclic shift + reflection of (B,C,gamma,A). Overall signs cancel.
    right=[[0,2,1,4,3],[0,1,2,4,3]]
    X,Y,T=s(0,1),s(0,2),s(1,2)
    assert abs(T+7*eps/50)<m.mpf('1e-25')
    def bilinear(fn,H):
        L=m.matrix(list(map(fn,left)))
        R=m.matrix(list(map(fn,right)))
        K=m.matrix([[H(X)*H(Y),H(X+T)*H(Y)],[H(Y+T)*H(X),H(Y)*H(X)]])
        return (R.T*K*L)[0]
    ratio=bilinear(ordered,lambda x:m.sinpi(x)/m.pi)/bilinear(pt,lambda x:x)
    return ratio
if __name__=='__main__':
    predicted=m.fprod(gamma(m.mpf(v)/50)/gamma(-m.mpf(v)/50) for v in (2,3,-5,5,4,-9))
    print('predicted',m.nstr(predicted,23))
    for k in [2,4,6,8]:
        eps=m.mpf(10)**(-k)
        for sign in [-1,1]:
            got=evaluate(sign*eps); err=abs(got-predicted)
            print(sign,k,m.nstr(got,23),m.nstr(err,9),flush=True)
            assert err<eps
