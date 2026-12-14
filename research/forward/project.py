from pathlib import Path
import json,math,csv
import numpy as np
import qnm
import mpmath as mp
folder=Path('data')
gw=json.loads((folder/'GW150914.json').read_text())['events']['GW150914-v3']
events={'GW150914':(gw['final_mass_source'],gw['final_mass_source']*(1+gw['redshift']),gw['parameters']['gwtc1_pe_GW150914']['a_final']),'GW250114':(62.7,68.1,.68)}
modes=[qnm.modes_cache(s=-2,l=2,m=2,n=n) for n in [0,1]]
def arr(c):return np.array([c.real,c.imag])
def base(n,x):return arr(modes[n](a=x)[0])
def shift(n,x,p):
 y=0j
 for i in (1,2):
    rows=np.loadtxt(folder/f'quartic_{i}_{p}_l2_m2_n{n}.txt')
    y+=sum(complex(r,j)*x**int(k) for k,r,j in rows)
 return arr(y)
def predict(x,p,h=1e-4):
 w=[base(n,x) for n in (0,1)]
 jac=[np.column_stack((-w[n],(base(n,x+h)-base(n,x-h))/(2*h))) for n in [0,1]]
 d=[shift(n,x,p) for n in (0,1)]
 fit=np.linalg.solve(jac[0],d[0])
 remain=(d[1]-jac[1]@fit)/w[1]
 assert np.allclose(jac[0]@fit,d[0])
 return np.r_[remain,fit,d[0],d[1],w[0],w[1]]
with open('prediction.csv','w') as file:
 out=csv.writer(file)
 out.writerow('event chi branch dlogf221_per_alpha dloggamma221_per_alpha dlogM_per_alpha dchi_per_alpha re_d0 im_d0 re_d1 im_d1 re_w0 im_w0 re_w1 im_w1 f220_Hz f221_Hz delta_f220_fixed_Hz delta_f221_refit_Hz alpha'.split())
 for e,(m,md,x0) in events.items():
    for x in [x0-.01,x0,x0+.01]:
        for p in ('plus','minus'):
            y=predict(x,p)
            assert np.allclose(y,predict(x,p,5e-5),rtol=2e-5,atol=1e-7)
            hz=1/(2*math.pi*md*4.925490947e-6)
            alpha=(20/(m*1.476625038))**6
            out.writerow([e,x,p,*y,y[8]*hz,y[10]*hz,y[4]*hz*alpha,y[0]*y[10]*hz*alpha,alpha])
            if x==x0:print(e,p,y,'alpha',alpha,'Hz',y[4]*hz*alpha,y[0]*y[10]*hz*alpha)
