from fractions import Fraction as Q
from itertools import combinations
from math import prod
import csv
def load(w):
 with open(f'../string-rank/relation{w}.csv') as f:
    return [(list(map(int,p.split())),Q(c)) for p,c,_ in list(csv.reader(f))[1:]]
def moment(j,X):return Q(sum(x**j for x in X),j)
def val(w,X):
 m={j:moment(j,X) for j in range(3,w+1,2)}
 return sum(c*prod(m[j] for j in p) for p,c in load(w))
def plus(X):return prod(a+b for a,b in combinations(X,2))
def tri(X):return prod(X[0]+a+b for a,b in combinations(X[1:],2))
from itertools import permutations
from collections import Counter
from math import factorial
from random import Random
from flint import nmod_mat,fmpq_poly
import sympy as S
import mpmath as mp
mp.mp.dps=50
def parts(w,lo=3):
 if not w: yield (); return
 for j in range(lo,w+1,2):
    for p in parts(w-j,j):yield (j,)+p
def block_rank(r,w):
 rng=Random(101*r+w); prime=1000003
 terms=list(parts(w)); rows=[]
 for i in range(len(terms)+4):
    X=[]
    for k in range(r):
        a,b=rng.randrange(prime),rng.randrange(prime)
        X.extend([a,b,-a-b])
    m={j:sum(pow(x,j,prime) for x in X)*pow(j,-1,prime)%prime for j in range(3,w+1,2)}
    rows.append([prod(m[j] for j in p)%prime for p in terms])
 return nmod_mat(rows,prime).rank(),len(terms)
def polynomial():
 # Expand the power sums by direct binomial products in x,y,u,v.
 from math import comb
 from collections import defaultdict
 def times(A,B):
    out=defaultdict(Q)
    for a,c in A.items():
        for b,d in B.items():
            out[tuple(x+y for x,y in zip(a,b))]+=c*d
    return out
 m={j:{k:Q(-comb(j,i),j) for i in range(1,j) for k in [(i,j-i,0,0),(0,0,i,j-i)]} for j in range(3,26,2)}
 out=defaultdict(Q)
 for p,v in load(25):
    if not v:continue
    a={(0,0,0,0):v}
    for j in p:a=times(a,m[j])
    for key,c in a.items():out[key]+=c
 assert not any(out.values())
 print('W25 direct expansion',len(out),'positions all zero')
def rankchecks():
 polynomial()
 for r,w in [(2,25),(3,25),(3,55),(4,55)]:
    rnk,n=block_rank(r,w)
    print(r,w,rnk,n,flush=True)
    assert n-rnk==int((r,w) in [(2,25),(3,55)])
 for w in (25,55):
    for p,c,d in list(csv.reader(open('../string-rank/relation%d.csv'%w)))[1:]:
        q=p.split()
        assert Q(c)*prod(factorial(k) for k in Counter(q).values())==Q(d)*(-2)**len(q)
 for n,w in [(6,25),(10,55),(11,55)]:
    for stride in (0,3,7):
        X=list(range(1+stride,n+stride));X.append(-sum(X))
        c=val(w,X)/(plus(X)*(tri(X) if n==6 else prod(X) if n==10 else 1))
        assert c==(15 if n==6 else -1)
        if not stride: print('N',n,'weight',w,'constant',c,'witness',val(w,X))
def kinematic(r):
 # A=1, B=3, C=5, moving labels 2,4,(6). Use exact integer spinors.
 I=(2,4,6)[:r]; pairs=[(1,i+1) for i in range(r)]
 a={1:(1,0),3:(0,1),5:(1,1)};b={1:(sum(y for x,y in pairs),-1),3:(-r,-1),5:(0,1)}
 X=[]
 for i,(x,y) in zip(I,pairs):a[i]=(-y,x);b[i]=(1,0);X.extend([x,y,-x-y])
 def br(t,i,j):return t[i][0]*t[j][1]-t[j][0]*t[i][1]
 def inv(i,j):return br(a,i,j)*br(b,i,j)
 assert all(sum(a[i][k]*b[i][l] for i in a)==0 for k in range(2) for l in range(2))
 assert all(not br(b,i,j) and br(a,i,j) for i,j in combinations(I,2))
 assert X==[inv(i,j) for i in I for j in (1,3,5)]
 for h,g in [(3,5),(5,3)]:
    total=Q(0)
    for p in permutations(I):
        seq=(1,)+p+(h,g,1)
        total+=Q(1,prod(br(a,i,j) for i,j in zip(seq,seq[1:])))
    assert total==Q(br(a,1,h)**(r-1),br(a,h,g)*br(a,g,1)*prod(br(a,1,i)*br(a,i,h) for i in I))
    assert total
    print('r',r,'endpoint',h,'PT sum',total)
 def G(k):return mp.gamma(1+mp.mpf(k)/17)
 closed=mp.fprod(G(k)/G(-k) for k in X)
 disk=mp.fprod(G(x)*G(y)/G(x+y)*G(x)*G(-x-y)/G(-y)*mp.sincpi(mp.mpf(x)/17) for x,y in pairs)
 assert abs(closed-disk)<mp.mpf('1e-45')
 print('Gamma ratio',mp.nstr(closed,23),'25 relation times 17^25',val(25,X))
 assert val(25,X)==(0 if r==2 else -1612431360)
def residues():
 for n in range(1,31):
    y=mp.mpf('0.37')
    exact=y*(1-y/n)*mp.fprod((1-y/j)**2 for j in range(1,n))
    e=mp.mpf('1e-25')
    R=lambda x: mp.gamma(1+x)/mp.gamma(1-x)
    got=e*R(-n+e)*R(y)*R(n-y-e)
    assert abs(got-exact)<mp.mpf('1e-21')
 print('30 simple residues verified')
if __name__=='__main__':
 rankchecks()
 for r in (2,3):kinematic(r)
 residues()
