"""Root-direction and reflection-subgroup audit of the reviewed rune atlas.

Uses one root line per distinct planar direction, not a physical 4D edge lift.
The local cycle test allows arbitrary positive root-vector lengths. Passing
does not establish an exact projected embedding or distinct 4D vertices.
Run: python universal/audit_rune_root_relations.py
Dependencies: numpy, networkx, scipy, sympy (via rune_calculus_review).
"""
from itertools import product, combinations
from collections import Counter, defaultdict
from pathlib import Path
import json
import numpy as np
import networkx as nx
from scipy.optimize import linprog
import rune_calculus_review as r

# Twice the roots, with one representative of each antipodal pair.
E = np.eye(4,dtype=int)
R = np.array([2*v for v in E]+[np.array((1,*s)) for s in product((-1,1),repeat=3)]
             +[2*(E[i]+s*E[j]) for i,j in combinations(range(4),2) for s in (-1,1)])
def canon(v):
    v=tuple(map(int,v))
    return v if next(x for x in v if x)>0 else tuple(-x for x in v)
keys={canon(v):i for i,v in enumerate(R)}
assert len(keys)==24
perm=[]
for v in R:
    n=int(v@v)
    row=[]
    for w in R:
        q=n*w-2*int(v@w)*v
        assert np.all(q%n==0)
        row.append(keys[canon(q//n)])
    perm.append(row)
frames=[set(range(4)),{i for i in range(4,12) if sum(R[i]<0)%2==0},
        {i for i in range(4,12) if sum(R[i]<0)%2==1}]
action=[tuple(next(j for j,f in enumerate(frames) if {perm[i][k] for k in g}==f)
              for g in frames) for i in range(24)]
assert all(a==(0,1,2) for a in action[12:])
assert sorted(Counter(action[:12]).values())==[4,4,4]

def close(indices):
    s=set(indices)
    while True:
        t=s|{perm[i][j] for i in s for j in s}
        if t==s:return tuple(sorted(s))
        s=t

def describe(s):
    remaining=set(s); comps=[]
    while remaining:
        c={remaining.pop()}
        while True:
            new={i for i in remaining if any(R[i]@R[j]!=0 for j in c)}
            if not new:break
            remaining-=new;c|=new
        rank=int(np.linalg.matrix_rank(R[list(c)]))
        short=sum(i<12 for i in c)
        comps.append((rank,short,len(c)-short))
    return tuple(sorted(comps))

def order(i,j):
    p=int(R[i]@R[j])**2;n=int(R[i]@R[i])*int(R[j]@R[j])
    return 1 if p==n else 2 if p==0 else 3 if p*4==n else 4 if p*2==n else None

def angle(e):
    u,v=e
    return float(np.degrees(np.arctan2(float(v[1]-u[1]),float(v[0]-u[0])))%180)

def cd(a,b):
    d=abs(a-b)%180
    return min(d,180-d)

def orth(p):
    x,y=np.array(p,dtype=float);x/=np.linalg.norm(x);y-=x*(x@y);y/=np.linalg.norm(y)
    return np.array([x,y])

def cycle_test(p,es,ds,lifts):
    pts={v for e in es for v in e}
    pts|={q for e,f in combinations(es,2) if (q:=r.intersection(e,f)) is not None}
    G=nx.Graph();G.add_edges_from(q for e in es for q in r.split(e,pts))
    edges=sorted(tuple(sorted(e,key=lambda v:v[1])) for e in G.edges())
    index={e:i for i,e in enumerate(edges)}
    ang=[min(ds,key=lambda d:cd(d,angle(e))) for e in edges]
    assert all(cd(d,angle(e))<1e-8 for d,e in zip(ang,edges))
    cycles=nx.cycle_basis(G); feasible=0; failed=[]
    for choice in lifts:
        lab=dict(zip(ds,choice)); rows=[]; roots=[]
        for d in ang:
            v=R[lab[d]].copy();v*=1 if (p@v)[1]>0 else -1;roots.append(v)
        for cyc in cycles:
            A=np.zeros((4,len(edges)),dtype=int)
            for u,v in zip(cyc,cyc[1:]+cyc[:1]):
                e=tuple(sorted((u,v),key=lambda q:q[1]));i=index[e]
                A[:,i]=roots[i]*(1 if e==(u,v) else -1)
            rows.append(A)
        A=np.vstack(rows) if rows else None
        sol=linprog(np.zeros(len(edges)),A_eq=A,b_eq=np.zeros(len(A)) if A is not None else None,
                    bounds=[(1,None)]*len(edges),method='highs')
        if sol.success:feasible+=1
        else:
            assert sol.status==2
            failed.append(dict(root_ids=list(choice),cycle_ranks=[int(np.linalg.matrix_rank(a)) for a in rows]))
    return dict(cycles=len(cycles),choices=len(lifts),feasible=feasible,failed=failed)

def audit(p):
    shapes={name:r.atoms(es) for aett in r.AETTS for name,es in aett.items()}
    clusters=[]
    for shell in (range(12),range(12,24)):
        gs=[]
        for ang,i in sorted((float(np.degrees(np.arctan2(*(p@R[i])[::-1]))%180),i) for i in shell):
            if gs and ang-gs[-1][-1][0]<=1.5:gs[-1].append((ang,i))
            else:gs.append([(ang,i)])
        clusters.extend((np.mean([z[0] for z in g]),[z[1] for z in g]) for g in gs)
    targets=sorted({angle(e) for k,v in r.LAYERS.items() if k!='e' for e in r.atoms(v)})
    dirs={t:sorted({i for c,ids in clusters if cd(c,t)<=2 for i in ids}) for t in targets}
    assert all(dirs.values())
    rows={};classes=defaultdict(list)
    for name,es in shapes.items():
        ds=tuple(sorted({min(dirs,key=lambda d:cd(d,angle(e))) for e in es}))
        assert all(min(cd(d,angle(e)) for d in ds)<1e-8 for e in es)
        classes[ds].append(name)
        lifts=list(product(*(dirs[t] for t in ds)))
        closures={close(s) for s in lifts}
        subs=Counter(describe(s) for s in closures)
        qorders={1 if n==0 else 2 if n==1 else 6 for c in closures
                 for n in [sum(bool(set(c)&f) for f in frames)]}
        rows[name]=dict(directions=ds,root_lifts=len(lifts),closed_subsystems=len(closures),
                        subsystem_types=[dict(components=k,count=v) for k,v in sorted(subs.items())],
                        closure_sizes=sorted({len(s)*2 for s in closures}),
                        reflection_pair_orders=sorted({order(i,j) for s in lifts for i,j in combinations(s,2)}),
                        closures=[list(s) for s in sorted(closures)],
                        triality_image_orders=sorted(qorders),cycle_lift=cycle_test(p,es,ds,lifts))
    return dict(directions=[dict(angle=t,roots=R[s].tolist()) for t,s in dirs.items()],runes=rows,
                direction_classes=list(classes.values()),
                unique_lifts=sum(v['root_lifts']==1 for v in rows.values()),
                unique_closures=sum(v['closed_subsystems']==1 for v in rows.values()),
                cycle_feasible=sum(v['cycle_lift']['feasible']>0 for v in rows.values()))

def main():
    p=orth([[-0.8408469960238453,-0.2123030776690717,0.2079950662461274,0.4523735015528483],
            [0.035908700093346,0.2874791272415066,0.9300569272093729,-0.2259655478340162]])
    q=orth([[-3,0,12,13],[5,-17,-2,3]])
    result=dict(root_lines_scaled_by_2=R.tolist(),triality_reflection_action=action,
                baseline=audit(p),algebraic=audit(q))
    assert result['baseline']['unique_lifts']==18 and result['algebraic']['unique_lifts']==14
    assert all(len(result[k]['direction_classes'])==12 and result[k]['cycle_feasible']==18
               for k in ('baseline','algebraic'))
    out=Path(__file__).with_name('out')/'rune_root_relations.json'
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(result,indent=2)+'\n')
    print(out)
if __name__=='__main__':main()
