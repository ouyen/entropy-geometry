"""Expand the universal weight-55 relation without sampling."""
from fractions import Fraction as Q
from math import factorial,gcd,lcm,prod
from collections import defaultdict,Counter
from itertools import permutations
import csv

def times(p,q):
    a=defaultdict(Q)
    for x,b in p.items():
        for y,c in q.items():
            a[tuple(sorted(x+y))]+=b*c
    return a
def generate():
    # T'=S'(1-T^2) with S=sum m_j u^j ; T=tanh(S)
    T=defaultdict(dict)
    for j in range(3,20,2):
        vals=defaultdict(Q)
        vals[(j,)]=1
        for k in range(3,j,2):
            for u in range(3,j-k,2):
                for m,c in times(T[u],T[j-k-u]).items():
                    vals[tuple(sorted((k,)+m))]-=Q(k,j)*c
        T[j]=vals
    D=defaultdict(Q)
    for p in permutations(range(5)):
        s=(-1)**sum(x>y for i,x in enumerate(p)for y in p[i+1:])
        tmp={():Q(s)}
        for i,l in enumerate(p):tmp=times(tmp,T[11+2*(i-l)])
        for term,v in tmp.items():D[term]+=v
    D={a:z for a,z in D.items() if z}
    assert D[(11,)*5]==1 and len(D)==368
    assert all(sum(t)==55 for t in D)
    return D
if __name__=='__main__':
    D=generate()
    with open('relation55.csv','w') as f:
        w=csv.writer(f)
        w.writerow(['partition','coefficient_in_m','amplitude_column_multiplier'])
        for k,v in sorted(D.items()):
            factor=Q(prod(factorial(n) for n in Counter(k).values()),(-2)**len(k))
            w.writerow([' '.join(map(str,k)),v,v*factor])
    for r in (3,4):
        moments={j:sum(Q(10**j+(11+i)**j-(21+i)**j,j) for i in range(r))for j in range(3,20,2)}
        val=sum(v*prod(moments[j]for j in k) for k,v in D.items())
        print('determinant expansion at r =',r,':',val)
        assert bool(val)==(r==4)
