"""Illustrative checks only. Run with Python 3 and mpmath."""
import mpmath as m
m.mp.dps = 65
def c(h):
    if h == 2:
        return m.mpf(0)
    # Product over n*h and n*h+1 for n >= 1, via balanced gamma products.
    def part(a):
        g=lambda x:m.gamma(1+(a+x)/h)
        return g(-1)**2*g(2)/(g(1)**2*g(-2))
    return m.mpf(2)/3*part(0)*part(1)
for h in map(m.mpf, ['2','2.001','2.5','3','4']):
    r = c(h)
    print('H',h,'C_H',m.nstr(r,16))
    assert (r==0) if h==2 else (r>0)
    # Independent finite product. For n>N, deficits sum <= 5/N^2.
    N=1500
    prod=m.mpf(2)/3
    for n in range(1,N+1):
        for p in [n*h,n*h+1]:
            prod*=1-4/((p-1)**2*(p+2))
    assert prod*(1-m.mpf(5)/N**2)<=r<=prod
def rational(j,t,h=3):
    n=int(m.ceil(j*m.log(j)))
    # Denominator via ratios of gamma functions
    x=m.mpf(j)**4+1
    a=t/h
    logr=m.loggamma
    return (1-t*t/j)**n*m.exp(logr(x+2*n+1)-logr(x)+logr(x-a)-logr(x+2*n+1-a))
for j in (100,1000,10000,100000):
    assert rational(j,m.mpf(0))==1
    t=m.mpf('5.25')
    ratio=rational(j,t)*j**(t*t)
    print('j',j,'production ratio to asymptote',m.nstr(ratio,10))
assert abs(ratio-1)<m.mpf('.05')
# Nontrivial parity of the winding and cancellation of a simple pole.
for turns in [1,3,-1]:
    gamma=lambda a: 5*m.exp(1j*turns*a)
    val=m.quad(lambda a:turns*(1-gamma(a)/3)*(3/(3-gamma(a)))/(2*m.pi),
               [0,m.pi,2*m.pi])
    assert abs(val-turns)<m.mpf('1e-50')
    print('reflected contour',turns,m.nstr(val.real,5))
