"""Exact Legendre coefficients of polynomial cores. q=H numerator, d=denominator."""
from math import gcd
from fractions import Fraction
def core(M,lower):
    # Ignore a positive normalization. Each factor is M^2 z^2 - (M-2b)^2.
    # Multiplication by z in the P_j basis uses a common denominator L.
    a=[1]
    for b in lower:
        orig=a
        den=1
        for _ in range(2):
            L=1
            for j,v in enumerate(a):
                if v:L=L*(2*j+1)//gcd(L,2*j+1)
            c=[0]*(len(a)+1)
            for j,v in enumerate(a):
                if v:
                    y=v*(L//(2*j+1))
                    if j:c[j-1]+=j*y
                    c[j+1]+=(j+1)*y
            den*=L
            a=c
        for j in range(len(a)):
            a[j]=a[j]*M*M-(orig[j] if j<len(orig) else 0)*(M-2*b)**2*den
        g=gcd(*a)
        a=[v//g for v in a]
    return a
def audit(q,d,N,out):
    B=[q*i+v for i in range(N) for v in [d,q]]
    for idx,m in enumerate(B):
        a=core(m,B[:idx])
        assert not any(a[1::2]) and len(a)==2*idx+1 and sum(a)>0
        if min(a)<0:
            print('fails sufficient test',q,d,m,a.index(min(a)),flush=True)
            return
        j=min(range(0,len(a),2),key=lambda j:a[j])
        print(q,d,m,len(a)-1,j,Fraction(a[j],sum(a)),sep=',',file=out)
    print('positive cores',q,d,len(B),flush=True)
if __name__=='__main__':
    with open('blocks.csv','w') as out:
        print('q,d,M,degree,min_at_J,smallest_even_coefficient',file=out)
        for q,d in [(3,1),(5,2),(7,2),(4,1),(5,1)]:
            audit(q,d,40,out)
