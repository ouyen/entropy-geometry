"""Read a second published set of matrices, never evaluate notebook code."""
import ast,re,hashlib,tarfile,sys
from selection import load,table,all_s,QQ
with tarfile.open(sys.argv[2]) as f:data=f.extractfile('revSubmissionfile.nb').read()
assert hashlib.sha256(data).hexdigest()=='6de8bf89200e1eec404a449004d216230965378f3584dbc7de5d413e879bcb6f'
s=data.decode()
def box(it):
    a=next(it)
    if a.startswith('"'):return a[1:-1]
    if a=='RowBox':
        assert next(it)=='[' and next(it)=='{'
        r=box(it)
        while next(it)==',':r+=box(it)
        assert next(it)==']'
        return r
    assert a in ['FractionBox','SuperscriptBox'],a
    assert next(it)=='['
    x=box(it)
    assert next(it)==','
    y=box(it)
    assert next(it)==']'
    return '(('+x+')'+('/' if a=='FractionBox' else '**')+'('+y+'))'
X=table(all_s)
def conv(z):
    if isinstance(z,ast.Constant):return QQ(z.value)
    if isinstance(z,ast.List):return list(map(conv,z.elts))
    if isinstance(z,ast.UnaryOp) and isinstance(z.op,ast.USub):return -conv(z.operand)
    if isinstance(z,ast.Name):return X[int(z.id[1])-1,int(z.id[2])-1]
    assert isinstance(z,ast.BinOp),ast.dump(z)[:180]
    x,y=conv(z.left),conv(z.right)
    if isinstance(z.op,ast.Mult):return x*y
    if isinstance(z.op,ast.Div):return x/y
    if isinstance(z.op,ast.Add):return x+y
    if isinstance(z.op,ast.Sub):return x-y
    if isinstance(z.op,ast.Pow):return x**int(y)
    raise ValueError
for n,A in zip([3,5,7],load(sys.argv[1])):
    start=s.index('RowBox[{"{"',s.index('RowBox[{"M'+str(n)+'", " ", ":="'))
    r=box(iter(re.findall(r'"[^"]*"|\w+|[^\s]',s[start:])))
    r=re.sub(r's\[(\d),(\d)\]',r's\1\2',r).replace(' ','*').replace('{','[').replace('}',']')
    r=re.sub(r'([,[])[*]',r'\1',r)
    B=conv(ast.parse(r,mode='eval').body)
    print(n,[len(x-y) for x,y in zip(A,sum(B,[]))])
    assert A==tuple(sum(B,[]))
