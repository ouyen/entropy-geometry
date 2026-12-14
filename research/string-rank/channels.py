"""Independent hypergeometric vs Selberg channels. x=s12=s13, y=s24=s34, b=s23."""
from klt import m,row
m.mp.dps=42
def sel(x,y,g):
    G=m.gamma
    return G(x)*G(1+y)*G(x+g)*G(1+y+g)*G(1+2*g)/(G(x+1+y+g)*G(x+1+y+2*g)*G(1+g))
def channels(x,y,b):
    g=(b-1)/2
    return x*(x+b/2)*sel(x,y,b/2), b*x*(x+g)/(x+y+1+2*g)*sel(x,y,g)
if __name__=='__main__':
    for args in [('0.13','0.27','0.4'),('-0.09','-0.057','0.2'),('-0.11','-0.08','0.26'),('0.1','0.2','1.2')]:
        x,y,b=map(m.mpf,args)
        A,B=row(x,b,y,2*x+b,2*y+b)
        C,D=channels(x,y,b)
        err=max(abs(A+B-C),abs(A-B-D))
        print(args,*[m.nstr(z,17) for z in (C,D,err)],flush=True)
        assert err<1e-35
def closed(x,y,b,s):
    t=b/2
    def R(v): return m.gamma(1+v)/m.gamma(1-v)
    def H(v): return R(v) if s==1 else R(2*v)/R(v)
    return R(x)*R(y)*R(b)/R(x+y+b)*H(x+t)*H(y+t)/(H(x+y+t)*H(t))
if __name__=='__main__':
    for args in [('-0.09','-0.057','0.2'),('-0.11','-0.08','0.26')]:
        x,y,b=map(m.mpf,args)
        def hyper(x,y,b,s):
            A,B=row(x,b,y,2*x+b,2*y+b)
            return A+s*B
        for s in [1,-1]:
            kernel=lambda f:f(x)*(f(x)+s*f(x+b))
            got=hyper(x,y,b,s)*hyper(x,-x-y-b,b,s)*kernel(lambda v:m.sinpi(v)/m.pi)/kernel(lambda v:v)
            pred=closed(x,y,b,s)
            print('closed',args,s,m.nstr(pred,20),m.nstr(abs(got-pred),5),flush=True)
            assert abs(got-pred)<1e-35
