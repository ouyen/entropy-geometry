"""CMS Open Data exploratory kinematics only. python cms.py /path/to/downloads"""
import numpy as np, awkward as ak, uproot, sys,json,zlib,gzip,itertools
from pathlib import Path
base=Path(sys.argv[1])
def check(name,adler):
    path=base/name
    with path.open('rb') as f:
        a=1
        while chunk:=f.read(2**20):a=zlib.adler32(chunk,a)
    assert a==int(adler,16),(name,hex(a))
    return path
gold=json.loads(check('cert.json','8690115c').read_text())
flags=['HLT_PFHT900']+['Flag_'+s for s in 'goodVertices globalSuperTightHalo2016Filter HBHENoiseFilter HBHENoiseIsoFilter EcalDeadCellTriggerPrimitiveFilter BadPFMuonFilter eeBadScFilter'.split()]
def boost(p,b,g):
    bp=(b*p[...,1:]).sum(-1,keepdims=True)
    return np.concatenate([g*(p[...,:1]-bp),p[...,1:]+(g*g/(1+g)*bp-g*p[...,:1])*b],axis=-1)
def unit(x):return x/np.linalg.norm(x,axis=-1,keepdims=True)
def invariants(pt,eta,phi):
    v=np.stack([np.cosh(eta),np.cos(phi),np.sin(phi),np.sinh(eta)],axis=-1)*pt[...,None]
    P=v.sum(1,keepdims=True)
    b=P[...,1:]/P[...,:1]
    g=(1-(b*b).sum(2,keepdims=True))**(-.5)
    w=boost(v,b,g)*g/P[...,:1]
    beams=boost(np.array([[[1.,0,0,1],[1.,0,0,-1]]]),b,g)
    n=unit(unit(beams[:,0,1:])-unit(beams[:,1,1:]))
    i=np.ones_like(n[:,:1])
    p=np.concatenate([-.5*np.stack([np.c_[i,n],np.c_[i,-n]],axis=1),w],axis=1)
    assert np.allclose(p.sum(1),0,atol=1e-10)
    s=2*(p*[1,-1,-1,-1])@p.transpose(0,2,1)
    assert np.allclose(s[:,0,1],1) and np.allclose(s.sum(1),0)
    return s
def poly(s):
    T=H=0
    for t in itertools.permutations(range(5)):
        a,b,c,d,_=t
        f=(-1)**sum(i>j for i,j in itertools.combinations(t,2))*s[:,a,b]*s[:,b,c]*s[:,c,d]
        T=T+f
        H=H+f*s[:,a,b]**2
    return T,3/32*(s*s).sum((1,2))*T+1.25*H
def select(path):
    counts=np.zeros(4,dtype=int)
    for A in uproot.open(path)['Events'].iterate(flags+'run luminosityBlock event Jet_pt Jet_eta Jet_phi Jet_jetId'.split(),step_size=20000):
        r,l=map(ak.to_numpy,[A.run,A.luminosityBlock])
        good=np.zeros(len(r),bool)
        for run in np.unique(r):
            m=r==run
            for lo,hi in gold.get(str(run),[]):good[m]|=(l[m]>=lo)&(l[m]<=hi)
        counts[:2]+=[len(r),good.sum()]
        for key in flags:good &= ak.to_numpy(A[key])
        A=A[good]
        counts[2]+=len(A)
        jets=ak.zip(dict(pt=A.Jet_pt,eta=A.Jet_eta,phi=A.Jet_phi))
        jets=jets[((A.Jet_jetId&2)!=0)&(abs(jets.eta)<2.4)&(jets.pt>30)]
        jets=jets[ak.argsort(jets.pt,ascending=False)]
        mask=ak.num(jets)>=3
        A=A[mask]
        jets=jets[mask]
        pt,eta,phi=[ak.to_numpy(v[:,:3]).astype(float) for v in (jets.pt,jets.eta,jets.phi)]
        ht=pt.sum(1)
        keep=(pt[:,2]>100)&(ht>1100)&(np.diff(pt,axis=1)<0).all(1)&(abs((pt*np.exp(1j*phi)).sum(1))<.1*ht)&(ak.to_numpy(ak.fill_none(ak.firsts(jets.pt[:,3:]),0))<.1*ht)
        counts[3]+=keep.sum()
        A=A[keep]
        s=invariants(pt[keep],eta[keep],phi[keep])
        T,U=poly(s)
        assert np.allclose(poly(invariants(pt[keep],-eta[keep],-phi[keep]))[0],-T,atol=1e-12)
        for row in zip(A.run,A.luminosityBlock,A.event,*[s[:,i,(i+1)%5] for i in range(5)],T,U):yield row
    print(path.name,counts,flush=True)
rows={}
for f,a in [('G.root','5eb6a113'),('G260000.root','23de66b7'),('H70000.root','131251fa')]:
    data=list(select(check(f,a)))
    print(f,'positive',sum(t[-2]>0 for t in data),flush=True)
    for t in data:rows[t[:3]]=t
with gzip.GzipFile('events.csv.gz','wb',mtime=0) as out:
    out.write(b'run,lumi,event,a,b,c,d,e,T,U\n')
    for t in rows.values():out.write((','.join(map(str,t))+'\n').encode())
