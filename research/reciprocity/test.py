"""Exact corner cases and high-spin diagnostics. Run Python with assertions enabled."""
import sympy as s
from itertools import combinations
import mpmath as mp
from pathlib import Path
from fractions import Fraction
from math import comb
t,z=s.symbols("t z")
def row(S,m):
    # m denotes a mass squared. Scalar residue up to normalization.
    a=1/((m-t)*(2*m+t))
    for p in S:
        if p!=m:a*=(p+t)*(p-m-t)/((p-t)*(p+m+t))
    a=s.cancel(a)
    return s.cancel(a/a.subs(t,0))
def check():
    cnt=valid=0
    for size in range(1,9):
        for add in combinations(range(2,9),size-1):
            S=(1,)+add
            good=True
            for i,m in enumerate(S):
                cnt+=1
                # exact orders at positive t in integer mass grids
                num=set(q-m for q in S if q>m)
                den=set(S)
                first=min(den-num)
                assert (first==1)==(m+1 not in S)
                if any(q<first for q in num-den):good=False
            if good:
                valid+=1
                k=next(j for j in range(1,10) if j not in S)-1
                assert all(m+k+1 not in S or not all(m+j in S for j in range(1,k+1)) for m in S)
    print("Spectra, rows, passing first-mismatch necessary test",128,cnt,valid)
    for S in [(1,2,3,4,5),(1,3,4,5),(1,2,4,6,8),(1,s.Rational(5,2),s.Rational(15,4))]:
        for m in S:
            a=row(S,m)
            poles={p for p in s.roots(s.denom(a),t) if p>0}
            assert poles=={p for p in S if m+p not in S}
            assert s.cancel(a-a.subs(t,-m-t))==0
    bad=row((1,3,4,5),3)
    assert bad.subs(t,2)==0 and s.denom(bad).subs(t,1)!=0
    print("Gap-only impostor: m=3 in {1,3,4,5} gives",bad,"zero at t=2 before pole at t=3")
    # positive Legendre coefficients are impossible; check an exact negative Taylor term
    print("derivative at origin",s.diff(bad,t).subs(t,0))
    for N in range(1,10):
        S=tuple(range(1,N+1))
        for m in S:
            a=row(S,m)
            assert min(p for p in s.roots(s.denom(a),t) if p>0)==N+1-m
    print("45 exact truncated-ladder rows passed")
def fmp(x):return mp.mpf(int(x.p))/int(x.q)
def waves(N,m,limit=90):
    # On a finite ladder, partial fractions and the Legendre Q recurrence.
    mp.mp.dps=360
    a=s.cancel(row(tuple(range(1,N+1)),m).subs(t,m*(z-1)/2))
    n,d=s.fraction(a)
    assert s.degree(n,z)<s.degree(d,z)
    data=[]
    for x in sorted(p for p in s.roots(d,z) if p>1):
        c=-n.subs(z,x)/s.diff(d,z).subs(z,x)
        y=fmp(x)
        Q=[mp.log((y+1)/(y-1))/2]
        Q.append(y*Q[0]-1)
        for j in range(1,limit):
            Q.append(((2*j+1)*y*Q[j]-j*Q[j-1])/(j+1))
        data.append((fmp(c),Q))
    a1=1+mp.mpf(2)/m
    out=[]
    for J in range(0,limit+1,2):
        aj=2*(2*J+1)*sum(c*q[J] for c,q in data)
        assert aj>0
        out.append((J,aj*mp.legendre(J,a1)))
    return out
if __name__=='__main__':
    check()
    with open("tails.csv","w") as out:
        print("N,m,J,weighted_coefficient",file=out)
        for N,m in [(4,4),(5,4),(6,4),(8,4)]:
            A=waves(N,m)
            for j,c in A:print(N,m,j,mp.nstr(c,18),sep=",",file=out)
            estimate=mp.log(A[-2][1]/A[-1][1])/2
            expected=mp.acosh(1+mp.mpf(2)*(N+1-m)/m)-mp.acosh(1+mp.mpf(2)/m)
            print("N,m,last term, estimated and predicted decay",N,m,*[mp.nstr(v,10) for v in [A[-1][1],estimate,expected]])
            assert abs(estimate-expected)<mp.mpf("0.0001")
    bad=row((1,3,4,5),3)
    assert s.diff(bad,t,3).subs(t,0)/6==-s.Rational(3244991,592704000)
    # Structural check for repeated integer blocks. No positivity assumed here.
    checks=0
    for h in range(1,10):
        for bits in range(2**(h-1)):
            B=[b for b in range(1,h+1) if b==h or bits>>(b-1)&1]
            M=[x for x in range(1,5*h+1) if (x-1)%h+1 in B]
            periods=[m for m in M if all(((x+m-1)%h+1 in B)==((x-1)%h+1 in B) for x in range(h))]
            assert periods==list(range(periods[0],5*h+1,periods[0]))
            indices=[M.index(p)+1 for p in periods]
            assert indices==list(range(indices[0],len(M)+1,indices[0]))
            checks+=1
    print("Periodic block combinatorics checked:",checks)
    # Arithmetic identities for h=3, B={1,3}, not a claim of unitarity.
    mp.mp.dps=60
    for j in [3,5,7,9]:
        hur=(mp.zeta(j,mp.mpf(1)/3)+mp.zeta(j))/(3**j)
        L=mp.dirichlet(j,[0,1,-1])
        assert abs(hur-((1+mp.mpf(3)**(-j))*mp.zeta(j)+L)/2)<mp.mpf("1e-55")
    print("Hurwitz/Dirichlet transformation checked at 3,5,7,9")
