"""Exact Jacobi projection and symbolic forward checks; standard Python 3."""
from math import comb,factorial as f
from fractions import Fraction as Q
def mul(p,a,b):
    return [a*r+b*s for r,s in zip(p+[0],[0]+p)]
def square(p):
    q=[0]*(2*len(p)-1)
    for i,a in enumerate(p):
        for j,b in enumerate(p):q[i+j]+=a*b
    return q
# r=(1-z)/2; t=-(n-1)^2 r/n
def residue(n,branch):
    k=n-1
    # (k-1)! * k = k!, R0=prod(t+i)^2/(k!)^2
    p=[1]
    for i in range(1,k-(branch=='u' and k>=2)):p=mul(p,i*n,-k*k)
    den=n**(len(p)-1)*f(k)
    if branch=='u':
        if k==1:return [4],1
        p=mul(p,(k-1)*n,-n*k*k)
        den*=n
    if branch in ('s','wrong'):
        # 1 +/- t(k+t)/n
        sign=1 if branch=='s' else -1
        p=[n**3*r+sign*s for r,s in zip(p+[0,0],mul(mul(p,0,-k*k),n*k,-k*k))]
        den*=n**3
    return square(p),den**2
def waves(n,branch):
    p,den=residue(n,branch)
    D=len(p)-1
    # exact shifted Jacobi moments from Rodrigues
    L=f(2*D+5)
    return [Q((-1)**j*(2*j+5)*f(j+4)*sum(p[i]*comb(i,j)*f(i)*(L//f(i+j+5)) for i in range(j,D+1)),L*den) for j in range(D+1)]
if __name__=='__main__':
    print('s=2 alternative sign',*[str(q) for q in waves(2,'wrong')])
    assert waves(2,'wrong')[1]==-Q(377,5760)
    assert waves(3,'u')[1]==0 and waves(3,'ref')[1]==Q(2,27)
    print('u=3 spin 3, reference and oscillator:',waves(3,'ref')[1],waves(3,'u')[1])
    for branch in ['ref','s','u']:
        total=zeros=0
        for n in range(2,61):
            a=waves(n,branch)
            assert min(a)>=0,(branch,n)
            assert sum(a)==Q(residue(n,branch)[0][0],residue(n,branch)[1])
            total+=len(a);zeros+=a.count(0)
        print(branch, 'n=2..60 exact coefficients',total,'zeros',zeros)
    for k in range(2,21):
        lam=Q(1,k)-1;w=1+lam/2
        assert 1+w*(k*k-2*k)==-lam/(2*(1+lam)**2)
        assert 1+lam*(-k)/(1-k)==0
    print('rank exceptions k=2..20 passed')
