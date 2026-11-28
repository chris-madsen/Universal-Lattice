"""Exact F4 reflection graph, orthogonal bases, parity proofs and rune matching.
Run: python universal/audit_f4_reflection_graph.py --rune-relations universal/out/rune_root_relations.json
Dependencies: numpy, networkx.
"""
from itertools import product, combinations, permutations
from collections import Counter
import json, argparse
from pathlib import Path
import numpy as np
import networkx as nx

E=np.eye(4,dtype=int)
R=np.array([2*v for v in E]+[np.array((1,*s)) for s in product((-1,1),repeat=3)]+[2*(E[i]+s*E[j]) for i,j in combinations(range(4),2) for s in (-1,1)])
M=np.eye(24,dtype=int)
for i,j in combinations(range(24),2):
    d=int(R[i]@R[j])**2
    v=int((R[i]@R[i])*(R[j]@R[j]))
    m=2 if d==0 else 3 if 4*d==v else 4 if 2*d==v else None
    assert m is not None
    M[i,j]=M[j,i]=m

def run():
    stats={}
    for m in (2,3,4):
        A=(M==m).astype(int);G=nx.from_numpy_array(A)
        stats[m]={'edges':G.number_of_edges(),'degrees':sorted(set(dict(G.degree()).values())),
                  'components':sorted(map(len,nx.connected_components(G))),
                  'spectrum':dict(sorted(Counter(round(float(x),8) for x in np.linalg.eigvalsh(A)).items())),
                  'triangles':sum(nx.triangles(G).values())//3,
                  'common_neighbors':{str(a):sorted({int((A@A)[i,j]) for i,j in combinations(range(24),2) if M[i,j]==a}) for a in (2,3,4)}}
    assert [stats[m]['edges'] for m in (2,3,4)]==[108,96,72]
    frames=[]
    for shell in (range(12),range(12,24)):
        G=nx.Graph();G.add_nodes_from(shell)
        G.add_edges_from((i,j) for i,j in combinations(shell,2) if M[i,j]==2)
        frames.extend(sorted(sorted(c) for c in nx.connected_components(G)))
    assert len(frames)==6 and all(len(f)==4 for f in frames)
    neigh={(i,m):{j for j in range(24) if M[i,j]==m} for i in range(24) for m in (2,3,4)}
    autos=[]
    def search(mapping,domains):
        if not domains:
            autos.append(mapping);return
        i=min(domains,key=lambda k:len(domains[k]))
        for j in sorted(domains[i]):
            d={k:v & neigh[j,int(M[i,k])] for k,v in domains.items() if k!=i}
            if all(d.values()):search({**mapping,i:j},d)
    search({}, {i:set(range(24)) for i in range(24)})
    preserve=sum(all((i<12)==(p[i]<12) for i in range(24)) for p in autos)
    assert (len(autos),preserve)==(1152,576)
    bases=sorted(sorted(c) for c in nx.find_cliques(nx.from_numpy_array((M==2).astype(int))))
    assert len(bases)==24 and all(len(b)==4 for b in bases)
    assert set(Counter(i for b in bases for i in b).values())=={4}
    # Exact GF(2) elimination: even incidence at every ray, odd number of bases.
    eq=[sum(1<<j for j,b in enumerate(bases) if i in b) for i in range(24)]+[(1<<25)-1]
    piv=[];k=0
    for col in range(24):
        j=next((i for i in range(k,len(eq)) if eq[i]>>col&1),None)
        if j is None:continue
        eq[k],eq[j]=eq[j],eq[k]
        for i in range(len(eq)):
            if i!=k and eq[i]>>col&1:eq[i]^=eq[k]
        piv.append(col);k+=1
    assert (1<<24) not in eq
    free=[i for i in range(24) if i not in piv];proof_counts=Counter();witness=None
    for t in range(1<<len(free)):
        v=sum(1<<j for i,j in enumerate(free) if t>>i&1)
        for row,col in zip(eq,piv):
            if ((row&v).bit_count()^(row>>24))&1:v|=1<<col
        proof_counts[v.bit_count()]+=1
        if witness is None or v.bit_count()<len(witness):witness=[bases[j] for j in range(24) if v>>j&1]
    assert dict(proof_counts)=={9:16,11:240,13:240,15:16}
    assert len(witness)%2 and all(n%2==0 for n in Counter(i for b in witness for i in b).values())
    octets=sorted(tuple(sorted(c)) for c in nx.find_cliques(nx.complement(nx.from_numpy_array((M==3).astype(int)))))
    assert len(octets)==9 and all(len(c)==8 for c in octets)
    partitions=[sorted(t) for t in combinations(octets,3) if len(set().union(*map(set,t)))==24]
    orbit={tuple(sorted(tuple(sorted(p[i] for i in b)) for b in partitions[0])) for p in autos}
    assert len(partitions)==len(orbit)==6
    return dict(roots_scaled_by_2=R.tolist(),matrix=M.tolist(),frames=frames,relations=stats,
                automorphisms=len(autos),length_preserving=preserve,bases=bases,
                basis_shell_counts=dict(Counter(sum(i<12 for i in b) for b in bases)),
                parity_proof_counts=dict(sorted(proof_counts.items())),parity_witness=witness,
                octets=octets,octet_partitions=partitions,partition_orbit_size=len(orbit))

def rune_matching(source,bases,partitions):
    keys={tuple(v):i for i,v in enumerate(R.tolist())}
    result={}
    for key in ('baseline','algebraic'):
        z=source[key]
        ds={v['angle']:{keys[tuple(root)] for root in v['roots']} for v in z['directions']}
        names=list(z['runes']);g=nx.Graph();g.add_nodes_from(names);g.add_nodes_from(range(24));h=g.copy();candidates={}
        for name,v in z['runes'].items():
            supports=[ds[t] for t in v['directions']]
            g.add_edges_from((name,i) for i in set().union(*supports))
            valid=[j for j,b in enumerate(bases) if all(a&set(b) for a in supports)]
            h.add_edges_from((name,j) for j in valid);candidates[name]=valid
        groups=[names[i:i+8] for i in (0,8,16)]
        scores=[[sum(all(ds[d]&set(b) for d in z['runes'][n]['directions']) for n in group)
                 for group,b in zip(groups,octets)] for partition in partitions for octets in permutations(partition)]
        best=max(map(sum,scores))
        result[key]={'aett_octet_max_covered':best,'aett_octet_best_counts':[s for s in scores if sum(s)==best],
                     'used_root_lines':len(set().union(*ds.values())),
                     'max_distinct_root_matching':len(nx.bipartite.maximum_matching(g,top_nodes=names))//2,
                     'max_distinct_basis_matching':len(nx.bipartite.maximum_matching(h,top_nodes=names))//2,
                     'basis_candidates':candidates}
    return result

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--out',type=Path,default=Path(__file__).with_name('out')/'f4_reflection_graph.json')
    ap.add_argument('--rune-relations',type=Path)
    args=ap.parse_args();d=run()
    if args.rune_relations:d['rune_matching']=rune_matching(json.loads(args.rune_relations.read_text()),d['bases'],d['octet_partitions'])
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(d,indent=2)+'\n')
    print(args.out)
