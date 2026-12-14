"""Coefficient matrix on r complex MHV split blocks. No fitted or floating-point ranks."""
import numpy as np
from math import prod
from gravitons import partitions

def sampled(r,w,p,seed=20261214):
    parts=list(partitions(w))
    n=len(parts)+10
    gen=np.random.default_rng(seed)
    x,y=gen.integers(0,p,(2,n,r),dtype=np.int64)
    X,Y,Z=x.copy(),y.copy(),(-x-y)%p
    moments={}
    for j in range(1,w+1):
        if j>=3 and j%2:
            moments[j]=((X+Y+Z).sum(1)%p)*pow(j,-1,p)%p
        X,Y,Z=X*x%p,Y*y%p,Z*(-x-y)%p
    M=np.ones((n,len(parts)),dtype=np.int64)
    for i,t in enumerate(parts):
        for j in t:M[:,i]=M[:,i]*moments[j]%p
    return parts,M

def eliminate(A,p):
    assert p**2*3<2**63
    A=A.copy(); piv=[]
    for i in range(A.shape[1]):
        j=len(piv)
        inds=np.flatnonzero(A[j:,i])
        if len(inds)==0:continue
        k=j+inds[0]
        A[[j,k]]=A[[k,j]]
        row=A[j,i:]*pow(int(A[j,i]),-1,p)%p
        A[j,i:]=row
        A[j+1:,i:]=(A[j+1:,i:]-A[j+1:,i,None]*row)%p
        piv.append(i)
    return A,piv

def kernel(r,w,p,seed=20261214):
    parts,M=sampled(r,w,p,seed)
    A,piv=eliminate(M,p)
    free=sorted(set(range(len(parts)))-set(piv))
    out=[]
    for f in free:
        v=[0]*len(parts);v[f]=1
        for i,j in reversed(list(enumerate(piv))):
            v[j]=-sum(int(x)*y for x,y in zip(A[i,j+1:],v[j+1:]))%p
        out.append(v)
    return parts,out
if __name__=='__main__':
    for r in [3,4]:
        for w in range((r+1)*(2*r+3), min(61,(3*r+1)*(3*r+2)//2)+1):
            terms,V=kernel(r,w,1000000007)
            print(r,w,len(terms),len(V),flush=True)
            if V:break
