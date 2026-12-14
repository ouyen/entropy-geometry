"""Coefficientwise certificate over 2<=H<=4. H=(4+4u)/(1+2u), u>=0."""
from math import gcd
def shift(A):
    L=1
    for j in range(len(A)):
        if any(A[j]):L=L*(2*j+1)//gcd(L,2*j+1)
    V=[[0]*len(A[0]) for _ in range(len(A)+1)]
    for j,P in enumerate(A):
        if not any(P):continue
        for i,v in enumerate(P):
            b=v*(L//(2*j+1))
            V[j+1][i]+=(j+1)*b
            if j:V[j-1][i]+=j*b
    return V,L
def cert(m,lower):
    A=[[1]]
    for b in lower:
        B,l=shift(A)
        C,r=shift(B)
        M=[m[0]**2,2*m[0]*m[1],m[1]**2]
        x,y=[i-2*j for i,j in zip(m,b)]
        X=[v*l*r for v in [x*x,2*x*y,y*y]]
        V=[[0]*(len(A[0])+2) for _ in C]
        for j in range(0,len(C),2):
            for i,c in enumerate(C[j]):
                a=A[j][i] if j<len(A) else 0
                for k in range(3):V[j][i+k]+=M[k]*c-X[k]*a
        g=gcd(*(v for P in V for v in P))
        A=[[v//g for v in P] for P in V]
    return A
N=40
B=[(4*i+a,4*i+b) for i in range(N) for a,b in [(1,2),(4,4)]]
with open('interval.csv','w') as out:
    print("ordinal,degree,entries,nonpositive",file=out)
    for i,m in enumerate(B):
        A=cert(m,B[:i])
        assert len(A)==len(A[0])==2*i+1
        entries=[v for P in A[::2] for v in P]
        bad=sum(v<=0 for v in entries)
        print(i+1,2*i,len(entries),bad,sep=',',file=out,flush=True)
        if bad:print(i+1,bad);break
import csv
with open("interval.csv") as f:
    rows=list(csv.DictReader(f))
assert len(rows)==80 and sum(int(r['entries']) for r in rows)==344520
assert all(int(r["nonpositive"])==0 for r in rows)
print("Validated all 344520 entries through level 80.")
