"""Exact finite part of the all-level bound. Standard library only."""
from fractions import Fraction as F
from math import comb
from itertools import accumulate
d=F(1,4)
def H(b,M):
    # x/L * (1-x)^(-b) where L=-log(1-x)
    P=F(1);out=[]
    for i in range(M+1):
        if i:P=P*(b+i-1)/i
        out.append(P-sum(out[i-k]/(k+1) for k in range(1,i+1)))
    return out
def check(n):
    top=H(F(3,4),4*n+1)
    h=top
    w=F(1)
    err=[F(0)]*(2*n+1)
    for l in range(1,n+1):
        w*=abs((l-F(5,4))*(l+F(1,4)))/(4*l*(n+F(1,2)-l))
        h=list(accumulate(h))
        for a in range(2*n-2*l+1):
            D=2*n+1+a
            err[a]+=w*h[D-2*l]*F(comb(2*n-l,a),comb(2*n,a))
    return min((1-v/top[2*n+1+a],a) for a,v in enumerate(err))
if __name__=='__main__':
    rows=[(n,*check(n)) for n in range(2,32)]
    assert all(g>0 for n,g,k in rows)
    print('minimum relative margin (margin,n,a)',min((g,n,k) for n,g,k in rows))
    with open('margins.csv','w') as f:
        print('n,minimum_relative_margin,a',file=f)
        for n,g,k in rows:print(n,g,k,sep=',',file=f)
    r=F(13,25);t=F(1);T=0
    for j in range(1,4):
        t*=abs((j-1-d)*(j+d))*r/(j*(j-F(1,2)))
        T+=t
    bound=2*(T+t*r/(1-r))
    print('uniform large-n relative error at most',bound,float(bound))
    assert bound<1
    count=0
    for n in range(32,191):
        for k in range(1,26):
            for a in range(2*k-1):
                assert 25*(2*k+1+a)*(2*k+a)*(n+k-a)<=13*(2*k-1)*(2*n+2*k+1+2*a)*(n+k)
                count+=1
    print("small-k inequalities",count)
