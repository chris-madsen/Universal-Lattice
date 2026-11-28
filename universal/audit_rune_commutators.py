"""Exact local commutator audit. Uses the reviewed atlas and root-relation JSON.
Run: python audit_rune_commutators.py --root-relations audit_rune_root_relations.json
The lifts are angular assignments, not physical incidences. All planar crossings
are treated as vertices. Local pairs are unordered distinct incident directions;
straight-through duplicates are removed. A second arm-count model is reported.
"""
import argparse, json, math
from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path
import sympy as s
import networkx as nx
import rune_calculus_review as r

I=s.eye(4)
def mkey(m): return tuple(str(x) for x in m)
def encode(m): return [[str(x) for x in row] for row in m.tolist()]
def angle(e):
    a,b=e
    return math.degrees(math.atan2(float(b[1]-a[1]),float(b[0]-a[0])))%180

def geometry(strokes):
    es=r.atoms(strokes); pts={p for e in es for p in e}
    pts|={p for e,f in combinations(es,2) if (p:=r.intersection(e,f)) is not None}
    arms=defaultdict(list)
    for e in es:
        for p,q in r.split(e,pts):
            a=angle((p,q));arms[p].append(a);arms[q].append(a)
    return arms

def audit(source):
    roots=[s.Matrix(v) for v in source['root_lines_scaled_by_2']]
    ids={tuple(v):i for i,v in enumerate(source['root_lines_scaled_by_2'])}
    Q=[v*v.T/v.dot(v) for v in roots]
    C={(i,j):Q[i]*Q[j]-Q[j]*Q[i] for i,j in combinations(range(24),2)}
    A={(i,j):Q[i]*Q[j]+Q[j]*Q[i] for i,j in C}
    w={ij:s.trace(Q[ij[0]]*Q[ij[1]]) for ij in C}
    m={ij:{s.S.Zero:2,s.Rational(1,4):3,s.Rational(1,2):4}[v] for ij,v in w.items()}
    for ij,v in w.items():
        assert s.trace(C[ij].T*C[ij])==2*v*(1-v)
        assert s.trace(A[ij].T*A[ij])==2*v*(1+v)
    assert Counter(m.values())=={2:108,3:96,4:72}
    out={}
    for label in ('baseline','algebraic'):
        z=source[label]; dirs={d['angle']:[ids[tuple(v)] for v in d['roots']] for d in z['directions']}; records={}
        for aett in r.AETTS:
            for name,strokes in aett.items():
                ds=tuple(z['runes'][name]['directions']);arms=geometry(strokes)
                def lookup(a):
                    d=min(ds,key=lambda d:abs(a-d));assert abs(a-d)<1e-8;return d
                local=[sorted(lookup(a) for a in v) for v in arms.values()]
                lifts=[]
                for choice in product(*(dirs[d] for d in ds)):
                    mp=dict(zip(ds,choice)); chosen=sorted(set(choice)); pairs=list(combinations(chosen,2))
                    junctions=[sorted({mp[d] for d in v}) for v in local]
                    local_pairs=Counter(ij for v in junctions for ij in combinations(v,2))
                    arm_pairs=Counter(tuple(sorted((mp[a],mp[b]))) for v in local for a,b in combinations(v,2) if mp[a]!=mp[b])
                    def hist(ps):
                        h=Counter()
                        for ij in ps:h[m[ij]]+=ps[ij] if isinstance(ps,Counter) else 1
                        return [h[k] for k in (2,3,4)]
                    def total(ps,func):return sum((func(ij)*n for ij,n in ps.items()),s.zeros(4))
                    D=sum((Q[i] for i in chosen),s.zeros(4)); J=total(local_pairs,lambda ij:A[ij]); K=total(local_pairs,lambda ij:-C[ij]**2)
                    G=nx.Graph();G.add_nodes_from(chosen);G.add_edges_from(ij for ij in pairs if w[ij])
                    dims=sorted(s.Matrix.hstack(*(roots[i] for i in comp)).rank() for comp in nx.connected_components(G))
                    # Product chains of rank-one projectors span all outer products within each connected component.
                    energy=s.trace(K); energy_a=s.trace(total(local_pairs,lambda ij:A[ij].T*A[ij]))
                    assert energy==sum(n*2*w[ij]*(1-w[ij]) for ij,n in local_pairs.items())
                    lifts.append(dict(root_ids=list(choice),global_hist=hist(pairs),local_hist=hist(local_pairs),arm_hist=hist(arm_pairs),component_dims=dims,algebra_dim=sum(d*d for d in dims),skew_dim=sum(d*(d-1)//2 for d in dims),comm_energy=str(energy),anti_energy=str(energy_a),D=encode(D),J=encode(J),K=encode(K),D_poly=str(D.charpoly().as_expr()),J_poly=str(J.charpoly().as_expr()),K_poly=str(K.charpoly().as_expr()),joint_signature=[*hist(local_pairs),*hist(arm_pairs),len(chosen),*dims]))
                records[name]=lifts
        def summarize(fields):
            signatures={n:{tuple(str(v[f]) for f in fields) for v in vs} for n,vs in records.items()}
            overlaps=[(n,t) for n,t in combinations(records,2) if signatures[n]&signatures[t]]
            return dict(distinct=len(set().union(*signatures.values())),unambiguous_names=[n for n in records if all(n not in p for p in overlaps)],overlap_pairs=overlaps)
        fields=[('global_hist',),('local_hist',),('arm_hist',),('D',),('J',),('K',),('D','J','K'),('D_poly','J_poly','K_poly'),('joint_signature',),('algebra_dim',)]
        summary={'+'.join(f):summarize(f) for f in fields}
        group_summary=[]
        for aett in r.AETTS:
            group_summary.append(dict(names=list(aett),all_commuting=[n for n in aett if all(v['comm_energy']=='0' for v in records[n])],always_noncommuting=[n for n in aett if all(v['comm_energy']!='0' for v in records[n])],full_M4=[n for n in aett if any(v['algebra_dim']==16 for v in records[n])],energy_range=[str(sum(min(s.Rational(v['comm_energy']) for v in records[n]) for n in aett)),str(sum(max(s.Rational(v['comm_energy']) for v in records[n]) for n in aett))]))
        out[label]=dict(runes=records,summary=summary,aetts=group_summary)
    return out

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root-relations',type=Path,required=True);p.add_argument('--out',type=Path,default=Path('rune_commutators.json'));a=p.parse_args();d=audit(json.loads(a.root_relations.read_text()));a.out.write_text(json.dumps(d,indent=2)+'\n')
    for k,z in d.items():
        print(k);print('aetts',z['aetts']);print('summary',[(f,v['distinct'],len(v['unambiguous_names']),len(v['overlap_pairs'])) for f,v in z['summary'].items()]);print('collisions',z['summary']['D+J+K']['overlap_pairs']);print('runes:')
        for n,vs in z['runes'].items():print(n, sorted({(tuple(v['local_hist']),v['comm_energy'],v['algebra_dim'],v['D_poly']) for v in vs}))
