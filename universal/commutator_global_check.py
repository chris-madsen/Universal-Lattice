"""Global consistent assignment checks for the local commutator audit."""
import json, itertools as it
from pathlib import Path
from fractions import Fraction as F
import numpy as np
import sympy as s
from collections import Counter
P=Path(__file__).parent

def run(source,results):
    out={}; combos=np.array(list(it.combinations(range(24),8)),dtype=np.int8)
    for label,z in results.items():
        names=list(z['runes']); ds=source[label]['directions']; roots=source['root_lines_scaled_by_2']; ids={tuple(v):i for i,v in enumerate(roots)}
        assignments=[]
        for choice in it.product(*([ids[tuple(v)] for v in d['roots']] for d in ds)):
            mp=dict(zip((d['angle'] for d in ds),choice)); selected=[next(v for v in z['runes'][n] if v['root_ids']==[mp[d] for d in source[label]['runes'][n]['directions']]) for n in names]
            energy=[F(v['comm_energy']) for v in selected]; pairs=[sum(v['local_hist']) for v in selected]; arms=[sum(v['arm_hist']) for v in selected]
            es=[sum(energy[i:i+8]) for i in (0,8,16)]; ps=[sum(pairs[i:i+8]) for i in (0,8,16)]; norm=[e/p for e,p in zip(es,ps)]
            ei=np.array([int(e*8) for e in energy]); counts=np.array(pairs); se=ei[combos].sum(1); sc=counts[combos].sum(1)
            # one-sided exact permutation: preassigned third group vs uniform eight of the fixed 24.
            p_raw=F(int((se>=ei[16:].sum()).sum()),len(combos)); p_norm=F(int(((se*counts[16:].sum()>=ei[16:].sum()*sc)&(sc>0)).sum()),len(combos))
            D=[s.Matrix([[s.Rational(x) for x in row] for row in v['D']]) for v in selected]
            cedges=[(names[i],names[j]) for i,j in it.combinations(range(24),2) if D[i]*D[j]==D[j]*D[i]]
            groups=[sum(1 for i,j in it.combinations(range(k,k+8),2) if (names[i],names[j]) in cedges) for k in (0,8,16)]
            full=[names[i] for i,v in enumerate(selected) if v['algebra_dim']==16]
            assignments.append(dict(root_ids=list(choice),energy=list(map(str,es)),pairs=ps,energy_per_pair=list(map(str,norm)),p_third_raw=str(p_raw),p_third_normalized=str(p_norm),commuting_rune_pairs=len(cedges),commuting_within_aett=groups,full_algebra=full,commuting_pairs=cedges))
        out[label]=assignments
    return out
if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root-relations',type=Path,required=True);p.add_argument('--commutators',type=Path,required=True);p.add_argument('--out',type=Path,default=Path('commutator_global_check.json'));a=p.parse_args();d=run(json.loads(a.root_relations.read_text()),json.loads(a.commutators.read_text()));a.out.write_text(json.dumps(d,indent=2)+'\n')
    for k,vs in d.items():
        print(k)
        for v in vs: print({k:x for k,x in v.items() if k!='commuting_pairs'},float(F(v['p_third_raw'])),float(F(v['p_third_normalized'])))
