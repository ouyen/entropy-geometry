"""Independent check of linearized Kerr subtraction via nonlinear frequency matching."""
import project as p
import numpy as np
from scipy.optimize import root
for x in (.67,.68,.69):
 for branch in ('plus','minus'):
    def residual(alpha):
        vectors=[p.base(n,x)+alpha*p.shift(n,x,branch) for n in (0,1)]
        def kerr(n,z):
            return np.exp(-z[0])*p.base(n,x+z[1])
        result=root(lambda z:kerr(0,z)-vectors[0],np.zeros(2))
        assert np.linalg.norm(result.fun)<1.e-11
        return np.log(vectors[1]/kerr(1,result.x))
    h=1.e-7
    test=(residual(h)-residual(-h))/(2*h)
    analytical=p.predict(x,branch)[:2]
    print(x,branch,test,analytical)
    assert np.allclose(test,analytical,rtol=1.e-5)
