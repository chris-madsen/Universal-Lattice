"""Compare reviewed rune path matrices with F4 reflection/projector path lifts.
Requires rune_calculus_review.py and JSON from audit_rune_root_relations.py.
Exact rational arithmetic; angular support assignments are inherited, not exact 4D incidence.
At planar junctions, enumerate directed paths as in the original scalar model.
Compare projector transition weights, cyclic traces, and sums of 4D operator blocks.
Both elementary-segment and maximal direction-run reflection conventions are tested.
"""
import argparse, json, math
from itertools import product, combinations
from pathlib import Path
import sympy as s
import networkx as nx
import rune_calculus_review as r

I=s.eye(4); Z=s.zeros(4)
def root_projector(v):
    a=s.Matrix(v); return a*a.T/(a.dot(a))
def angle(e):
    a,b=e
    return math.degrees(math.atan2(float(b[1]-a[1]),float(b[0]-a[0])))%180

def paths_for(strokes):
    es=r.atoms(strokes); pts={p for e in es for p in e}
    pts|={p for e,f in combinations(es,2) if (p:=r.intersection(e,f)) is not None}
    D=nx.DiGraph()
    for e in es:
        for p,q in r.split(e,pts):
            if p[1]>q[1]:p,q=q,p
            D.add_edge(p,q,angle=angle((p,q)))
    src=sorted(v for v in D if not D.in_degree(v)); dst=sorted(v for v in D if not D.out_degree(v))
    return [[[tuple(D[u][v]['angle'] for u,v in zip(path,path[1:]))
              for path in nx.all_simple_paths(D,a,b)] for a in src] for b in dst]

def encode(m):return [[str(m[i,j]) for j in range(m.cols)] for i in range(m.rows)]
def key(m):return (m.rows,m.cols,tuple(m))
def collapse(ids):return [i for k,i in enumerate(ids) if not k or i!=ids[k-1]]
def prodmat(ids,matrices):
    out=I
    for i in ids:out=matrices[i]*out
    return out

def block_matrix(blocks):return s.BlockMatrix(blocks).as_explicit()
def proportional(a,b):
    k=next((x/y for x,y in zip(a,b) if y),s.S.Zero)
    return k if k!=0 and a==k*b else None

