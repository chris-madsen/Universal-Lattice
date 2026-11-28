"""Exact analysis of the reviewed atlas, blob bcfe5115023a547db9679ad49f29741599a5e990.
Run: python rune_calculus_review.py [--atlas path/to/render_futhark_atlas.py] [--previous old.json] [--out results.json]
Dependencies: sympy, networkx. With --atlas reads literal AETTS/LAYERS from the checked-out code (no execution).
"""
from fractions import Fraction as F
from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path
import argparse, ast, json, math
import networkx as nx
import sympy as sp
N=[(F(x),F(y)) for x in range(3) for y in (0,1,1.5,2,3)]
LAYERS={
'a':[(0,1),(0,4),(1,2),(1,10),(2,3),(2,6),(3,4),(3,7),(4,13),(5,6),(5,9),(6,7),(7,8),(7,11),(8,9),(8,12),(10,11),(10,14),(11,12),(12,13),(13,14)],
'b':[(0,7),(0,11),(1,7),(2,8),(2,9),(3,14),(5,12),(6,12),(7,13),(7,14)],
'c':[(0,6),(0,12),(1,5),(1,8),(1,12),(2,10),(2,13),(2,14),(3,6),(3,9),(4,8),(4,12),(5,11),(6,10),(6,13),(8,11),(8,14),(9,13)],
'd':[(2,5),(4,7),(7,10),(9,12)],'e':[(2,11),(3,12)]}
AETTS=(
{'Fehu':[(0,4),(1,7),(7,13),(3,14)],'Uruz':[(0,4),(4,13),(10,11),(11,12),(12,13)],'Thurisaz':[(0,4),(3,7),(1,7)],'Ansuz':[(0,4),(4,13),(3,7),(7,11)],'Raidho':[(0,4),(4,13),(1,7),(7,13),(1,10)],'Kenaz':[(7,10),(7,14)],'Gebo':[(0,7),(7,14),(4,7),(7,10)],'Wunjo':[(0,4),(4,13),(1,7),(7,13)]},
{'Hagalaz':[(0,4),(10,14),(3,7),(7,11)],'Nauthiz':[(5,9),(3,7),(7,11)],'Isa':[(5,9)],'Jera':[(3,9),(3,6),(8,11),(5,11)],'Eihwaz':[(5,9),(9,13),(1,5)],'Perthro':[(0,4),(4,8),(8,14),(0,6),(6,10)],'Algiz':[(5,9),(4,7),(7,14)],'Sowilo':[(0,11),(3,7),(7,11),(3,14)]},
{'Tiwaz':[(5,9),(3,9),(9,13)],'Berkano':[(0,4),(4,8),(2,8),(2,6),(0,6)],'Ehwaz':[(0,4),(10,14),(4,7),(7,14)],'Mannaz':[(0,4),(10,14),(4,8),(8,11),(1,8),(8,14)],'Laguz':[(0,4),(4,13)],'Ingwaz':[(4,12),(2,14),(0,12),(2,10)],'Dagaz':[(0,4),(10,14),(0,7),(7,14),(4,7),(7,10)],'Othala':[(3,9),(3,6),(6,13),(9,13),(0,6),(6,10)]})

def key(a,b):return tuple(sorted((a,b)))
def sub(a,b):return (a[0]-b[0],a[1]-b[1])
def cross(a,b):return a[0]*b[1]-a[1]*b[0]
def on(p,a,b):return cross(sub(p,a),sub(b,a))==0 and all(min(x,y)<=z<=max(x,y) for z,x,y in zip(p,a,b))
def split(e,points):
 a,b=e; ps=sorted(p for p in set(points)|{a,b} if on(p,a,b));return [key(x,y) for x,y in zip(ps,ps[1:])]
def intersection(e,f):
 a,b=e;c,d=f;u=sub(b,a);v=sub(d,c);den=cross(u,v)
 if not den:return None
 t=cross(sub(c,a),v)/den;s=cross(sub(c,a),u)/den
 if 0<=t<=1 and 0<=s<=1:return (a[0]+t*u[0],a[1]+t*u[1])
