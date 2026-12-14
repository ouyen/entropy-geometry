import sympy as S
z,l=S.symbols("z l")
w=S.Rational(3,4)
def sol(f,n):
 return S.prod(1+f/i for i in range(1,n))**2
def inv(f,n,a,b):
 d={}
 for i in reversed(range(n+1)):
  p=S.jacobi(i,a,b,z)
  d[i]=S.simplify(f.expand().coeff(z,i)/p.expand().coeff(z,i))
  f=S.simplify(f-d[i]*p)
 return d
for k in range(1,5):
 n=S.Integer(k); x=(l*z-n)/2; y=-x-n; v=n*y/(1+x); t=n*(z-1)/2;u=-n-t
 R=S.cancel(n*n*sol(t,k)*(1-n*t*u/2/(1+n)/(1+t)/(1+u)))
 G=inv(R,2*k-2,0,8)
 B=S.cancel(sol(x,k)*(1-2*w*v+w*v*v)/16)
 h=inv(B,2*k-2,4,4)
 print(n)
 for i in range(2*k-1):
  J=i+4
  N=S.factorial(J+4)/S.factorial(J-4)
  r=S.simplify(S.cancel(h[i]/l**i).subs(l,S.sqrt(n*(n-4))))
  b=S.factor(r**2*n**i*256*N/S.rf(i+5,4)**2/G[i])
  print("J, A, h_reduced, q_min",J,G[i],r,b)
