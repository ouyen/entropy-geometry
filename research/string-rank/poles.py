from channels import m,closed
m.mp.dps=65
x,y=m.mpf('0.137'),m.mpf('0.283')
for N in range(1,13):
    for s in [1,-1]:
        pole=(N%2==1)==(s==1)
        def f(e):return closed(x,y,-N+e,s)
        e=m.mpf('1e-24')
        ratio=f(e)/f(2*e)
        assert abs(ratio-(2 if pole else 1))<m.mpf('1e-19')
        print(N,s,'pole' if pole else 'regular', m.nstr(ratio,10))
