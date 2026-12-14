"""Exact algebra for five-graviton MHV projections. No numerical fitting."""
import sympy as S
from sympy.polys.rings import ring
from sympy.polys.domains import QQ
from sympy.parsing.mathematica import parse_mathematica
from itertools import combinations, permutations
from math import prod
from pathlib import Path
import hashlib,tarfile,sys,re
hashes={3:'cea52b26ef317e1693ced10837355e57d5acf0e9375bff58d01d5d521323249c',
5:'67e790a9dc4437a97f67791d9d62b69c1bf97545730d85d25e3d3cd92a3065b9',
7:'5475fec853bbda697fcdac718f64476e927cdc4b1110bba5210c4aad1d57ddde'}
def load(file):
    with tarfile.open(file) as archive:
        for n,h in hashes.items():
            data=archive.extractfile('M'+str(n)).read()
            if hashlib.sha256(data).hexdigest()!=h:raise ValueError('Unexpected source file M'+str(n))
            text=data.decode()
            assert re.fullmatch(r'[s1-5,0-9*/^{}()+\s-]+',text)
            mat=parse_mathematica('{'+','.join(text.splitlines())+'}')
            yield tuple(R.from_expr(el) for row in mat for el in row)
R,a,b,c,d,e=ring('s1,s2,s3,s4,s5',QQ)
u=d-a-b;v=e-b-c;h=b-d-e;j=c-e-a;k=a-c-d
all_s=[a,b,c,d,e,u,v,h,j,k]
E=prod(all_s[:7]);D=E*h*j*k
tau=sum(x*x for x in all_s)
p=a*c*(d*(c-e)*(-b+d+e)+a*(-c*(d+e)+e*(-b+d+e)))
q=-a*c*u*v*(d+e)
z=-u*v*(a*d*(b+c)+a*c*e+b*e*(c+d))
sigma=(p,q,q,z);K=(q,z,-p,-q)
def mul(A,B):
    return tuple(sum(A[2*i+n]*B[2*n+j] for n in range(2)) for i in range(2) for j in range(2))
def scale(x,A):return tuple(x*t for t in A)
def comm(A,B):return tuple(t-s for t,s in zip(mul(A,B),mul(B,A)))
def table(L):
    x={}
    for (i,j),s in zip([(0,1),(1,2),(2,3),(3,4),(4,0),(0,2),(1,3),(0,3),(1,4),(2,4)],L):
        x[i,j]=x[j,i]=s
    return x
def alt(powers):
    X=table(all_s)
    return sum((-1)**sum(t[i]>t[j] for i,j in combinations(range(5),2))*
               prod(X[t[i],t[i+1]]**n for i,n in enumerate(powers)) for t in permutations(range(5)))
def project(M):
    # R=-<12><34>/(<13><24>); uv R^2=(bh-ac-uv)R-ac
    return u*v*M[2]+a*c*M[1],u*v*(M[3]-M[0])-(b*h-a*c-u*v)*M[1]
def spinor(M,weight=3):
    U,L,N,X,Y=ring('l,n,x,y',QQ)
    # all independent rational spinors in an open little-group chart, [34]=1
    ang=[(1,0),(0,1),(1,1),(1,L),(1,N)]
    sq=[(-1-X,-1-Y),(-1-N*X,-L-N*Y),(1,0),(0,1),(X,Y)]
    def br(W,i,j):return W[i][0]*W[j][1]-W[j][0]*W[i][1]
    vals=[br(ang,i,(i+1)%5)*br(sq,i,(i+1)%5) for i in range(5)]
    def put(poly):return sum(t*prod(x**n for x,n in zip(vals,exp))for exp,t in poly.items())
    # v_PT=(B,A)/AB with A, B the cyclic denominator products
    def den(ids):return prod(br(ang,i,j)for i,j in zip(ids,ids[1:]+ids[:1]))
    A=den([0,1,2,3,4]);B=den([0,2,1,3,4])
    delta=prod(br(sq,i,j) for i,j in combinations(range(5),2))
    l,m,n,o=map(put,M)
    assert put(E)*(n*B**2+(o-l)*A*B-m*A**2)==A**2*B**2*delta*(3 if weight==3 else put(tau)*QQ(5,4))
def evalat(poly,t):
    return sum(c*prod(x**n for x,n in zip(t,exp)) for exp,c in poly.items())
def run(file):
    A,B,C=load(file)
    assert p*z-q*q==-D
    assert mul(K,K)==(D,0,0,D)
    for mat in A,B,C:
        H=mul(sigma,mat)
        assert H[1]==H[2]
    T=alt([1,1,1])
    for X in [B,C]:
        L=comm(A,X)
        factor=(4*L[0]).exquo(q)
        assert scale(4,L)==scale(factor,K)
        if X==B: assert factor==T
        else:
            U=factor
            H=alt([3,1,1])
            Y=tau*T
            coef=S.Matrix([[Y.get(g,0),H.get(g,0)] for g in set(H)|set(Y)|set(U)]).gauss_jordan_solve(S.Matrix([U.get(g,0) for g in set(H)|set(Y)|set(U)]))[0]
            print('U coefficients: tau2*T and Alt(311)',coef)
            assert U==Y*QQ.convert(coef[0])+H*QQ.convert(coef[1])
    spinor(A)
    spinor(B,5)
    assert p.gcd(q).gcd(z)==1
    assert scale(12,project(B))==scale(5*tau,project(A))
    print('All exact polynomial checks passed')
    pt=[26,-9,3,8,-10]
    tr=lambda P:evalat(P,pt)
    gram=S.Matrix(4,4,lambda i,j:0 if i==j else tr(table(all_s)[i,j]))
    print('Gram det, T, dT/de, U, tau2:',gram.det(),tr(T),tr(T.diff(e)),tr(U),tr(tau))
    print('weight 13 factor / Delta',tr(U)*QQ(3,2))
    assert tr(T)==0 and tr(U)!=0 and tr(T.diff(e))!=0 and gram.det()<0 and tr(D)!=0
if __name__=='__main__':run(sys.argv[1])
