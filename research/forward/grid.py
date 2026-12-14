import project as P
import numpy as np
def grid(n,x,p):
 y=np.zeros(2)
 for i in (1,2):
    row=np.loadtxt(P.folder/f'quartic_{i}_domega_{p}_l2_m2_n{n}.txt')[round(x*100)]
    assert abs(row[0]-x)<1e-10
    y+=row[1:3]
 return y
model=P.shift
for x in (.67,.68,.69):
 for p in ('plus','minus'):
    P.shift=model
    fits=P.predict(x,p)
    P.shift=grid
    raw=P.predict(x,p)
    print(x,p,'fits',fits[:2],'grid',raw[:2])
    assert np.all(fits[:2]*raw[:2]>0)
