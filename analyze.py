"""Run here with Python 3, numpy scipy jsonschema. CSV uses zero-based left-to-right bit positions."""
from pathlib import Path
import json,csv,hashlib,itertools,math
import numpy as np
from scipy.stats import beta
from scipy.special import entr
from scipy.optimize import brentq
from jsonschema import Draft202012Validator
from math import log,sqrt,comb
def h(t):return (entr(t)+entr(1-t))/log(2)
def write(file,rows):
 with open(file,'w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def load():
 v=Draft202012Validator(json.load(open('schema.json')))
 runs=[]
 for path in sorted(Path('.').glob('ibm*.json')):
  d=json.loads(path.read_bytes());v.validate(d)
  assert d['protocol']['method']=='population_coherence'
  runs.append(d)
  print(path,hashlib.sha256(path.read_bytes()).hexdigest())
 assert len(runs)==3 and all(len(d['results'])==5 for d in runs)
 return runs
def evaluate(d,r):
 n=r['n_qubits'];z,*q=r['measurement_counts'];m=sum(z.values())
 assert len(q)==n and all(len(b)==n for o in [z]+q for b in o)
 X=np.array([list(map(int,k))for k in z]);w=np.array(list(z.values()))
 y=(X.T*w)@(1-X);E=y+y.T;J=w@X
 p=(z.get('0'*n,0)+z.get('1'*n,0))/m
 c=sum((-1)**i*sum((-1)**b.count('1')*v for b,v in o.items())/sum(o.values()) for i,o in enumerate(q,1))/n
 f=(p+c)/2
 assert np.allclose([p,c,f],[r['P'],r['C'],r['ghz_fidelity']],atol=1e-12,rtol=0)
 # Split 5% familywise error equally across 15 blocks, then equally between geometry and fidelity.
 alpha=.025/15
 t=alpha/(2*n+comb(n,2))
 a=beta.ppf(t,J,m-J+1);b=beta.isf(t,J+1,m-J)
 a[J==0]=0;b[J==m]=1
 bias=np.maximum(b,1-a); up=beta.isf(t,E+1,m-E);up[E==m]=1
 np.fill_diagonal(up,1)
 # weighted Hoeffding: Z contributes range 1/2, each equatorial setting contributes 1/n
 Fmin=f-sqrt(log(1/alpha)*(.25/m+sum(1/(n*n*sum(o.values()))for o in q))/2)
 def score(eps=0):
  return h(np.minimum(1,bias+eps))-np.sum(h(np.minimum(.5,np.sort(up)[:,:3]+eps)),axis=1)
 i=int(np.argmax(score()));idx=np.argsort(up[i],kind='stable')[:3]
 L=float(score()[i]); e=E[i,idx]; plug=h(J[i]/m)-sum(h(e/m))
 robust=brentq(lambda eps:score(eps)[i],0,.5) if L>0 else 0
 base=dict(run=d['run_id'],n=n,shots_Z=m,shots_full=sum(sum(o.values())for o in [z]+q))
 # Maximum over helpers and centers for each unordered triple
 triples=[]
 for T in itertools.combinations(range(n),3):
  val=-math.inf
  for j in T:
   v1,v2=[k for k in T if k!=j]
   l=next(int(k) for k in np.argsort(up[j],kind='stable') if k not in T)
   lb=h(bias[j])-sum(h(min(.5,up[j,k])) for k in (v1,v2,l))
   if lb>val: val=lb;choice=(j,v1,v2,l)
  triples.append(dict(**base,ABCD=' '.join(map(str,choice)),I3_lo=val,distance_lo=max(0,val)/7))
 assert abs(max(row['I3_lo']for row in triples)-L)<1e-9
 return dict(**base,ABCD=' '.join(map(str,[i,*idx])),ones=int(J[i]),disagreements=' '.join(map(str,e)),P=p,C=c,F=f,F_lo=Fmin,I3_plugin_bound=plug,I3_lo=L,distance_lo=max(0,L)/7,tv_radius=robust,positive=sum(row['I3_lo']>0 for row in triples),tested=len(triples)),triples
def ion(p,c,n):
 # g_4=2/3 for a fixed triple plus one helper, g_n for the average across triples
 if p<c or p<.25:return [-2.,-2.]
 H=h((p-sqrt((p-c)*(p+c)))/2)
 return [H-3*h(min(.5,(1-p)*g)) for g in [2/3,(n*n//4)/comb(n,2)]]
def main():
 allrows=[];tr=[]
 for d in load():
  for r in d['results']:
   row,ts=evaluate(d,r);allrows.append(row);tr.extend(ts)
 write('results.csv',allrows);write('triples.csv',tr)
 for v in allrows: print(v['run'][4:8],v['n'],v['ABCD'],v['positive'],*(round(v[k],5)for k in ['F_lo','I3_lo','distance_lo','tv_radius']))
 print('totals',*(sum(v[k] for v in allrows)for k in ['shots_Z','shots_full','positive','tested']))
 # All eligible columns from Monz et al arXiv:1009.6126 Table I, units 0.001
 ions=[]
 for n,p,sp,c,sc in [(4,975,2,939,5),(5,960,4,929,8),(6,916,4,868,8),(8,847,4,787,7),(10,670,8,582,9),(12,533,9,416,10),(14,562,11,454,13)]:
  for k in [0,1,2,3]:
   a,b=ion((p-k*sp)/1000,(c-k*sc)/1000,n)
   ions.append(dict(n=n,P=p/1000,P_sd=sp/1000,C=c/1000,C_sd=sc/1000,down_shift=k,fixed_bound=a,mean_bound=b))
   if k in [0,3]:print('ion',n,k,round(a,5),round(b,5))
 write('ions.csv',ions)
if __name__=='__main__':main()
