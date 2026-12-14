from flint import fmpq as Q, fmpq_poly as Poly
from math import comb,factorial as fac,prod
from functools import lru_cache
t=Poly([0,1])
def proj(poly,N,d,a=0,b=0,symmetric=False):
    # R(z) = poly(d*(z-1)/2) or poly(L*z), d=L^2
    # normalized by d^i (or L^i)
    p=poly.coeffs()
    out=[]
    for i in range(N+1):
        v=Q(2**i if symmetric else 1,comb(2*i+a+b,i))
        r=Q(0)
        for j in range(i,len(p),2 if symmetric else 1):
            r+=v*p[j]
            if symmetric:v*=Q(d*(j+2)*(j+1),(j+2-i)*(j+i+2*a+3))
            else:v*=Q(-d*(j+1)*(a+j+1),(j+1-i)*(a+b+j+i+2))
        out.append(r)
    return out
def mul(k,r,z=t):
 return prod((z+i for i in range(r,r+k)),start=Poly([1]))
@lru_cache(None)
def gram(n):
 w=Q(3,4)
 N=2*n-2
 if n==1: G=[w];B=[(1+3*w)/16]
 else:
    u=-n-t
    # (1+u)=-(t+n-1)
    f=mul(n-1,1)**2+Q(n,2*(1+n))*t*u*mul(n-2,2)*mul(n-2,1)
    G=proj(f*Q(n*n,fac(n-1)**2),N,n,0,8)
    x=(t-n)/2;y=-x-n
    g=mul(n-2,2,x)**2*((1+x)**2-2*w*n*y*(1+x)+w*n*n*y*y)
    B=proj(g*Q(1,16*fac(n-1)**2),N,n*(n-4),4,4,True)
 return [Q(0)]*4+[256*B[i]**2*Q(prod(range(i+1,i+5)),prod(range(i+5,i+9)))/G[i] for i in range(N+1)]
def kernel(n,mode):
 a,b=(n-4,n-2) if mode=='s' else (n-7,n-7)
 den=fac(n)*fac(n+2) if mode=='s' else fac(n-5)*fac(n-1)
 return mul(a,1)*mul(b,3)/den,mul(-a,1+a)*mul(-b,3+b)
def basis(x,y):
 base=lambda t:2*mul(6,-3,t)*((t-2)**2-2)
 lead=lambda t:2*(1+t)**2*(1+Q(3,2)*t+Q(3,4)*t*t)**2-2
 return [base(x)+base(y)+x**8*lead(y)+y**8*lead(x)]+[x**i*y**j+(x**j*y**i if i!=j else 0) for i in range(1,8) for j in range(1,i+1)]
def select(n,mode):
 return basis(Poly([n]) if mode=='s' else 4-n-t,t)
def residue(n,mode,p,strict=True):
 num,den=kernel(n,mode)
 r,m=divmod(p*num,den)
 if strict:assert not m
 assert r.degree()<=2*n+2
 return proj(r,2*n+2,n-4)
def rows(n,mode):
 d=gram(n) if mode=='s' else [0]*(2*n+3)
 for j,row in enumerate(zip(*(residue(n,mode,p,False) for p in select(n,mode)))):
    r=[row[0]-d[j]]+list(row[1:])
    if any(r) and (mode=='s' or not j%2): yield (mode,n,j),r
def scan(N):
 import numpy as np
 from scipy.optimize import linprog
 E=np.array([[float(v[0]) for v in basis(Poly([i]),Poly([j]))] for i,j in [(1,1),(1,2),(1,-2)]])
 E=np.vstack([E,[-2.25]+[0]*27+[1]])
 A=[];tags=[]
 for n in range(1,N+1):
    for mode in (['s','u'] if n>=5 else ['s']):
        for key,r in rows(n,mode):
            if mode=="u" and key[2]==2*n:continue
            mx=max(abs(v) for v in r)
            A.append([float(v/mx) for v in r]);tags.append(key)
    if n<=10 or n%5==0:
        T=np.asarray(A)
        res=linprog([0]*28+[-1],np.column_stack((-T[:,1:],np.ones(len(T)))),T[:,0],np.column_stack((E[:,1:],np.zeros(4))),-E[:,0],bounds=[(-1e5,1e5)]*28+[(None,1)])
        if not res.success:print(res.message);return
        print(n,-res.fun, [tags[i] for i in np.where(res.ineqlin.marginals< -1e-7)[0]][:8],flush=True)
        if res.fun>0:break
        if n>=10:np.savetxt('sol.txt',res.x[:-1])
if __name__=='__main__':
 print(gram(1),gram(2))
 scan(35)
