"""Constructive lower/upper brackets, in floating point. The proof uses no numerical optimization."""
from math import log,exp,expm1,log1p
from scipy.optimize import brentq
import csv
def f(k,x):
    return -expm1(k*log1p(-x))-x**k
def y(x):
    return 4*x*(1-x)
def gap(k,x):
    return (f(k,x)-y(x)*f(k,.5))/(1+y(x))
def bracket(k):
    def grad(x):
        return k*((1-x)**(k-1)-x**(k-1))*(1+y(x))-4*(1-2*x)*(f(k,.5)+f(k,x))
    x=brentq(grad,0,.49999,xtol=1e-18)
    r=max(2,2*int(.5/x))
    r=max([r,r+2],key=lambda a:gap(k,1/a))
    lower=gap(k,1/r)
    upper=gap(k,x)
    c=upper+f(k,.5)
    assert lower<=upper+1e-12
    for j in range(1001):
        t=j/2000
        assert abs(f(k,t)-c*y(t))<=upper+1e-10
    return [k,r,x,lower,upper,upper-lower,k*(1-upper)-8*log(k/8)]
if __name__=='__main__':
    with open('bounds.csv','w',newline='') as out:
        w=csv.writer(out)
        w.writerow(['k','colors','x_star','lower','upper','width','centered_saving'])
        for k in [*range(4,101),256,512,1024,4096,10000,100000,1000000]:
            row=bracket(k)
            w.writerow(row)
            if k in (4,5,8,16,32,64,256,1024,10000,1000000):print(row)
