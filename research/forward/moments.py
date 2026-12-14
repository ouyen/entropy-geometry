import mpmath as m
m.mp.dps=60
Z=[2*m.zeta(2*k+3) for k in range(10)]
def exact(x,l):return -(m.digamma(1+x)+m.digamma(1-x)+2*m.euler)/x**2+l/(1-x*x)
def check(x,l):
 def regular(t):
    u=-x-t
    V=m.fprod(m.gamma(1-q)/m.gamma(1+q) for q in [x,t,u])
    return (V-1)/(x*t*u)+l*V/((1+x)*(1+t)*(1+u))
 assert abs(regular(m.mpf('1e-24'))-exact(x,l))<m.mpf('1e-21')
 assert abs(m.fsum((2*m.zeta(2*j+3)+l)*x**(2*j) for j in range(130))-exact(x,l))<m.mpf('1e-43')
for l in (-1,-.5,0,.75):
 a,b,c=[z+l for z in Z[:3]]
 print('lambda, A0,A1,A2, R, I, L*M',l,*[m.nstr(r,15) for r in (a,b,c,b/a**(m.mpf(5)/3),a*c/b**2,(a/8)**(m.mpf(1)/6))])
 for x in ('.07','.25','.65'):check(m.mpf(x),l)
print('relative change of R',float(((Z[1]-.5)/Z[1])*(Z[0]/(Z[0]-.5))**(m.mpf(5)/3)-1))
for k in range(3):
 z=2*k+3
 lo=lambda s:2*sum(m.mpf(i)**(-s) for i in range(1,101))
 hi=lambda s:lo(s)+m.mpf(2)/(s-1)*100**(1-s)
 if k==0:assert 3*hi(z)-5*lo(z+2)+2<0
