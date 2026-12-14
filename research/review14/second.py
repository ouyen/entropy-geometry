"""Independent certificate. Direct triples, power sums, deterministic modular points and plain Python elimination."""
from itertools import combinations
from math import gcd
from sympy import isprime
P=65521
assert isprime(P)
def basis(k,n):
 if not k: yield (); return
 for i in range(min(k,n),1,-1):
    for z in basis(k-i,i):yield (i,)+z
def determinant(N,k):
 terms=list(basis(k,N))
 M=[];seed=1729
 for t in terms:
    values=[]
    for j in range(N//3):
        seed=48271*seed%2147483647
        a=seed%P
        seed=48271*seed%2147483647
        b=seed%P
        values.extend([a,b,-a-b])
    m=[sum(pow(a,j,P) for a in values)%P for j in range(N+1)]
    row=[]
    for col in terms:
        v=1
        for j in col:v=v*m[j]%P
        row.append(v)
    M.append(row)
 det=1
 for i,row in enumerate(M):
    if not row[i]:
        j=next(j for j in range(i+1,len(M)) if M[j][i])
        M[i],M[j]=M[j],M[i];det=-det;row=M[i]
    det=det*row[i]%P
    inv=pow(row[i],-1,P)
    for other in M[i+1:]:
        scale=other[i]*inv%P
        for j in range(i,len(row)):other[j]=(other[j]-scale*row[j])%P
 assert det
 print('N,weight,size,det mod 65521:',N,k,len(terms),det)
for N,k in [(9,18),(9,19),(12,24),(12,25)]:determinant(N,k)
# On the triple swap slice let a,b,d,e,g,h,i,j,k be the 9 entries
# other than x1. Free coordinates a,d,g,h,i,j,k. b=e+d-a, e=-d-g-h-i-j-k.
A,D,*Z=[tuple(int(j==i) for i in range(7)) for j in range(7)]
def add(*args):return tuple(map(sum,zip(*args)))
def neg(a):return tuple(-x for x in a)
B=neg(add(A,*Z));E=neg(add(D,*Z))
def proj(v):
 assert any(v)
 a=gcd(*v)*(1 if next(i for i in v if i)>0 else -1)
 return tuple(i//a for i in v)
def sums(Y):return {proj(add(*s)) for s in combinations(Y,3)}
U=sums([D,E]+Z);V=sums([A,B]+Z)
print('old, new, shared, unmatched',len(U),len(V),len(U&V),len(V-U))
assert (len(U),len(V),len(U&V))==(35,35,15)
# Paired sum is not identically zero on a 3+3+4 split.
aa,bb,cc,dd,ee,ff,gg=[tuple(int(i==j) for i in range(7)) for j in range(7)]
root=[aa,bb,neg(add(aa,bb)),cc,dd,neg(add(cc,dd)),ee,ff,gg,neg(add(ee,ff,gg))]
assert all(any(add(x,y)) for x,y in combinations(root,2))
def oddweights(n):
 a=[1]+[0]*n
 for j in range(3,n+1,2):
    for i in range(j,n+1):a[i]+=a[i-j]
 return a[-1]
assert oddweights(91)==17262
