"""Minimal exact circuit simulation of the emitted gate subset only. q[0] is the left tensor factor."""
import re,itertools
from pathlib import Path
import numpy as np
from functools import reduce
from analyze import write
H=np.array([[1,1],[1,-1]])/np.sqrt(2)
P=dict(I=np.eye(2),X=np.array([[0,1],[1,0]]),Y=np.array([[0,-1j],[1j,0]]),Z=np.diag([1,-1]))
gate=dict(h=H,sdg=np.diag([1,-1j]))
def simulate(path):
 psi=np.eye(16,dtype=complex)[0]
 lines=path.read_text().splitlines()
 assert lines[:4]==['OPENQASM 2.0;','include "qelib1.inc";','qreg q[4];','creg c[4];'] and lines[-1]=='measure q -> c;'
 for op in lines[4:-1]:
  idx=[int(x) for x in re.findall(r'q\[(\d)\]',op)]
  name=op.split()[0]
  if name=='cx':
   i,j=idx
   psi=psi[[k^(((k>>(3-i))&1)<<(3-j)) for k in range(16)]]
  else:psi=reduce(np.kron,[gate[name] if i==idx[0] else P['I'] for i in range(4)])@psi
 return abs(psi)**2
rows=[]
for arm in (0,1):
 vals={}
 paths=sorted(Path('circuits').glob(f'{arm}_*.qasm'))
 assert len(paths)==81
 for path in paths:
  axes=path.stem[2:];pr=simulate(path)
  for k,w in enumerate(pr):rows.append(dict(arm=arm,axes=axes,q0q1q2q3=f'{k:04b}',ideal_probability=w))
  for a in itertools.product(*[('I',x) for x in axes]):
   parity=np.array([(-1)**sum(int(y) for x,y in zip(a,f'{i:04b}') if x!='I') for i in range(16)])
   val=pr@parity
   assert abs(vals.get(a,val)-val)<1e-9
   vals[a]=val
 assert len(vals)==256
 rho=sum(t*reduce(np.kron,[P[x]for x in a]) for a,t in vals.items())/16
 psi=np.zeros(16)
 for x,y in itertools.product([0,1],repeat=2):psi[8*x+4*y+2*x+(y^(arm*x))]=.5
 assert np.allclose(rho,np.outer(psi,psi))
 print('QASM simulation arm',arm,'max matrix error',np.max(abs(rho-np.outer(psi,psi))))
write('ideal_probabilities.csv',rows)
