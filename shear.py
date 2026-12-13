"""Check the Z/(p^r) shear family and emit OpenQASM 2 for its smallest factor."""
from math import log2,gcd
import numpy as np
from itertools import combinations,product
from pathlib import Path
def cut(T,s):
 x=np.moveaxis(T,s,range(len(s))).reshape(T.shape[0]**len(s),-1)
 w=np.linalg.svd(x,compute_uv=False)**2; w=w[w>1e-13]
 return -w@np.log2(w)
count=0
for q in [2,3,4,5,7,8,9,16]:
 for l in range(q):
  T=np.zeros([q]*4)
  for x,y in product(range(q),repeat=2):T[x,y,x,(y+l*x)%q]=1/q
  s=[cut(T,(i,)) for i in range(4)]+[cut(T,(0,i)) for i in [1,2,3]]
  k=log2(q/gcd(q,l));u=log2(q)
  assert np.allclose(s,[u]*4+[2*u,k,2*u])
  assert abs(sum(s[:4])-sum(s[4:])+k)<1e-10
  count+=1
print('shear family, exact predictions vs direct singular values:',count)
folder=Path('circuits');folder.mkdir(exist_ok=True)
P={'Z':np.diag([1,-1]),'X':np.array([[0,1],[1,0]]),'Y':np.array([[0,-1j],[1j,0]])}
for b in (0,1):
 state=np.zeros(16)
 for x,y in product(range(2),repeat=2):state[8*x+4*y+2*x+(y^(b*x))]=.5
 for axes in product('XYZ',repeat=4):
  code='OPENQASM 2.0;\ninclude "qelib1.inc";\nqreg q[4];\ncreg c[4];\nh q[0];\nh q[1];\ncx q[0],q[2];\ncx q[1],q[3];\n'
  if b:code+='cx q[0],q[3];\n'
  for i,a in enumerate(axes):
   if a=='Y':code+=f'sdg q[{i}];\n'
   if a!='Z':code+=f'h q[{i}];\n'
  (folder/f"{b}_{''.join(axes)}.qasm").write_text(code+'measure q -> c;\n')
 # ideal Pauli reconstruction from all nontrivial and trivial Paulis
 rho=np.zeros((16,16),complex)
 for obs in product([np.eye(2),*P.values()],repeat=4):
  op=np.array([[1.]])
  for H in obs:op=np.kron(op,H)
  rho+=(state@op@state)*op/16
 assert np.allclose(rho,np.outer(state,state))
print('162 Pauli tomography circuits emitted; ideal Pauli expansion checked')
