"""Check the family as a polynomial identity and construct real four-vectors."""
from selection import S,alt,tau,table,all_s,evalat
import numpy as np
w=S.Symbol('w')
shape=[26,-9,3,8,(w-23)/2]
T=alt([1,1,1])
U=3*tau*T+20*alt([3,1,1])
assert S.expand(evalat(T,shape)-w*(9-w*w))==0
assert S.expand(evalat(U,shape)+2*w*(4*w**4-267*w**2+1514079))==0
X=table(all_s)
G=S.Matrix(5,5,lambda i,j:0 if i==j else evalat(X[i,j],shape))
assert S.expand(G[:4,:4].det()-9*(9*w*w-1040))==0
def physical(t):
    s=np.array(G.subs(w,t),dtype=float)
    E=np.sqrt(26)/2
    A=np.array([-E,0,0,-E])
    B=np.array([-E,0,0,E])
    e3,e4,e5=np.array([18,11,23])/(4*E)
    C=np.array([e3,e3,0,0])
    z=(s[0,3]-s[1,3])/(4*E)
    x=e4-s[2,3]/(2*e3)
    D=np.array([e4,x,np.sqrt(e4*e4-x*x-z*z),z])
    P=np.stack([A,B,C,D,-A-B-C-D])
    assert np.isclose(P[4,0],e5)
    return np.max(np.abs(2*(P*[1,-1,-1,-1])@P.T-s))
print("Exact identities passed. Maximum absolute error in real reconstruction:",max(physical(t) for t in np.linspace(-4,4,161)))