def audit(source):
    roots=source['root_lines_scaled_by_2']; Q=[root_projector(v) for v in roots]; S=[I-2*q for q in Q]; ids={tuple(v):i for i,v in enumerate(roots)}
    shapes={n:st for a in r.AETTS for n,st in a.items()}; owner={q:c for c,edges in r.LAYERS.items() for e in edges for q in r.atoms([e])}
    out={}
    for label in ('baseline','algebraic'):
        z=source[label]; dirs={d['angle']:[ids[tuple(v)] for v in d['roots']] for d in z['directions']}; records={}; all_m={}
        for n,st in shapes.items():
            paths=paths_for(st); M=s.Matrix([[len(c) for c in row] for row in paths]); assert M==s.Matrix(r.analyze(r.atoms(st),owner)['matrix'])
            ds=tuple(z['runes'][n]['directions']); entries=[]
            for choice in product(*(dirs[d] for d in ds)):
                mp=dict(zip(ds,choice))
                def lookup(a):
                    d=min(ds,key=lambda d:abs(a-d)); assert abs(a-d)<1e-8;return mp[d]
                cells=[[[[lookup(a) for a in path] for path in cell] for cell in row] for row in paths]
                born=[]; traced=[]; qb=[]; sb=[]; sa=[]; surviving=0
                for row in cells:
                    br=[];tr=[];qr=[];sr=[];ar=[]
                    for cell in row:
                        b=t=s.S.Zero; qsum=Z.copy();rsum=Z.copy();asum=Z.copy()
                        for word in cell:
                            pp=prodmat(word,Q); weight=s.trace(pp.T*pp); b+=weight;t+=s.trace(pp); qsum+=pp
                            surviving+=int(weight!=0)
                            rsum+=prodmat(collapse(word),S);asum+=prodmat(word,S)
                        br.append(b);tr.append(t);qr.append(qsum);sr.append(rsum);ar.append(asum)
                    born.append(br);traced.append(tr);qb.append(qr);sb.append(sr);sa.append(ar)
                B=s.Matrix(born);T=s.Matrix(traced);PB=block_matrix(qb);RB=block_matrix(sb);RA=block_matrix(sa)
                ref=s.kronecker_product(M,I); mats={'born':B,'trace_projector':T,'projector_blocks':PB,'reflection_runs':RB,'reflection_atoms':RA}
                matches={k:v==(M if k in ('born','trace_projector') else ref) for k,v in mats.items()}
                entry=dict(root_ids=list(choice),surviving_paths=surviving,total_paths=int(sum(M)),matrices={k:encode(v) for k,v in mats.items()},matches=matches,proportional_born=str(proportional(B,M)),proportional_trace=str(proportional(T,M)),ranks={k:v.rank() for k,v in mats.items()})
                entries.append(entry)
                all_m.setdefault(n,[]).append(mats)
            records[n]=dict(original=encode(M),lifts=entries)
        variants=['born','trace_projector','projector_blocks','reflection_runs','reflection_atoms']; summary={}
        for k in variants:
            summary[k]={'any_exact':[n for n,rec in records.items() if any(e['matches'][k] for e in rec['lifts'])], 'all_exact':[n for n,rec in records.items() if all(e['matches'][k] for e in rec['lifts'])], 'distinct_matrices':len({key(d[k]) for vv in all_m.values() for d in vv})}
        tests={}
        for k in variants:
            def check(names,fn):
                outcomes=[bool(fn(*[v[k] for v in vals])) for vals in product(*(all_m[n] for n in names))];return [sum(outcomes),len(outcomes)]
            tests[k]={'Ingwaz=Gebo^2':check(['Ingwaz','Gebo'],lambda a,b:a==b*b),'Mannaz=Dagaz':check(['Mannaz','Dagaz'],lambda a,b:a==b),'Dagaz=Hagalaz+Eihwaz':check(['Dagaz','Hagalaz','Eihwaz'],lambda a,b,c:a==b+c),'Dagaz=Gebo+Jera':check(['Dagaz','Gebo','Jera'],lambda a,b,c:a==b+c),'Dagaz=Gebo+(Isa direct sum Isa)':check(['Dagaz','Gebo','Isa'],lambda a,b,c:a==b+s.diag(c,c))}
        spectra={n:[{'matrix':encode(v['born']),'charpoly':str(v['born'].charpoly().as_expr()),'det':str(v['born'].det())} for v in all_m[n]] for n in ['Hagalaz','Eihwaz','Perthro']}
        out[label]={'runes':records,'summary':summary,'identities':tests,'born_spectra':spectra,'HE_products':[{'matrix':encode(a['born']*b['born']),'charpoly':str((a['born']*b['born']).charpoly().as_expr())} for a,b in product(all_m['Hagalaz'],all_m['Eihwaz'])]}
    for z in out.values():
        assert z['summary']['born']['all_exact']==['Isa','Eihwaz','Perthro','Tiwaz','Ehwaz','Laguz']
        assert all(t['charpoly']=='lambda**3 - lambda**2 - 2*lambda + 1' for t in z['born_spectra']['Perthro'])
        assert z['identities']['born']['Ingwaz=Gebo^2'][0]==0
        assert z['identities']['born']['Dagaz=Gebo+(Isa direct sum Isa)']==[1,1]
        e=s.Matrix(z['born_spectra']['Eihwaz'][0]['matrix'])
        assert (e.T*e).charpoly().as_expr()==s.Symbol('lambda')**2-3*s.Symbol('lambda')+1
    return out

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root-relations',type=Path,required=True);p.add_argument('--out',type=Path,default=Path('rune_projector_paths.json'));a=p.parse_args();d=audit(json.loads(a.root_relations.read_text()));a.out.write_text(json.dumps(d,indent=2)+'\n');print(json.dumps({k:{a:b for a,b in v.items() if a!='runes'} for k,v in d.items()},indent=2))
