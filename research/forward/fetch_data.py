"""Fetch the published data tables from their original sources and verify each digest."""
from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen
from concurrent.futures import ThreadPoolExecutor
base='https://raw.githubusercontent.com/pacmn91/BeyondKerrQNM/0afe6281bec6a6224bfd55fe4600d5966c6a7135/'
def fetch(line):
    want,path=line.split()
    target=Path(path)
    if target.exists() and sha256(target.read_bytes()).hexdigest()==want:return
    if target.name=='GW150914.json':
        url='https://gwosc.org/eventapi/json/GWTC-1-confident/GW150914/v3/'
    else:
        url=base+('QNM_shifts/' if '_domega_' in path else 'Fits/')+target.name
    with urlopen(url,timeout=45) as source:
        data=source.read()
    if sha256(data).hexdigest()!=want: raise ValueError('Unexpected content at '+url)
    target.write_bytes(data)
    print('verified',path)
if __name__=='__main__':
    Path('data').mkdir(exist_ok=True)
    with ThreadPoolExecutor(4) as pool:
        list(pool.map(fetch,Path('checksums').read_text().splitlines()))
