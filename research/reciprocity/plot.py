import csv,math,matplotlib.pyplot as plt
from matplotlib.ticker import MultipleLocator
A=list(csv.DictReader(open('tails.csv')))
f,ax=plt.subplots(figsize=(6.25,2.6),layout='constrained')
for n,c in zip([4,5,6,8],['#b84421','#046d6b','#2e5797','#753e73']):
    L=[(int(a['J']),math.log10(float(a['weighted_coefficient']))) for a in A if int(a['N'])==n]
    ax.plot(*zip(*L),color=c,linewidth=1.8,label=f'N = {n}',marker='o',ms=3,markevery=5)
ax.legend(frameon=False,ncol=2,loc='lower left',fontsize=9)
ax.spines[['right','top']].set_visible(False)
ax.grid(axis='y',alpha=.2)
ax.set(xlabel='Even spin J',ylabel=r'$\log_{10}[a_J P_J(1+2/m)]$',xlim=(0,90))
plt.savefig('tails.pdf')
