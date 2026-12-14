"""Alternative exact finite checks, no imports from the proof code."""
from fractions import Fraction as Q
from math import comb, factorial,prod
# H_{3/4+l} via direct integration of the rising factorial on shifted intervals.
def kernel(l,M):
    lo=Q(l)-Q(1,4)
    hi=lo+1
    p=[1]
    out=[]
    for j in range(M+1):
        out.append(sum(c*(hi**(i+1)-lo**(i+1))/(i+1) for i,c in enumerate(p))/factorial(j))
        p=[u*j+v for u,v in zip(p+[0],[0]+p)]
    return out
def run():
    hs=[kernel(l,125-4*l) for l in range(32)]
    least=1
    count=0
    for n in range(2,32):
        # weights directly from the central factorial expansion
        def weight(l):
            return abs(Q(comb(n,l)*factorial(2*n-2*l),4**l*factorial(2*n))*prod((2*i-1)**2-Q(9,4) for i in range(1,l+1)))
        for a in range(2*n+1):
            D=2*n+1+a
            v=sum(weight(l)*Q(comb(2*n-l,a),comb(2*n,a))*hs[l][D-2*l] for l in range(1,1+(2*n-a)//2))
            least=min(least,1-v/hs[0][D])
            count+=1
    assert least==Q(56,1881)
    print(count,'direct integral checks passed. Minimum slack:',least)
    # Check stronger W bound at the real maximum over n>=32 for each small k,a
    # via quadratic nonnegativity on n+k >=32+k.
    for k in range(1,26):
        for a in range(2*k-1):
            L=32+k
            A=Q(13,25)*4*(k-Q(1,2))
            M=(2*k+1+a)*(2*k+a)
            B=A*(a+Q(1,2))-M
            C=M*a
            loc=max(L,-B/(2*A))
            assert A*loc**2+B*loc+C>=0
    print('Small-k bound rechecked on continuous n >= 32 by quadratic minima')
if __name__=='__main__':run()
