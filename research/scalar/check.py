from exact import *
from flint import fmpq_mat
from sys import argv
def solution():
 c=[Q(1)]+[Q(round(1000*float(v)),1000) for v in open("sol.txt")]
 c[-1]=Q(9,4)
 ids=[1,2,4]
 A=[];b=[]
 for x,y in [(1,1),(1,2),(1,-2)]:
    row=[v[0] for v in basis(Poly([x]),Poly([y]))]
    A.append([row[i] for i in ids]);b.append([-sum(v*c[i] for i,v in enumerate(row) if i not in ids)])
 a=fmpq_mat(A).solve(fmpq_mat(b))
 for i,j in enumerate(ids):c[j]=a[i,0]
 return c
def check(n,c):
 for mode in ['s']+(['u'] if n>=5 else []):
    p=sum(x*y for x,y in zip(c,select(n,mode)))
    r=residue(n,mode,p)
    if mode=='s':
        d=gram(n)
        assert r[-1]==d[-1]
    else:
        assert not any(r[1::2]) and not any(r[2*n:])
        d=[0]*len(r)
    for j,(x,y) in enumerate(zip(r,d)):
        if x<y: raise ValueError((mode,n,j,float((x-y)/max(abs(x),abs(y)))))
    print(n,mode,len(r),sum(x>y for x,y in zip(r,d)),flush=True)
if __name__=='__main__':
 c=solution()
 print(c)
 for n in range(1,int(argv[1])+1):check(n,c)
