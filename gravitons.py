"""Rational linear algebra of the pole-stripped tree amplitude. No fitted constants."""
from collections import Counter
from math import factorial
from fractions import Fraction as Q
import csv
def partitions(n,lo=3):
    if not n:
        yield ()
    for j in range(lo,n+1,2):
        for tail in partitions(n-j,j):
            yield (j,)+tail
def mul(f,g):
    out=Counter()
    for (i,j),x in f.items():
        for (r,s),y in g.items():
            out[i+r,j+s]+=x*y
    return out
def rank(vectors):
    basis={}
    for v in vectors:
        v=dict(v)
        while v:
            p=min(v)
            if p not in basis:
                basis[p]={i:a/v[p] for i,a in v.items()}
                break
            t=v[p]
            for i,a in basis[p].items():
                v[i]=v.get(i,0)-t*a
                if not v[i]:del v[i]
    return len(basis)
def main(N=40):
    P=[Counter({(0,0):3}),Counter(),Counter({(1,0):2})]
    for i in range(3,N+1):
        P.append(mul(P[i-2],{(1,0):1})+mul(P[i-3],{(0,1):1}))
    with open('graviton-ranks.csv','w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['weight','odd_monomials','kinematic_rank','nullity','Hoffman_dimension'])
        dim=[1,0,1]
        for n in range(3,N+1):
            dim.append(dim[-2]+dim[-3])
            columns={}
            for part in partitions(n):
                p=Counter({(0,0):Q(1)})
                for j,m in Counter(part).items():
                    for _ in range(m):p=mul(p,P[j])
                    p=Counter({key:v*Q(2,j)**m/factorial(m) for key,v in p.items()})
                columns[part]=p
            if n==10:
                assert columns[(3,7)]=={(2,2):4} and columns[(5,5)]=={(2,2):2}
            R=rank(columns.values())
            assert R==len(set(map(len,columns)))
            w.writerow([n,len(columns),R,len(columns)-R,dim[n]])
            if n in [8,10,12,14,20,30,40]:print(n,len(columns),R,len(columns)-R,dim[n])
if __name__=='__main__':main()
