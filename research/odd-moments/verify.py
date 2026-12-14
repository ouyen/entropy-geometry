"""Exact certificates for the restriction lemma, plus polynomial and lift checks."""
from itertools import combinations
from math import isqrt, comb, prod
from fractions import Fraction
from random import Random
import sys

def parts(d,n):
    if d==0: yield ()
    for j in range(2,min(n,d)+1):
        for t in parts(d-j,j): yield (j,)+t

def rows(n,d,p,method):
    columns=list(parts(d,n))
    gen=Random(25)
    state=1729
    for _ in columns:
        if method=='elementary':
            e=[1]+[0]*n
            for i in range(n//3):
                b,c=gen.randrange(p),gen.randrange(p)
                for j in range(n,1,-1):
                    e[j]=(e[j]+b*e[j-2]+(c*e[j-3] if j>=3 else 0))%p
        else:
            letters=[]
            for i in range(n//3):
                state=48271*state%2147483647
                a=state%p
                state=48271*state%2147483647
                b=state%p
                letters.extend([a,b,-a-b])
            e=[sum(pow(a,j,p) for a in letters)%p for j in range(n+1)]
        yield [prod(e[i] for i in t)%p for t in columns]

def bare(A,p):
    result=1
    for i in range(len(A)):
        if not A[i][i]:
            j=next(j for j in range(i+1,len(A)) if A[j][i])
            A[i],A[j]=A[j],A[i]
            result=-result
        pivot=A[i]
        result=result*pivot[i]%p
        inv=pow(pivot[i],-1,p)
        for row in A[i+1:]:
            factor=row[i]*inv%p
            for j in range(i,len(A)): row[j]=(row[j]-factor*pivot[j])%p
    return result

def certificate(n,d):
    for p,method in [(1000003,'elementary'),(65521,'power')]:
        assert all(p%a for a in range(2,isqrt(p)+1))
        A=list(rows(n,d,p,method))
        if d<=19:
            det=bare(A,p)
        else:
            from flint import nmod_mat
            det=int(nmod_mat(A,p).det())
        print(n,d,method,len(A),p,det,flush=True)
        assert det!=0

def lift(X,h,exponents):
    total=Fraction(0)
    for sub in combinations(range(len(X)),h):
        S=[X[i] for i in sub]
        q=prod(sum(a**j for a in S) for j in exponents)
        cross=prod(Fraction(X[i]+X[j],X[i]-X[j]) for i in sub for j in range(len(X)) if j not in sub)
        total+=prod(S)*prod(a+b for a,b in combinations(S,2))*q*cross
    return total

def checks():
    # The polynomial inequalities are proved in the note. Here we audit edge cases.
    for r in range(3,65):
        L=comb(3*r+2,2)
        for k in range(r-2,-1,-1):
            n=3*r-2*k
            d=(k+1)*(6*r+1-2*k)
            assert L-comb(n,2)==d
            if r==k+2:
                assert 2**(n-1)-1-n-comb(n,2)>d+(8 if k>=2 else 0)
            elif k or r>=4:
                assert comb(n,3)>d+8
                for t in range(1,r-k-1):
                    q=n-3*t
                    u=6 if q==6 else (q-2)*(q-3)
                    assert 3*comb(q,2)>u>=6*(k+1)
    for h in (4,7,10,13):
        X=list(range(1,h));X.append(-sum(X))
        for s in [(),(2,),(3,),(2,2),(8,)]:
            a=lift(X,h,s)
            assert a and a==lift(X+[0],h,s)==lift(X+[101,-101],h,s)
    counts=[len(list(parts(s,13))) for s in range(9)]
    assert counts==[1,0,1,1,2,2,4,4,7]
    print('nullities',counts)
    z=[1]+[0]*260
    for j in range(3,len(z),2):
        for w in range(j,len(z)):z[w]+=z[w-j]
    for r in range(1,8):
        w=25 if r==2 else comb(3*r+2,2)
        print('legs, weight, rank, columns',r+3,w,z[w]-1,z[w])
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions must be on')
    for d in (18,19):certificate(9,d)
    checks()
    if '--core' not in sys.argv:
        for d in (32,33):certificate(12,d)
