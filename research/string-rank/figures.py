import numpy as np
from scipy.stats import binomtest
import matplotlib.pyplot as plt
from itertools import permutations,combinations
A=np.genfromtxt('events.csv.gz',delimiter=',',names=True)
a,b,c,d,e=[A[key] for key in 'abcde']
X=np.zeros((len(A),5,5))
for (i,j),x in zip([(0,1),(1,2),(2,3),(3,4),(4,0),(0,2),(1,3),(0,3),(1,4),(2,4)],[a,b,c,d,e,d-a-b,e-b-c,b-d-e,c-e-a,a-c-d]):
    X[:,i,j]=X[:,j,i]=x
T=H=0
for p in permutations(range(5)):
    i,j,k,l,_=p
    sign=round(np.linalg.det(np.eye(5)[list(p)]))
    term=sign*X[:,i,j]*X[:,j,k]*X[:,k,l]
    T+=term
    H+=term*X[:,i,j]**2
assert np.allclose(T,A['T'],atol=1e-10) and np.allclose(3/32*(X*X).sum((1,2))*T+1.25*H,A['U'],atol=1e-10)
assert np.all(np.linalg.det(X[:,:4,:4])<0)
n=len(T)
r=binomtest(int((T>0).sum()),n)
print(n,r,r.proportion_ci(), 'A',2*r.statistic-1,'small',sum(abs(T)<0.01))
plt.rcParams.update({'axes.spines.top':False,'axes.spines.right':False,'font.size':10,'axes.edgecolor':'#708393','text.color':'#162d41','axes.labelcolor':'#162d41'})
C='#00786c';D='#bb4925'
def make():
    f,ax=plt.subplots(figsize=(6.3,2.45),layout='constrained')
    ax.grid(axis='y',alpha=.2)
    return ax
ax=make()
w=np.linspace(-4,4,401)
for t in [-3,0,3]:ax.axvline(t,lw=.9,ls=':',color='grey')
ax.axhline(0,color='#637684',lw=.8)
ax.plot(w,w*(9-w*w),label=r'$T$',color=C,lw=2.1)
ax.plot(w,-w*(4*w**4-267*w*w+1514079)/8e5,label=r'$U/10^5$',color=D,lw=2.1)
ax.scatter([-3,0,3],[0]*3,color=C,zorder=10)
ax.set(xlabel=r'Beam asymmetry parameter $w$',ylabel='Alternating factors',xlim=(-4,4))
ax.legend(ncol=2,frameon=False,loc='upper center')
plt.savefig('nodes.pdf')
ax=make()
edges=np.arange(0,7.51,.5)
for sign,offset,color in [(1,-.045,C),(-1,.045,D)]:
    y=np.histogram(sign*T,edges)[0]
    ax.errorbar(edges[:-1]+.25+offset,y,np.sqrt(y),fmt='o' if sign==1 else 's',ms=4,lw=1,color=color,label=r'$T>0$' if sign==1 else r'$T<0$')
ax.legend(frameon=False)
ax.set(xlabel=r'$|T|$ with $s_{12}=1$',ylabel='Events per 0.5',ylim=(0,None))
plt.savefig('jets.pdf')
