from math import prod
from itertools import combinations
from sympy import Matrix
def det(X):
 assert sum(X)==0
 E=[1]
 for x in X:
    E=[a+x*b for a,b in zip(E+[0],[0]+E)]
 E+=[0]*30
 h=[]
 for j in range(12):
    h.append(E[2*j+3]-sum(E[2*i]*h[j-i] for i in range(1,j+1)))
 return Matrix(7,7,lambda i,j:h[5+i-j] if 5+i-j>=0 else 0).det()
for n in (12,13,14):
 X=list(range(1,n)); X.append(-sum(X))
 d=det(X)
 if n==12:assert not d
 else:
    v=prod(a+b for a,b in combinations(X,2))*(prod(X) if n==13 else 1)
    print(n,'det/staircase',d/v)
    assert abs(d)==abs(v)
# four and five decomposed blocks
for r in (4,5):
 X=[j for i in range(r) for j in (10,i+11,-i-21)]
 print('blocks',r,'det',det(X))
