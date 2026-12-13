"""Checks for minimax errors for GHZ resource networks. No hardware data."""
from math import comb
from itertools import combinations
from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog
def d(k):
    b=k*k//4
    return F(b-k+1,b+k-1)
def overlap(k):
    b=(k+1)**2//4
    return F(k*(b-k-1),k+b)
def lp(n,edges):
    # Upper bound only: graphs restricted to the labeled vertices. The
    # unrestricted lower bound in the manuscript comes from max multiflow.
    pairs=list(combinations(range(n),2))
    subsets=[set(i for i in range(n-1) if m>>i&1) for m in range(1,1<<(n-1))]
    M=np.array([[int((i in U)!=(j in U)) for i,j in pairs] for U in subsets])
    s=np.array([sum(w for e,w in edges if 0<len(U.intersection(e))<len(e)) for U in subsets])
    res=linprog([0]*len(pairs)+[1],A_ub=np.c_[np.r_[M,-M],-np.ones(2*len(s))],
                b_ub=np.r_[s,-s],method='highs')
    assert res.success
    return res.fun
if __name__=='__main__':
    for k in range(4,101):
        b=(k+1)**2//4
        w=F(2*k+1,k+b)
        assert max(abs(w*j*(k+1-j)-(k if j==1 else k+1)) for j in range(1,(k+1)//2+1))==overlap(k)
        assert overlap(k)<(k+1)*d(k)
        if k<=9:
            a=lp(k+1,[(e,1) for e in combinations(range(k+1),k)])
            assert abs(a-float(overlap(k)))<1e-8
            print('k',k,'overlap',overlap(k),'separate',(k+1)*d(k))
    for k in range(4,9):
        # two vertices of color zero, two of color one, other colors singletons
        E=[((i,j,*range(2,k)),w) for i,j,w in [(0,1,1),(k,1,2),(0,k+1,3),(k,k+1,4)]]
        E+=[((0,1),7),((1,2,3),4)]
        assert abs(lp(k+2,E)-float(10*d(k)))<1e-8
    print('Checks passed: 97 exact profiles, six overlapping and five transversal LPs.')
