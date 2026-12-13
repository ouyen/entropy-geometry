import csv
t=list(csv.DictReader(open('triples.csv')))
for n in [8,12,14,15,16]:
 s=[set(tuple(sorted(r['ABCD'].split()[:3]))for r in t if 'miami' in r['run'] and r['run'].endswith(k) and int(r['n'])==n and float(r['I3_lo'])>0)for k in ['164826','170133']]
 print('size',n,'shared positive triples',len(s[0]&s[1]))
