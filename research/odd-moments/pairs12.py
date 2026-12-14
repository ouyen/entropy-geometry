"""Single exact determinant for the three-triple base case."""
from itertools import islice
def pair(Y):
    if not Y:
        yield ()
        return
    for i in range(1,len(Y)):
        for rest in pair(Y[1:i]+Y[i+1:]):
            yield (-Y[0]-Y[i],)+rest
Y=(1,2,3,4,5,-15)
cols=[(i,j) for j in range(4) for i in range((9-3*j)//2+1)]
M=[[(x*y+x*z+y*z)**i*(x*y*z)**j%101 for i,j in cols]
   for x,y,z in islice(pair(Y),12)]
det=1
pivots=[]
for i in range(12):
    k=next(k for k in range(i,12) if M[k][i])
    if k!=i:
        det=-det
        M[i],M[k]=M[k],M[i]
    pivot=M[i][i]
    pivots.append((i,k,pivot))
    det=det*pivot%101
    for k in range(i+1,12):
        ratio=M[k][i]*pow(pivot,-1,101)%101
        M[k]=[(a-ratio*b)%101 for a,b in zip(M[k],M[i])]
print('pivots',pivots)
print('det mod 101',det)
assert det==35
