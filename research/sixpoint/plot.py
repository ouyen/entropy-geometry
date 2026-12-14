"""Physical ray diagnostic, no collider data. Use 1/R across reflected zeros."""
import matplotlib.pyplot as plt
from scipy.special import rgamma,gamma
import numpy as np
def R(v,h):
    return gamma(1-v/h)*gamma((1-v)/h)*rgamma(1+v/h)*rgamma((1+v)/h)
fig,axs=plt.subplots(1,2,figsize=(7.5,2.6),layout='constrained',sharey=True)
for H,ax in zip([2,3],axs):
    b=np.linspace(1.82,2.18,360)
    w=b/6
    A=(2-b)*R(b,H)*R(-.24*b,H)*R(-.76*b,H)
    C=(2-b)*(R(3*w,H)/R(w,H)**3+R(6*w,H)*R(w,H)**3*R(-3*w,H)*R(-2*w,H)**3)/2
    print(H,A[179],C[179])
    ax.axhline(0,color='#7b8994',lw=.7)
    ax.axvline(2,color='#7b8994',lw=.7,ls=':')
    for v,color,label in [(A,'#076d72','4-point'),(C,'#b64924','5-point')]:
        ax.plot(b,v,lw=2,label=label,color=color)
        ax.plot(2,np.mean(v[179:181]),'o',color=color,ms=5)
    ax.set(title=f'H = {H}',xlabel=r'$b$',xlim=(1.82,2.18))
    ax.spines[['top','right']].set_visible(False)
axs[0].set_ylabel(r'$(2-b)$ times form factor')
axs[0].legend(frameon=False,fontsize=9,loc='lower left',ncol=2)
fig.savefig('signal.pdf')
