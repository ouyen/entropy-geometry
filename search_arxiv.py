from urllib.parse import quote
import subprocess,sys,xml.etree.ElementTree as E,concurrent.futures
def look(t):
 q=' AND '.join('all:"'+x+'"' for x in t.split('/'))
 data=subprocess.check_output(['curl','-Ls','--max-time','15','https://export.arxiv.org/api/query?search_query='+quote(q)+'&max_results=12'])
 try:
  r=E.fromstring(data);print(t,r.findtext('{*}totalResults'),[(a.findtext('{*}id').split('/')[-1],' '.join(a.findtext('{*}title').split())[:90]) for a in r.findall('{*}entry')])
 except:print(data[:70])
with concurrent.futures.ThreadPoolExecutor(3) as e:list(e.map(look,sys.argv[1:]))
