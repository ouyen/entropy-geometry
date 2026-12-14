"""Exact integer Legendre projections for the one-defect necessity test."""
from math import factorial,comb
import sys
def projections(n):
    # x=cos(theta), t=n(x-1)/2. Store coefficients in y=x^2.
    # D times (2^(n-1) (n-1)!)^2.
    core=[1]
    for i in range(1,n-1):
        c=-(n-2*i)**2
        core=[c*v+n*n*u for v,u in zip(core+[0],[0]+core)]
    # Final quadratic is n^2*x^2-(n-2)^2. Thus correction is
    # n/(n+1) times [D - 4(n-1)*core] in this normalization.
    D=[-(n-2)**2*v+n*n*u for v,u in zip(core+[0],[0]+core)]
    assert sum(D)==(2**(n-1)*factorial(n-1))**2
    scale=factorial(4*n+1)
    weights=[scale//(2*i+1) for i in range(n)]
    for j in range(0,2*n,2):
        k=j//2
        a=sum(weights[i]*D[i] for i in range(k,n))
        c=sum(weights[i]*core[i] for i in range(k,n-1))
        yield j,(n+1)*a,n*(a-4*(n-1)*c)
        for i in range(k+1,n):
            weights[i],rem=divmod(weights[i]*(2*i-j),2*i+j+3)
            assert rem==0
def check(N):
    tests=0
    for n in range(2,N+1):
        for j,a,b in projections(n):
            tests+=1
            for x,y in [(-1,1),(3,4)]:
                if y*a+x*b<0:
                    print('negative',n,j,x,y,flush=True)
                    return
                if y*a+x*b==0:
                    print('zero',n,j,x,y,flush=True)
        if n in [10,30,80,120,200,300,500] or n==N:
            print('passed through',n,'coefficients including level 1:',tests+1,flush=True)
    for m in range(1,61):
        for r in range(1,m+1):
            # factorial ratio and direct product agree in unscaled variable
            top,bottom=r,2
            for i in range(1,m+1):
                if i!=r:
                    top*=i*i
                    bottom*=abs(i*i-r*r)
            assert top*factorial(m-r)*factorial(m+r)==bottom*r*factorial(m)**2
    print('paired-pole residue checks passed, m=1..60')
if __name__=='__main__':
    check(int(sys.argv[1]) if len(sys.argv)>1 else 120)
