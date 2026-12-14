from flint import nmod_mat
from random import Random
from math import prod
def ps(n,m=2):
 if n==0:yield ()
 for i in range(m,min(n,9)+1):
    for l in ps(n-i,i):yield(i,)+l
for w in range(10,21):
 p=1000003; rng=Random(25)
 P=list(ps(w))
 a=[]
 for _ in range(len(P)):
    e=[1]+[0]*9
    for i in range(3):
        b,c=rng.randrange(p),rng.randrange(p)
        for j in range(9,1,-1):
            e[j]=(e[j]+b*e[j-2]+(c*e[j-3] if j>=3 else 0))%p
    a.append([prod(e[i] for i in k)%p for k in P])
 M=nmod_mat(a,p)
 print(w,len(P),M.rank(),M.det())
