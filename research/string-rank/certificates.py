"""Exact upper certificates (polynomial expansions) and lower certificates (finite-field minors)."""
import csv, math, sympy as S
from fractions import Fraction as Q
from collections import Counter
from itertools import permutations
from blocks import kernel,partitions
from pilot import cols
def moment(pairs,j):
    return sum(Q(x**j+y**j-(x+y)**j,j) for x,y in pairs)
def detval(r,pairs):
    # tanh(sum_j m_j t^j) = odd E(t) / even E(t), E=prod(1+x_i t)
    z=S.Symbol('z')
    poly=S.Poly(S.prod((1+x*z)*(1+y*z)*(1-(x+y)*z)for x,y in pairs),z)
    d=3*r//2;k=(3*r-3)//2
    h={}
    for i in range(k+d+2):
        h[i]=poly.nth(2*i+3)-sum(poly.nth(2*j)*h[i-j] for j in range(1,i+1))
    return S.Matrix(d+1,d+1,lambda i,j:h.get(k+1+i-j,0)).det()
def upper():
    C=dict(cols(25))
    mat=S.Matrix([[c.get(k,0)for c in C.values()]for k in sorted(set().union(*C.values()))])
    basis=mat.nullspace()
    assert len(basis)==1 and mat.rank()==19
    v=basis[0]*45
    assert mat*v==S.zeros(mat.rows,1)
    with open('relation25.csv','w') as f:
        writer=csv.writer(f);writer.writerow(['partition','coefficient_in_m','amplitude_column_multiplier'])
        for t,b in zip(C,v):
            scale=Q((-2)**len(t),math.prod(math.factorial(n)for n in Counter(t).values()))
            writer.writerow([' '.join(map(str,t)),b,b/S.Rational(scale.numerator,scale.denominator)])
    print('W25: compressed shape',mat.shape,'rank',mat.rank(),'support',sum(bool(b)for b in v))
    for r in (2,3):
        pairs=[(1,i+1) for i in range(r)]
        value=sum(b*math.prod(moment(pairs,j)for j in t) for t,b in zip(C,v))
        print('W25 evaluated on',pairs, value)
        assert value==[0,-1612431360][r-2]
    for r in [1,2,3,4]:
        pairs=[(10,11+i)for i in range(r+1)]
        val=detval(r,pairs)
        print('universal determinant',r,detval(r,pairs[:-1]),val)
        assert detval(r,pairs[:-1])==0 and val!=0
def lower():
    with open('ranks.csv','w') as f:
        wtr=csv.writer(f)
        wtr.writerow(['blocks','legs','weight','columns','rank_lower','rank_upper','prime_1','prime_2'])
        for r,stop in [(1,10),(2,25),(3,55),(4,55)]:
            for w in range(3,stop+1):
                parts=list(partitions(w))
                if not parts:continue
                k=len(parts)
                if r==4 and w!=55:continue
                upper=k-int((r,w)in [(1,10),(2,25),(3,55)])
                vals=[]
                for i,p in enumerate([1000000007,1000000009]):
                    assert S.isprime(p)
                    _,v=kernel(r,w,p,20261214+i)
                    vals.append(k-len(v))
                assert vals==[upper]*2,(r,w,vals,upper)
                wtr.writerow([r,r+3,w,k,max(vals),upper,*vals])
                if w==stop:print('r, w, columns, two ranks:',r,w,k,vals)
if __name__=='__main__':upper();lower()
