import sympy as S
from functools import lru_cache
z=S.symbols('z')
w=S.Rational(3,4);lam=-S.Rational(1,2)
k=S.Rational(5,6)
def H(s,t,u):
 return 2*(k-1)*(1+s)*(2+s)*(2+t)*(2+u)
def d(x):return (x+1)*(x+2)
def D(x,n):return S.prod((r+x)/r for r in range(1,n))**2
@lru_cache(None)
def jp(i,a,b):return S.Poly(S.jacobi(i,a,b,z),z,domain='QQ')
def proj(f,a,b):
 p=S.Poly(S.cancel(f),z,domain='QQ');out={}
 while not p.is_zero:
  j=p.degree()
  r=jp(j,a,b)
  out[j]=p.LC()/r.LC()
  p-=r.mul_ground(out[j])
 return out
def run(N):
 peak=[(0,None) for _ in range(3)]
 for nn in range(2,N+1):
  n=S.Integer(nn)
  t=n*(z-1)/2;u=-n-t
  g=n*n*D(t,nn)*(1+lam*n*t*u/((1+n)*(1+t)*(1+u)))
  g0=proj(g,0,0);g4=proj(g,0,8)
  t=(n-1)**2*(z-1)/(2*n)
  def com(v):return proj((n-1)**2*D(t,nn-1)*(1+w*v*(v-2)),0,4)
  Xp=com(t*(n-1)/(2-n-t));Xm=com(-t*(n-1+t)/n)
  def Y(s,t,u):
   return s**2+s*t*u*(s-1)*H(s,t,u)/(d(s)*d(t)*d(u))
  t=(z-1)*(n-1)/2;u=1-n-t
  base=D(t,nn-1)/(4*n)
  y0=proj(n*n*base*Y(n,t,u),2,2)
  y3=proj(base,2,2)
  y4=proj(base*4*(n-1)**2*Y(u,n,t),2,6)
  for jj in range(2,2*nn+3):
   j=S.Integer(jj);f0=(j+1)*(j+2)/(16*j*(j-1))
   a=b=c=0
   if j in g0:
    a=w*y0.get(j-2,0)**2/(f0*g0[j]*Xp[j-2])
    b=w*y3.get(j-2,0)**2/(f0*g0[j]*Xm[j-2])
   if j>=4:
    f4=(j+4)*(j+3)/((j-2)*(j-3))
    c=w*y4.get(j-4,0)**2/(f4*g4[j-4]*Xm[j-2])
   for index,r in enumerate([a,b+c,c]):
    assert 0<=r<=1,(nn,jj,index,r)
    if r>peak[index][0]:peak[index]=(r,(nn,jj))
  print(nn,peak,flush=True)
if __name__=='__main__':run(12)
