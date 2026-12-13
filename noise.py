"""Direct partial-trace verification of the Weyl-noise example. Predictions only."""
import numpy as np
from math import gcd,log2
from itertools import product
from csv import writer
rng=np.random.default_rng(251213)
def H(a):
    z=a[a>1e-12]
    return -z@np.log2(z)
def compute(q,t,p):
    # Discarding C gives a direct sum indexed by x in A. Build full ABD.
    R=np.zeros((q**3,q**3),complex)
    for x,u,v in product(range(q),repeat=3):
        if not p[u,v]:continue
        psi=np.zeros((q,q,q),complex)
        for y in range(q):
            d=(y+t*x+u)%q
            psi[x,y,d]=np.exp(2j*np.pi*v*d/q)/q
        R+=p[u,v]*np.outer(psi,psi.conj())
    def S(keep):
        a=R.reshape([q]*6)
        for i in sorted(set(range(3))-set(keep),reverse=True):
            a=np.trace(a,axis1=i,axis2=i+a.ndim//2)
        return H(np.linalg.eigvalsh(a.reshape(q**len(keep),-1)))
    J=sum(S([i]) for i in range(3))-sum(S([i,(i+1)%3]) for i in range(3))+S(range(3))
    g=gcd(t,q)
    res=p.reshape(q//g,g,q).sum(axis=0)
    predict=log2(q//g)+H(res.flatten())-H(p.flatten())
    visible=log2(q//g)+H(res.sum(1))-H(p.sum(1))
    assert abs(J+predict)<1e-9 and predict>=visible-1e-10
    return J,visible,np.diag(R).real
with open('noise.csv','w',newline='') as f:
    w=writer(f)
    w.writerow(['dimension','lambda','channel','J_ABD','classical_information'])
    for q in [2,3,4,5,6]:
        p=rng.random((q,q));p/=p.sum()
        for t in range(q):
            J,b,_=compute(q,t,p)
            w.writerow([q,t,'random',J,b])
    for t in [0,2,1]:
        out=[]
        for v in [0,2]:
            p=np.zeros((4,4));p[0,0]=p[2,v]=.5
            J,b,z=compute(4,t,p)
            out.append(z)
            print(t,v,round(J,8),b)
            w.writerow([4,t,'shift' if v==0 else 'correlated',J,b])
        assert np.allclose(*out)
