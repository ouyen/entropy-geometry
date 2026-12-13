"""Separate numerical path. Does not import analysis code or use SciPy."""
from math import comb,log2,fsum
from fractions import Fraction as Q
from pathlib import Path
from itertools import combinations
from functools import lru_cache
import json,csv
@lru_cache(None)
def upper(k,n,alpha):
    # Invert P[X<=k] by bisection. Start from probability mass at k.
    if k==n:return 1.
    c=comb(n,k)
    low,high=k/n,1.
    for _ in range(45):
        x=(low+high)/2
        mass=2**(log2(c)+k*log2(x)+(n-k)*log2(1-x))
        s=mass
        for j in range(k,0,-1):
            mass*=j*(1-x)/((n-j+1)*x)
            s+=mass
            if mass<1e-19:break
        if s<alpha:high=x
        else:low=x
    return high
def h(x):return -fsum(t*log2(t) for t in (x,1-x) if t>0)
reference={(r['run'],int(r['n']),tuple(sorted(map(int,r['ABCD'].split()[:3])))):float(r['I3_lo']) for r in csv.DictReader(open('triples.csv'))}
diff=[];count=0
for path in sorted(Path('.').glob('ibm*.json')):
    for exp in json.load(open(path))['results']:
        d=exp['n_qubits'];hist=exp['measurement_counts'][0];m=sum(hist.values())
        a=.025/15/(2*d+comb(d,2))
        labels=range(d)
        H=[];E={}
        for i in labels:
            c=sum(v for k,v in hist.items() if k[i]=='1')
            H.append(h(upper(max(c,m-c),m,a)))
            for j in range(i):
                e=sum(v for k,v in hist.items() if k[i]!=k[j])
                E[i,j]=E[j,i]=h(min(.5,upper(e,m,a)))
        for tri in combinations(labels,3):
            L=max(H[i]-sum(E[i,j] for j in (*tri,l) if j!=i) for i in tri for l in labels if l not in tri)
            diff.append(abs(L-reference[path.stem,d,tri]))
            count+=int(L>0)
assert len(diff)==len(reference)==9080 and count==187 and max(diff)<1e-9
print('Binomial inversion / exhaustive helper search:',len(diff),count,max(diff))
# Exact lower via the selected even grid. Tangent envelope of F(y) gives an
# independent upper bound on max (F-y*F1)/(1+y). Every tangent quotient
# is monotone. Use the left one up to an intersection, the right one after.
for r in csv.DictReader(open('bounds.csv')):
    k=int(r['k'])
    if k>100:continue
    f=lambda x:1-(1-x)**k-x**k
    y=lambda x:4*x*(1-x)
    F=f(Q(1,2))
    x=Q(1,int(r['colors']))
    low=(f(x)-y(x)*F)/(1+y(x))
    assert abs(float(low)-float(r['lower']))<1e-12
    def tangent(x):
        m=k*((1-x)**(k-1)-x**(k-1))/(4-8*x)
        return f(x)-m*y(x),m-F
    l=Q(0);u=Q(1,2)
    for _ in range(22):
        x=(l+u)/2
        a,b=tangent(x)
        if b>a:l=x
        else:u=x
    a,b=tangent(l);c,d=tangent(u)
    t=(c-a)/(b-d)
    hi=(a+b*t)/(1+t)
    lo=(f(l)-y(l)*F)/(1+y(l))
    assert 0<=hi-lo<Q(1,10**9)
    assert float(lo)-1e-12<=float(r['upper'])<=float(hi)+1e-12
print('Exact rational tangent checks passed for all k=4,...,100.')
