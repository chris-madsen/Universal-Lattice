"""Selection and order audit for reviewed atlas; exact small-stroke census and permutation tests.
Run with Python 3 and a C++17 compiler; uses rune_calculus_review.py.
"""
import itertools as it, collections as co, json, math, random, subprocess, pathlib, tempfile, argparse
import rune_calculus_review as r
P=pathlib.Path(__file__).parent

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--out',type=pathlib.Path,default=P/'rune_selection_audit.json');ap.add_argument('--trials',type=int,default=30000); args=ap.parse_args()
 owner={q:c for c,edges in r.LAYERS.items() if c!='e' for e in edges for q in r.atoms([e])}; E=sorted(owner); ix={e:i for i,e in enumerate(E)}
 mask=lambda es:sum(1<<ix[e] for e in es)
 spans=[(a,b) for a,b in it.combinations(range(15),2) if r.N[a][1]!=r.N[b][1] and r.atoms([(a,b)])<=owner.keys()]; si={e:i for i,e in enumerate(spans)}
 es=[r.atoms([s]) for s in spans]; coords=[tuple(r.N[i] for i in s) for s in spans]; bits=[mask(e) for e in es]; cm=[mask([e for e in E if owner[e]==c]) for c in 'abcd'];
 def maxsp(e):
  st=[i for i,s in enumerate(es) if s<=e];return [i for i in st if not any(es[i]<es[j] for j in st)]
 names=[n for a in r.AETTS for n in a]; shapes=[r.atoms(a[n]) for a in r.AETTS for n in a]; ms=[maxsp(e) for e in shapes]; stats=[r.analyze(e,owner) for e in shapes]
 def transform(s, sx,sy,c):
  q=[(p[0] if sx==1 else c-p[0],p[1] if sy==1 else 3-p[1]) for p in s]
  if any(p not in r.N for p in q):return -1
  return si.get(tuple(sorted(r.N.index(p) for p in q)),-1)
 points={}; pairs=[]
 for i,a in enumerate(coords):
  row=[]
  for j,b in enumerate(coords):
   if i==j:row.append(-1);continue
   collinear=all(r.cross(r.sub(a[1],a[0]),r.sub(p,a[0]))==0 for p in b)
   if collinear:
    touch=any(r.on(p,*b) for p in a) or any(r.on(p,*a) for p in b)
    row.append(-2 if touch else -1)
   else:
    p=r.intersection(a,b)
    row.append(points.setdefault(p,len(points)) if p is not None else -1)
  pairs.append(row)
 # full height, exact stroke count, component count, width, symmetry mask, beta, color counts.
 def sig(ids):
  s=set(ids);low=min(p[0] for i in ids for p in coords[i]);high=max(p[0] for i in ids for p in coords[i]);c=int(low+high)
  sym=sum(1<<j for j,(sx,sy) in enumerate([(-1,1),(1,-1),(-1,-1)]) if {transform(coords[i],sx,sy,c) for i in s}==s)
  return [len(ids),int(high-low),sym]
 rec=[]
 for n,ids,e,st in zip(names,ms,shapes,stats):
  k,w,s=sig(ids);rec.append({'name':n,'strokes':k,'width':w,'sym':s,'components':st['K'],'beta':st['beta'],'colors':[sum(owner[q]==c for q in e) for c in 'abcd'],'vertical':any(a[0]==b[0] for a,b in e),'span_ids':ids})
 with tempfile.TemporaryDirectory() as d:
  d=pathlib.Path(d); data=[str(len(spans)),' '.join(map(str,cm))]
  for i,s in enumerate(coords):
   data.append(' '.join(map(str,[bits[i],int(min(p[0] for p in s)),int(max(p[0] for p in s)),int(any(p[1]==0 for p in s)),int(any(p[1]==3 for p in s)),int(s[0][0]==s[1][0])]+[transform(s,sx,sy,c) for c in range(5) for sx,sy in [(-1,1),(1,-1),(-1,-1)]])))
  data.extend(' '.join(map(str,row)) for row in pairs)
  data.append(str(len(rec)))
  for a in rec:data.append(' '.join(map(str,[a['strokes'],a['width'],a['sym'],a['components'],a['beta'],int(a['vertical']),*a['colors']])))
  subprocess.run(['g++','-O3','-std=c++17',str(P/'rune_selection_census.cpp'),'-o',str(d/'census')],check=True)
  census=subprocess.run([str(d/'census')],input='\n'.join(data)+'\n',text=True,capture_output=True,check=True).stdout.splitlines()
 rows=[]; matches=[]
 for line in census:
  v=line.split()
  if v[0]=='R':rows.append(dict(zip(['k','components','width','total','symmetric','vertical','C16','cyclic','central','vertical_sym'],map(int,v[1:]))))
  else:matches.append(int(v[2]))
 assert len(matches)==24 and min(matches)>=1
 for a,n in zip(rec,matches):a['exact_feature_matches']=n
 # Exact null: permutation of the 24 fixed glyphs across labelled groups of 8.
 features={'vertical':[int(a['vertical']) for a in rec],'symmetry':[int(bool(a['sym'])) for a in rec],'central':[int(bool(a['sym']&4)) for a in rec],'vertical_sym':[int(bool(a['sym']&1)) for a in rec],'C16':[int(a['colors'][2]>0) for a in rec],'cycle':[int(a['beta']>0) for a in rec]}
 group_tests={}
 for f,vs in features.items():
  counts=[sum(vs[i:i+8]) for i in (0,8,16)];t=sum(vs);den=math.comb(24,t);sc=sum(x*x for x in counts); dist=[(x,math.prod(math.comb(8,j) for j in x)) for x in it.product(range(9),repeat=3) if sum(x)==t];group_tests[f]={'counts':counts,'exact':math.prod(math.comb(8,j) for j in counts)/den,'dispersion_upper':sum(v for x,v in dist if sum(j*j for j in x)>=sc)/den}
 # Distances modulo translations/reflections; exact Jaccard on normalized atomic edges.
 def images(e):
  for sx,sy in it.product((1,-1),repeat=2):
   for dx in range(-2,5):
    z=r.map_edges(e,lambda p:(sx*p[0]+dx,p[1] if sy==1 else 3-p[1]))
    if all(0<=p[0]<=2 for q in z for p in q):yield z
 imgs=[list(images(e)) for e in shapes]
 dist=[[min(1-len(a&b)/len(a|b) for a in imgs[i]) for b in shapes] for i in range(24)]
 def order_metrics(order):
  adj=[(order[i],order[i+1]) for i in range(23) if i%8!=7]; col=[(order[i],order[i+8]) for i in range(16)]
  return [sum(dist[i][j] for i,j in adj)/len(adj),sum(dist[i][j] for i,j in col)/len(col)]
 observed=order_metrics(list(range(24)));rng=random.Random(20261128); null=[[],[]]
 for _ in range(args.trials):
  order=list(range(24))
  for i in (0,8,16):v=order[i:i+8];rng.shuffle(v);order[i:i+8]=v
  for j,v in enumerate(order_metrics(order)):null[j].append(v)
 order_tests=[{'observed':v,'null_mean':sum(n)/len(n),'p_lower':(1+sum(x<=v+1e-12 for x in n))/(1+len(n)),'p_upper':(1+sum(x>=v-1e-12 for x in n))/(1+len(n))} for v,n in zip(observed,null)]
 # Baseline expected feature frequencies, matched to actual k, K and width.
 baseline={}
 for label in ('symmetric','vertical','C16','cyclic','central','vertical_sym'):
  probs=[]
  for a in rec:
   q=next(x for x in rows if (x['k'],x['components'],x['width'])==(a['strokes'],a['components'],a['width']));probs.append(q[label]/q['total'])
  obs=sum({'symmetric':bool(a['sym']),'vertical':a['vertical'],'C16':a['colors'][2]>0,'cyclic':a['beta']>0,'central':bool(a['sym']&4),'vertical_sym':bool(a['sym']&1)}[label] for a in rec)
  dp=[1.0]
  for p in probs:
   v=[0.]*(len(dp)+1)
   for i,z in enumerate(dp):v[i]+=z*(1-p);v[i+1]+=z*p
   dp=v
  baseline[label]={'observed':obs,'expected':sum(probs),'p_upper':sum(dp[obs:]),'p_lower':sum(dp[:obs+1]),'per_rune_probabilities':probs}
 # Joint grouping constraints on the same 24 fixed glyphs.
 a={i for i,x in enumerate(rec) if not x['colors'][2]};b={i for i,x in enumerate(rec) if x['sym'] and x['beta']==0}; count=balanced=0
 for g in it.combinations(sorted(a),8):
  h=b-set(g)
  if len(h)>=8:
   count+=math.comb(len(h),8)
   if sum(rec[i]['vertical'] for i in g)==6:
    balanced+=sum(sum(rec[i]['vertical'] for i in gg)==6 for gg in it.combinations(sorted(h),8))
 partitions={'all':math.comb(24,8)*math.comb(16,8),'I_no_C16_II_symmetric_acyclic':count,'plus_6_vertical_each':balanced}
 def group_distance(order):return sum(dist[i][j] for k in (0,8,16) for i,j in it.combinations(order[k:k+8],2))/84
 gd=group_distance(list(range(24)));rng=random.Random(20261128);q=list(range(24));gn=[]
 for _ in range(args.trials):rng.shuffle(q);gn.append(group_distance(q))
 grouping_distance={'observed':gd,'null_mean':sum(gn)/len(gn),'p_lower':(1+sum(x<=gd+1e-12 for x in gn))/(len(gn)+1)}
 variants={}
 for label,swap in [('modern',None),('Kylver_pair_order',(12,13)),('Vadstena_pair_order',(22,23))]:
  q=list(range(24))
  if swap:i,j=swap;q[i],q[j]=q[j],q[i]
  variants[label]=order_metrics(q)
 lattice_sym={}
 for ext in (False,True):
  o={e:k for k,v in r.LAYERS.items() if ext or k!='e' for e in r.atoms(v)}
  lattice_sym[str(55 if ext else 53)]={}
  for label,sx,sy in [('I',1,1),('V',-1,1),('H',1,-1),('C',-1,-1)]:
   t=lambda p:(p[0] if sx==1 else 2-p[0],p[1] if sy==1 else 3-p[1]); im={r.key(t(a),t(b)) for a,b in o}
   lattice_sym[str(55 if ext else 53)][label]={'geometry':im==o.keys(),'colors':all(o.get(r.key(t(a),t(b)))==v for (a,b),v in o.items())}
 low={e for e in E if any(p[1]==0 for p in e)};high={e for e in E if any(p[1]==3 for p in e)};full=2**len(E)-2**(len(E)-len(low))-2**(len(E)-len(high))+2**(len(E)-len(low|high))
 result={'atomic_edges':len(E),'maximal_stroke_candidates':len(spans),'full_height_arbitrary_subsets':full,'census':rows,'runes':rec,'matched_baseline':baseline,'group_tests':group_tests,'order_tests':dict(zip(['within_aett_adjacent','adjacent_aetts_same_column'],order_tests)),'trials':args.trials,'span_catalog':spans,'partitions':partitions,'grouping_distance':grouping_distance,'historical_pair_order_sensitivity':variants,'lattice_symmetry':lattice_sym}
 args.out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:v for k,v in result.items() if k not in ('census','span_catalog','runes')},indent=2));print('runes:',[(a['name'],a['strokes'],a['exact_feature_matches']) for a in rec]);print('counts:',{k:sum(x['total'] for x in rows if x['k']==k and x['components']==1) for k in range(1,6)})
if __name__=='__main__':main()
