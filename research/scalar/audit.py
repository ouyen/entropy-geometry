"""Verify printed coefficients, inequalities and coverage of saved certificates."""
from check import *
from pathlib import Path
import sympy as s
from flint import fmpq_mat
c=solution()
doc=Path("paper.tex").read_text()
rows=doc.split(r"\begin{verbatim}")[1].split(r"\end{verbatim}")[0]
assert [int(i) for i in rows.split()]==[v*1000 for v in c[1:]]
P=[sum(a*b for a,b in zip(c,select(i,'s'))) for i in range(9)]
M=fmpq_mat([[i**k for k in range(9)] for i in range(9)]).solve(fmpq_mat([[p[k] for k in range(9)] for p in P]))
assert M==M.transpose()
assert residue(0,"s",P[0])==proj((t-2)**2-2,2,-4)
D=Poly(M.tolist()[7])+7*Poly(M.tolist()[8])-Q(9,4)*t*(t-1)*(t+1)**5
assert (1000*D(t+1)).coeffs()==[54563,492157,1123268,1116926,556189,139303,14366]
for n in range(5,20):
 p=sum(a*b for a,b in zip(c,select(n,'u')))
 assert p.degree()==12 and 1000*p[12]==1125*(n-4)**2+4759*(n-4)-249
b,x=s.symbols('b x')
l=b**2-1
E=243*(l+2)*(5-4*b)**2-2*(3*l-10)*(20*l-81)
assert s.expand(E.subs(b,s.Rational(7,12)-x)*864)==864*(3768*x**4+928*x**3+1772*x**2)+48*66845*x+51199
logs=Path("results.txt").read_text().splitlines()
assert logs[0]==str(c)
assert [line.split()[:2] for line in logs[1:]]==[[str(n),m] for n in range(1,201) for m in (['s'] if n<5 else ['s','u'])]
assert [int(line.split()[0]) for line in Path("transition.txt").read_text().splitlines()]==list(range(2,201))
print("Printed table, scalar polynomials, exclusion identity and saved level coverage verified.")
