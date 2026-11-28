"""Exact Clifford audit of the reviewed rune atlas.
Run: python universal/audit_rune_clifford.py --root-relations universal/out/rune_root_relations.json --out universal/out/rune_clifford.json
Uses inherited angular root assignments and bottom-up join paths, not exact 4D incidences.
"""
import argparse,json,math,itertools as it
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import sympy as sp
import numpy as np
import rune_calculus_review as r
from audit_rune_projector_paths import paths_for
G=[i.bit_count() for i in range(16)]
SIGN=[[(-1)**sum((a>>i&1)*((b&((1<<i)-1)).bit_count()) for i in range(4)) for b in range(16)] for a in range(16)]
ONE=(1,)+(0,)*15

def mul(a,b):
    z=[0]*16
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                if y:z[i^j]+=SIGN[i][j]*x*y
    return tuple(z)
def vec(v):return tuple(v[i.bit_length()-1] if G[i]==1 else 0 for i in range(16))
def rev(a):return tuple(x*(-1)**(g*(g-1)//2) for x,g in zip(a,G))
def word(ids,V):
    a=ONE
    for i in ids:a=mul(a,V[i])
    return a
def primitive(a):
    g=math.gcd(*a); sign=1 if next(x for x in a if x)>0 else -1
    return tuple(sign*x//g for x in a)
def norm(a):return sum(x*x for x in a)
def grades(a):return tuple(F(sum(x*x for x,g in zip(a,G) if g==k),norm(a)) for k in range(5))
def collapse(w):return tuple(x for j,x in enumerate(w) if not j or x!=w[j-1])
def jsonable(x):
    if isinstance(x,F):return str(x)
    if isinstance(x,dict):return {str(k):jsonable(v) for k,v in x.items()}
    if isinstance(x,(list,tuple)):return [jsonable(v) for v in x]
    return x
def flatten(sig):return sorted(w for row in sig for cell in row for w in cell)

def audit(source):
    roots=source['root_lines_scaled_by_2']; V=list(map(vec,roots)); ids={tuple(v):i for i,v in enumerate(roots)}
    for i,j in it.product(range(24),repeat=2):
        a,b=V[i],V[j]; c=mul(a,b); d=mul(b,a)
        assert c[0]==sum(x*y for x,y in zip(roots[i],roots[j])) and all(c[k]==-d[k] for k in range(1,16))
        assert mul(c,rev(c))==(norm(c),)+(0,)*15
    seen={ONE};queue=[ONE]
    while queue:
        a=queue.pop()
        for v in V:
            b=primitive(mul(a,v))
            if b not in seen:seen.add(b);queue.append(b)
    assert len(seen)==1152
    even=[a for a in seen if all(not x or g%2==0 for x,g in zip(a,G))]
    assert len(even)==576
    I=(0,)*15+(1,)
    def chiral(a):
        b=mul(a,I)
        return tuple(tuple((a[i]+s*b[i])*(-1 if i==6 else 1) for i in (0,3,5,6)) for s in (1,-1))
    pairs=[chiral(a) for a in even]
    for a,(q,t) in zip(even,pairs):
        assert norm(q)==norm(t)==norm(a)
    chirals=[{primitive(p[i]) for p in pairs} for i in (0,1)]
    assert chirals[0]==chirals[1] and len(chirals[0])==24
    kinds=Counter(sum(x!=0 for x in q) for q in chirals[0]); assert kinds=={1:4,2:12,4:8}
    assert all((sum(x!=0 for x in q)==2)==(sum(x!=0 for x in t)==2) for q,t in pairs)
    counts=Counter((primitive(q),primitive(t)) for q,t in pairs)
    assert len(counts)==288 and set(counts.values())=={2}
    shapes={n:st for a in r.AETTS for n,st in a.items()}; paths={n:paths_for(st) for n,st in shapes.items()}; out={}
    combos=np.array(list(it.combinations(range(24),8)),dtype=np.int8)
    for label in ('baseline','algebraic'):
        z=source[label]; dirs={d['angle']:[ids[tuple(v)] for v in d['roots']] for d in z['directions']}; records={}
        for n in shapes:
            ds=z['runes'][n]['directions']; entries=[]
            for choice in it.product(*(dirs[d] for d in ds)):
                mp=dict(zip(ds,choice)); chosen=tuple(sorted(set(choice)))
                rank=sp.Matrix([roots[i] for i in chosen]).rank()
                allwords={primitive(word(w,V)) for w in it.permutations(chosen)}
                gs={grades(a) for a in allwords}
                def lookup(a):
                    d=min(ds,key=lambda d:abs(a-d));assert abs(a-d)<1e-8;return mp[d]
                cells=[[ [collapse(tuple(lookup(a) for a in path)) for path in cell] for cell in row] for row in paths[n]]
                flat=[w for row in cells for cell in row for w in cell]
                atomflat=[tuple(lookup(a) for a in path) for row in paths[n] for cell in row for path in cell]
                pwords=[word(w,V) for w in flat]; ag=[grades(word(w,V)) for w in atomflat]; pg=[grades(a) for a in pwords]
                assert all(mul(a,rev(a))==(norm(a),)+(0,)*15 for a in pwords)
                def summed(gs):return tuple(sum(g[k] for g in gs) for k in range(5))
                cell_sig=tuple(tuple(tuple(sorted(grades(word(w,V)) for w in cell)) for cell in row) for row in cells)
                entries.append(dict(root_ids=choice,rank=rank,clifford_dim=2**rank,even_dim=2**(rank-1),direction_count=len(chosen),permutation_versors=len(allwords),permutation_grade_profiles=sorted(gs),path_count=len(flat),path_odd=sum(len(w)%2 for w in flat),path_grade_sum=summed(pg),path_grade_multiset=sorted(pg),atom_grade_sum=summed(ag),cell_grade_signature=cell_sig,path_word_signature=tuple(tuple(tuple(sorted(primitive(word(w,V)) for w in cell)) for cell in row) for row in cells)))
            records[n]=entries
        global_cases=[]
        for choice in it.product(*dirs.values()):
            mp=dict(zip(dirs,choice)); selected=[next(v for v in records[n] if v['root_ids']==tuple(mp[d] for d in z['runes'][n]['directions'])) for n in shapes]
            fields=('rank','permutation_grade_profiles','path_grade_sum','path_grade_multiset','cell_grade_signature','path_word_signature')
            distinct={f:len({str(v[f]) for v in selected}) for f in fields}
            collisions={f:[(a,b) for i,a in enumerate(shapes) for j,b in enumerate(shapes) if i<j and selected[i][f]==selected[j][f]] for f in fields}
            ranks=[v['rank'] for v in selected]; sums=[sum(ranks[i:i+8]) for i in (0,8,16)]
            odd=[sum(v['path_odd'] for v in selected[i:i+8]) for i in (0,8,16)]
            totals=[sum(v['path_count'] for v in selected[i:i+8]) for i in (0,8,16)]
            gr=[tuple(sum(v['path_grade_sum'][k] for v in selected[i:i+8]) for k in range(5)) for i in (0,8,16)]
            x=np.array(ranks); p=F(int((x[combos].sum(1)>=sums[2]).sum()),len(combos))
            atom=[]
            for n in shapes:
                def lookup(a):return mp[min(mp,key=lambda d:abs(a-d))]
                atom.append(str([[sorted(primitive(word([lookup(a) for a in p],V)) for p in cell) for cell in row] for row in paths[n]]))
            portfree_count=len({str(flatten(v['path_word_signature'])) for v in selected})
            assert portfree_count==24 and len(set(atom))==23
            global_cases.append(dict(assignment=choice,distinct=distinct,collisions=collisions,rank_hist=[dict(Counter(ranks[i:i+8])) for i in (0,8,16)],rank_sums=sums,rank_third_p=p,odd_paths=odd,total_paths=totals,grade_sums=gr,full_clifford=[n for n,v in zip(shapes,selected) if v['rank']==4],portfree_count=portfree_count,atomic_cell_count=len(set(atom)),grade3_runes=[n for n,v in zip(shapes,selected) if v['path_grade_sum'][3]],grade4_runes=[n for n,v in zip(shapes,selected) if v['path_grade_sum'][4]]))
        out[label]=dict(runes=records,global_cases=global_cases)
    raw_direction_count=len({str(sorted(collapse(tuple(round(a,8) for a in p)) for row in paths[n] for cell in row for p in cell)) for n in shapes})
    sets={n:set() for n in shapes}
    for z in out.values():
        for n,vs in z['runes'].items():
            sets[n].update(str(flatten(v['path_word_signature'])) for v in vs)
    cross=[(a,b) for a,b in it.combinations(shapes,2) if sets[a]&sets[b]]
    assert not cross and raw_direction_count==24
    return jsonable(dict(pin_projective_count=len(seen),even_projective_count=len(even),chiral_projective_count=len(chirals[0]),chiral_support_hist=kinds,chiral_pair_count=len(counts),cross_projection_portfree_collisions=cross,raw_direction_count=raw_direction_count,projections=out))

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root-relations',type=Path,required=True);p.add_argument('--out',type=Path,required=True);a=p.parse_args();d=audit(json.loads(a.root_relations.read_text()));a.out.parent.mkdir(parents=True,exist_ok=True);a.out.write_text(json.dumps(d,indent=2)+'\n')
    print(a.out)
