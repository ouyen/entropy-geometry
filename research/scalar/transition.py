from exact import *
import sys
w=Q(3,4)
def divide(num,den):
 a,b=divmod(num,den)
 assert not b
 return a
def project(p,a,b):
 return proj(p,p.degree(),1,a,b)
def test(n):
 a=n*t;b=-n-a
 g=n*n*(mul(n-1,1,a)**2+Q(n,2*(1+n))*a*b*mul(n-2,2,a)*mul(n-2,1,a))/fac(n-1)**2
 g0=project(g,0,0);g4=project(g,0,8)
 def D(a):return mul(n-2,1,a)**2/fac(n-2)**2
 a=Q((n-1)**2,n)*t
 def com(b,c):
    return project(divide((n-1)**2*D(a)*(c*c+w*b*(b-2*c)),c*c),0,4)
 xp=com(a*(n-1),2-n-a)
 xm=com(-a*(n-1+a),Poly([n]))
 a=(n-1)*t;b=1-n-a
 base=D(a)/(4*n)
 def amp(r,s,u):
    return base*r*r-divide(base*r*s*u*(r-1),3*(1+s)*(1+u))
 y0=project(n*n*amp(n,a,b),2,2)
 y3=project(base,2,2)
 y4=project(4*(n-1)**2*amp(b,n,a),2,6)
 assert len(y0)==len(y3)==len(xp)==2*n-3 and len(y4)==len(g4)==2*n-1
 peak=[Q(0),Q(0)]
 for j in range(2,2*n+3):
    A=B=C=Q(0)
    if j<=2*n-2:
        if j%2:
            assert not y0[j-2] and not y3[j-2] and not g0[j]
        else:
            f0=Q((j+1)*(j+2),16*j*(j-1))
            A=w*y0[j-2]**2/(f0*g0[j]*xp[j-2])
            B=w*y3[j-2]**2/(f0*g0[j]*xm[j-2])
    if j>=4:
        f4=Q((j+4)*(j+3),(j-2)*(j-3))
        C=w*y4[j-4]**2/(f4*g4[j-4]*xm[j-2])
    assert 0<=A<1 and 0<=B+C<1,(n,j,A,B+C)
    if j==2*n-2:assert A==Q(2*(n+1)*(1+2*n)**2,3*(n+2)*(1+3*n*n))
    peak=[max(peak[0],A),max(peak[1],B+C)]
 assert C==Q(2*(3+2*n)**2,9*(n+1)*(n+2))
 print(n,*map(float,peak),flush=True)
if __name__=='__main__':
 for i in range(int(sys.argv[1]),int(sys.argv[2])+1):test(i)