def atoms(strokes):return {p for a,b in strokes for p in split(key(N[a],N[b]),N)}
def map_edges(es,f):return {q for a,b in es for q in split(key(f(a),f(b)),N)}
def matrix_key(m):return tuple(map(tuple,m))
def portkey(v):return (v[0],v[1])
def analyze(es,owner,bridge=False):
 # Split at every actual crossing, not just support nodes. In bridge mode only
 # a four-arm crossing with two straight-through pairs is non-interacting.
 pts={p for e in es for p in e}
 pts|={p for e,f in combinations(es,2) if (p:=intersection(e,f)) is not None}
 pieces={q:owner[e] for e in es for q in split(e,pts)}
 g=nx.Graph();g.add_edges_from(pieces)
 cuts={}
 for p in g:
  ns=list(g[p]); groups=defaultdict(list)
  for n in ns:
   dx,dy=sub(n,p);groups[dx/dy].append(n)
  if len(ns)==4 and len(groups)==2 and all(len(v)==2 and (v[0][1]-p[1])*(v[1][1]-p[1])<0 for v in groups.values()):
   for slope,vs in groups.items():
    for v in vs:cuts[p,v]=slope
 def vertex(p,q):return (*p,cuts.get((p,q),None) if bridge else None)
 D=nx.DiGraph()
 for (p,q),c in pieces.items():
  if p[1]>q[1]:p,q=q,p
  D.add_edge(vertex(p,q),vertex(q,p),color=c)
 order=lambda v:(v[0],v[1],str(v[2]))
 src=sorted((v for v in D if D.in_degree(v)==0),key=order);dst=sorted((v for v in D if D.out_degree(v)==0),key=order)
 assert nx.is_directed_acyclic_graph(D)
 P=[[Counter() for s in src] for t in dst]
 for i,s in enumerate(src):
  paths={v:Counter() for v in D};paths[s]['']=1
  for v in nx.topological_sort(D):
   for w in D[v]:
    for word,count in paths[v].items():paths[w][word+D[v][w]['color']]+=count
  for j,t in enumerate(dst):P[j][i]=paths[t]
 M=[[sum(p.values()) for p in row] for row in P];m=sp.Matrix(M)
 U=D.to_undirected();K=nx.number_connected_components(U)
 result={'matrix':M,'type':[len(src),len(dst)],'color_paths':P,'sources':[list(map(str,v[:2])) for v in src],'sinks':[list(map(str,v[:2])) for v in dst], 'V':len(U),'E':U.number_of_edges(),'K':K,'beta':U.number_of_edges()-len(U)+K,'degree':dict(sorted(Counter(dict(U.degree()).values()).items())), 'branches':sum(d>=3 for v,d in U.degree()),'crossings':len(cuts)//4,'rank':m.rank()}
 if m.rows==m.cols:result.update(det=int(m.det()),charpoly=str(m.charpoly().as_expr()),fixed=[[str(z) for z in v] for v in (m-sp.eye(m.rows)).nullspace()])
 return result

def main():
 parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--atlas',type=Path);parser.add_argument('--previous',type=Path);parser.add_argument('--out',type=Path,default=Path('rune_calculus_review.json'));args=parser.parse_args()
 layers,aetts=LAYERS,AETTS
 if args.atlas:
  d={node.targets[0].id:ast.literal_eval(node.value) for node in ast.parse(args.atlas.read_text()).body if isinstance(node,ast.Assign) and isinstance(node.targets[0],ast.Name) and node.targets[0].id in ('LAYERS','AETTS')}
  layers={k:d['LAYERS'][v] for k,v in zip('abcde',('T1','T2','C16','T1+T2','extension'))};aetts=d['AETTS']
 owner={q:c for c,edges in layers.items() for e in edges for q in atoms([e])};assert len(owner)==52
 runes={k:v for a in aetts for k,v in a.items()};E={k:atoms(v) for k,v in runes.items()};assert len(E)==24
 R={};old=json.loads(args.previous.read_text()) if args.previous else {}
 transforms={'I':lambda x,y:(x,y),'V':lambda x,y:(2-x,y),'H':lambda x,y:(x,3-y),'C':lambda x,y:(2-x,3-y)}
 for name,es in E.items():
  assert es<=owner.keys() and all(owner[e]!='e' for e in es)
  xs=[p[0] for e in es for p in e];xmin,xmax=min(xs),max(xs)
  assert {min(p[1] for e in es for p in e),max(p[1] for e in es for p in e)}=={0,3}
  syms=[];color_syms=[]
  for label,(sx,sy) in zip('IVHC',[(1,1),(-1,1),(1,-1),(-1,-1)]):
   f=lambda p:(p[0] if sx==1 else xmin+xmax-p[0],p[1] if sy==1 else 3-p[1]); im=map_edges(es,f)
   if im==es:
    syms.append(label)
    if all(owner[e]==owner[key(*map(f,e))] for e in es):color_syms.append(label)
  r=analyze(es,owner);r['bridge']=analyze(es,owner,True);r['strokes']=runes[name];r['colors']=dict(Counter(owner[e] for e in es));r['slopes']=dict(Counter('inf' if a[0]==b[0] else str((b[1]-a[1])/(b[0]-a[0])) for a,b in es));r['sym']=''.join(syms);r['color_sym']=''.join(color_syms)
  re=map_edges(es,lambda p:(p[0],3-p[1]));r['reflection_fits53']=re<=owner.keys() and all(owner[e]!='e' for e in re);r['reflection_color_edges']=all(owner[e]==owner.get(key((e[0][0],3-e[0][1]),(e[1][0],3-e[1][1]))) for e in es)
  if re<=owner.keys():
   rev=analyze(re,owner);r['reflected_matrix']=rev['matrix'];r['reflected_colors']=rev['color_paths'];
   # reflection fixes x, reverses y; map port order explicitly
   def flip(p):return [p[0],str(3-F(p[1]))]
   r['dual_matrix']=all(rev['matrix'][rev['sinks'].index(flip(s))][rev['sources'].index(flip(t))]==r['matrix'][j][i] for j,t in enumerate(r['sinks']) for i,s in enumerate(r['sources']))
   r['dual_colors']=all(rev['color_paths'][rev['sinks'].index(flip(s))][rev['sources'].index(flip(t))]==Counter({w[::-1]:v for w,v in r['color_paths'][j][i].items()}) for j,t in enumerate(r['sinks']) for i,s in enumerate(r['sources']))
  r['old_matrix']=old.get(name,{}).get('matrix');R[name]=r
 # inclusion with permitted horizontal integer translation and optional reflection, fixed height
 relations={};chains={}
 for mode in ('fixed','translated','reflected'):
  G=nx.DiGraph();G.add_nodes_from(E)
  for k,es in E.items():
   imgs=[es]
   if mode!='fixed':
    imgs=[]
    for sx,sy in ([(1,1)] if mode=='translated' else product((1,-1),repeat=2)):
     for dx in range(-2,5):
      f=lambda p:(sx*p[0]+dx,p[1] if sy==1 else 3-p[1]);im=map_edges(es,f)
      if all(0<=p[0]<=2 for e in im for p in e):imgs.append(im)
   for l,fs in E.items():
    if k!=l and any(im<fs for im in imgs):G.add_edge(k,l)
  assert nx.is_directed_acyclic_graph(G)
  T=nx.transitive_reduction(G);relations[mode]={'pairs':list(G.edges),'covers':list(T.edges),'isolated':list(nx.isolates(T))};chains[mode]=[p for s in T if T.in_degree(s)==0 for t in T if T.out_degree(t)==0 and s!=t for p in nx.all_simple_paths(T,s,t)]
 summary=[]
 for aett in aetts:
  names=list(aett);rs=[R[n] for n in names];coverage=set().union(*(E[n] for n in names));summary.append({'names':names,'color_totals':dict(sum((Counter(r['colors']) for r in rs),Counter())),'coverage':len(coverage),'coverage_colors':dict(Counter(owner[e] for e in coverage)),'dual':[n for n in names if R[n].get('dual_colors')],'C16':[n for n in names if R[n]['colors'].get('c')],'symmetry':sum(len(r['sym'])>1 for r in rs),'central':sum('C' in r['sym'] for r in rs),'vertical_sym':sum('V' in r['sym'] for r in rs),'vertical_stroke':sum('inf' in r['slopes'] for r in rs),'cycles':sum(r['beta']>0 for r in rs),'beta':sum(r['beta'] for r in rs),'square':sum('det'in r for r in rs),'unimodular':sum(abs(r.get('det',0))==1 for r in rs),'distinct_matrix':len({matrix_key(r['matrix']) for r in rs}),'distinct_color':len({json.dumps(r['color_paths'],sort_keys=True) for r in rs})})
 classes=defaultdict(list)
 for n,r in R.items():classes[matrix_key(r['matrix'])].append(n)
 # exact tests for binary feature distributions, Pearson-style sum of squares given equal groups
 def pvalue(counts):
  total=sum(counts);score=sum(x*x for x in counts);return sum(math.prod(math.comb(8,x) for x in v) for v in product(range(9),repeat=3) if sum(v)==total and sum(x*x for x in v)>=score)/math.comb(24,total)
 tests={k:pvalue([len(s[k]) if isinstance(s[k],list) else s[k] for s in summary]) for k in ('dual','C16','symmetry','central','vertical_sym','vertical_stroke','cycles','unimodular')}
 out={'source_blob':'bcfe5115023a547db9679ad49f29741599a5e990','runes':R,'aetts':summary,'classes':list(classes.values()),'color_classes':len({json.dumps(r['color_paths'],sort_keys=True) for r in R.values()}),'inclusion':relations,'chains':chains,'tests':tests}
 args.out.write_text(json.dumps(out,ensure_ascii=False,indent=2));
 for n,r in R.items():print(n,r['matrix'],r['bridge']['matrix'],r['colors'],r['sym'],r['color_sym'],r['K'],r['beta'],r['branches'],r.get('dual_colors'),r.get('det'), 'OLD',r['old_matrix'] if r['old_matrix']!=r['matrix'] else '-')
 print('SUMMARY',summary);print('CLASSES',list(classes.values()),out['color_classes']);print('TESTS',tests);print('INCLUSION',relations);print('CHAINS',chains)
if __name__=='__main__':main()
