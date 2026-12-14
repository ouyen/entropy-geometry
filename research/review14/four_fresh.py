import numpy as np
from itertools import combinations_with_replacement as comb
p = 1000033
assert all(p%d for d in range(2,int(p**.5)+1))
for k in (24,25):
    ws=[a for l in range(1,k//2+1) for a in comb(range(2,13),l) if sum(a)==k]
    n=len(ws)
    rng=np.random.default_rng(102)
    a,b=rng.integers(0,p,(2,4,n),dtype=np.int64)
    es=np.zeros((13,n),dtype=np.int64)
    es[0]=1
    for x in np.vstack((a,b,-a-b)):
        es[1:]=(es[1:]+x*es[:-1])%p
    assert not np.any(es[1])
    m=np.ones((n,n),dtype=np.int64)
    for row,w in zip(m,ws):
        for j in w: row[:]=row*es[j]%p
    for i in range(n):
        ii=i+np.where(m[i:,i]!=0)[0][0]
        m[[i,ii]]=m[[ii,i]]
        m[i+1:,i:]=(m[i+1:,i:]-(m[i+1:,i,None]*pow(int(m[i,i]),-1,p)%p)*m[i,i:])%p
    print(k,n,'full rank mod',p)
