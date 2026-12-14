from urllib.request import urlopen
from urllib.parse import urlencode
from concurrent.futures import ThreadPoolExecutor
import json
def get(q):
 try:
    u='https://inspirehep.net/api/literature?'+urlencode({'q':q,'size':80,'fields':'titles,arxiv_eprints'})
    a=json.load(urlopen(u,timeout=12))['hits']
    return [q,a['total']]+[i['metadata'].get('arxiv_eprints',[{}])[0].get('value','')+' '+i['metadata']['titles'][0]['title'] for i in a['hits']]
 except Exception as e:return [q,str(e)]
with ThreadPoolExecutor(4) as pool:
 for r in pool.map(get,['refersto:recid:2795361','find title amplitude and abstract "odd zeta"','find title amplitude and abstract "Schur Q"','title "string amplitudes" and (abstract Selberg or abstract "special kinematics")','title "graviton" and abstract "multiple zeta"']): print(*r,sep='\n')
