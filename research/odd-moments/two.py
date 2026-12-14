"""Check the exceptional relation and its normalization without a CAS."""
from collections import defaultdict
from fractions import Fraction as Q
from math import comb, prod
from itertools import combinations
import csv
with open('relation25.csv') as file:
    entries=[(tuple(map(int,p.split())),Q(c)) for p,c,_ in list(csv.reader(file))[1:]]
def multiply(A,B):
    out=defaultdict(Q)
    for a,c in A.items():
        for b,d in B.items():
            out[tuple(x+y for x,y in zip(a,b))]+=c*d
    return out
mom={j:{k:Q(-comb(j,i),j) for i in range(1,j) for k in [(i,j-i,0,0),(0,0,i,j-i)]} for j in range(3,26,2)}
result=defaultdict(Q)
for p,v in entries:
    assert sum(p)==25
    if not v:continue
    a={(0,0,0,0):v}
    for j in p:a=multiply(a,mom[j])
    for key,c in a.items():result[key]+=c
assert not any(result.values())
X=(1,2,3,4,5,-15)
v=sum(c*prod(Q(sum(x**j for x in X),j) for j in p) for p,c in entries)
w=prod(a+b for a,b in combinations(X,2))*prod(X[0]+a+b for a,b in combinations(X[1:],2))
assert v==15*w!=0
print(len(result),'positions vanish; product constant',v/w)
