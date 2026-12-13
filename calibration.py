"""Sensitivity analysis with calibration point estimates, not a certification of the device."""
import math,json,csv
from analyze import write
out=[]
for r in csv.DictReader(open('results.csv')):
 d=json.load(open(r['run']+'.json'))
 n=int(r['n']);a=int(r['ABCD'].split()[0]);p=next(x['physical_qubits'] for x in d['results'] if x['n_qubits']==n)
 props={i['number']:i for i in d['calibration']['qubit_properties']}
 ids=[p[a],p[-1-a]]
 eta=max(abs(props[i]['prob_meas0_prep1']-props[i]['prob_meas1_prep0'])for i in ids)
 val=float(r['I3_lo'])-2*math.log2(1+eta)
 print(r['run'],n,ids,eta,round(val,6))
 out.append(dict(run=r['run'],n=n,candidate_center_ids=str(ids),eta=eta,I3_sensitivity=val))
write('calibration.csv',out)
