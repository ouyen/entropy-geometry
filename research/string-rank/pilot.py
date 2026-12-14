from gravitons import *
from collections import defaultdict
from itertools import product
def alpha(n):
    return {(n-3*j)//2:Q(factorial((n-3*j)//2+j-1),factorial(j)*factorial((n-3*j)//2)) for j in range(1,n//3+1,2)}
def cols(n):
 for part in partitions(n):
    out={(0,0,0,0):Q(1)}
    for j in part:
        r=defaultdict(Q)
        for (a,b,c,d),v in out.items():
            for i,t in alpha(j).items():
                h=(j-2*i)//3
                r[a+i,b+h,c,d]+=v*t
                r[a,b,c+i,d+h]+=v*t
        out=r
    yield part,{k:v for k,v in out.items() if k[:2]>=k[2:]}
if __name__=='__main__':
 import sympy as s
 for n in range(3,45):
    C=dict(cols(n))
    l=len(C);R=rank(C.values())
    print(n,l,R,flush=True)
    if R<l:
        mat=s.Matrix([[c.get(k,0)for c in C.values()]for k in set().union(*C.values())])
        for w in mat.nullspace()[:1]:print([(a,t) for a,t in zip(C,w) if t])
        break
