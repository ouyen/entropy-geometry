"""Independent numerical checks. No downloaded code is executed."""
import itertools,math
import numpy as np
from scipy.optimize import linprog
from analyze import h,ion
rng=np.random.default_rng(120726)
cuts=[(0,),(1,),(2,),(3,),(0,1),(0,2),(0,3)]
sign=np.array([1]*4+[-1]*3)
# extreme rays: six terminal edges and four-leg star of capacity 1
R=np.array([[int((i in s)!=(j in s)) for i,j in itertools.combinations(range(4),2)]+[len(s)] for s in cuts])
def project(s):
 d=linprog([0]*7+[1],A_ub=np.c_[np.r_[R,-R],-np.ones(14)],b_ub=np.r_[s,-s],method='highs').fun
 assert abs(d-max(0,sign@s)/7)<1e-7
def entropy(p):
 p=p[p>1e-14];return -p@np.log2(p)
def code(q,l):
 xy=np.indices((q,q)).reshape(2,-1);x,y=xy;arr=np.array([x,y,(x+y)%q,(x+l*y)%q])
 ans=[]
 for s in cuts:
  d=[j for j in range(4) if j not in s]
  T=np.zeros((q**len(s),q**len(d)))
  T[np.ravel_multi_index(arr[list(s)],(q,)*len(s)),np.ravel_multi_index(arr[d],(q,)*len(d))]=1/q
  ans.append(entropy(np.linalg.svd(T,compute_uv=False)**2))
 return np.array(ans)
count=0
for p,r in [(2,1),(2,2),(2,3),(2,4),(3,1),(3,2),(5,1),(7,1)]:
 q=p**r
 for l in range(q):
  s=code(q,l)
  v=np.log2(math.gcd(l,q));u=np.log2(math.gcd(l-1,q))
  assert np.allclose(s,[math.log2(q)]*4+[2*math.log2(q)-u,2*math.log2(q),2*math.log2(q)-v])
  for m in [0,r,2*r,2*r+1]:
   project(s+m*math.log2(p))
  if q==4:print('Z4',l,s.round(6),'I3 including two ideal GHZ4:',round(sign@(s+2),8))
  count+=1
print('SVD checks',count,'LP checks',4*count)
def state_check(T):
 n=4;T=T/np.linalg.norm(T);psi=T.reshape([2]*n+[-1])
 def S(*ss):
  a=np.moveaxis(psi,ss,range(len(ss))).reshape(2**len(ss),-1)
  return entropy(np.linalg.svd(a,compute_uv=False)**2)
 s=np.array([S(0),S(1),S(2),S(0,1,2),S(0,1),S(0,2),S(1,2)])
 I=sign@s;project(s)
 pr=np.sum(abs(T)**2,axis=1);bb=np.array(list(itertools.product([0,1],repeat=n)))
 p=min(1,pr[0]+pr[-1]); c=2*abs(np.vdot(T[0],T[-1]))
 for a in range(3):
  e=pr@(bb[:,a,None]!=bb)
  assert I>=h(pr@bb[:,a])-sum(h(e))-1e-8
 if p>.25: assert I>=ion(p,min(c,p),4)[0]-1e-8
 return I
for j in range(600):
 k=[1,2,4,16][j%4];z=rng.normal(size=(16,k))+1j*rng.normal(size=(16,k))
 z/=np.linalg.norm(z);z[[0,-1],0]+=10**rng.uniform(-2,2)
 state_check(z)
print('random pure/mixed checks',600)
for delta in [0,.0001,.001,.01,.05,.15,.3]:
 z=np.zeros((16,1),complex);z[[0,15],0]=math.sqrt((1-delta)/2)
 z[[3,5,6,9,10,12],0]=1j*math.sqrt(delta/6)
 I=state_check(z)
 assert abs(I-(1-3*h(2*delta/3)+2*delta))<1e-8
print('coherent-error examples passed')
