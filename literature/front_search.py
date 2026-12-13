import subprocess,xml.etree.ElementTree as E,urllib.parse as u,concurrent.futures
terms=['"arithmetic tensor geometry"','"odd zeta values" AND "OpenAI"','"Schanuel" AND "OpenAI"','"OpenAI" AND "string amplitudes"','"OpenAI" AND "Yang-Mills"','"cosmic Galois"','"modular graph functions"','"single-valued" AND "string amplitudes"','"black hole" AND "mock modular"','"periods" AND "Feynman integrals"','"elliptic multiple zeta"','"zeta values" AND "amplitudes"','"OpenAI" AND "Riemann hypothesis"']
def look(s):
 q=' AND '.join('all:'+x for x in s.split(' AND '))
 url='https://export.arxiv.org/api/query?search_query='+u.quote(q)+'&sortBy=submittedDate&sortOrder=descending&max_results=6'
 try:
  doc=E.fromstring(subprocess.check_output(['curl','--max-time','15','-Ls',url]));a=[(i.findtext('{*}id').split('/')[-1],i.findtext('{*}published')[:10],i.findtext('{*}author/{*}name'),' '.join(i.findtext('{*}title').split())) for i in doc.findall('{*}entry')]
  return s+' '+str(doc.findtext('{*}totalResults'))+' '+str(a)
 except:return s+' failed'
with concurrent.futures.ThreadPoolExecutor(3) as e:
 for line in e.map(look,terms):print(line,flush=True)
