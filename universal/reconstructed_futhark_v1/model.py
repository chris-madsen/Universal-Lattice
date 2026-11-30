"""Finite reconstructed rune calculus. Generation never reads reference.json."""
from fractions import Fraction as F
from itertools import product,combinations
from functools import lru_cache
from pathlib import Path
from math import prod,lcm
import json
import mpmath as mp
ROOT=Path(__file__).resolve().parent
PARAM=json.loads((ROOT/'parameters.json').read_text())
P=[[F(v) for v in r] for r in PARAM['projection']]; scales=PARAM['scales']; L=[tuple(e) for e in PARAM['segments']]
N=[(F(x-1),y-F(3,2)) for x,y in product(range(3),map(F,['0','1','3/2','2','3']))]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def cross(a,b):return a[0]*b[1]-a[1]*b[0]
def atoms(e):
 a,b=e;d=sub(N[b],N[a]);ids=[i for i in range(15) if cross(d,sub(N[i],N[a]))==0 and 0<=dot(sub(N[i],N[a]),d)<=dot(d,d)];ids.sort(key=lambda i:dot(sub(N[i],N[a]),d));return {tuple(sorted(v)) for v in zip(ids,ids[1:])}
E=sorted(set.union(*(atoms(e) for e in L)));tri=[(a,b,c) for a,b,c in combinations(range(15),3) if {(a,b),(a,c),(b,c)}<=set(E) and cross(sub(N[b],N[a]),sub(N[c],N[a]))!=0];assert (len(L),len(E),len(tri))==(53,50,42)
def mask(bs):return sum(int(b)<<i for i,b in enumerate(bs))
def xor(xs):
 r=0
 for x in xs:r^=x
 return r
def qmul(a,b):
 # doubled unit quaternion representation
 w,x,y,z=a;v,i,j,k=b;t=(w*v-x*i-y*j-z*k,w*i+x*v+y*k-z*j,w*j-x*k+y*v+z*i,w*k+x*j-y*i+z*v);assert all(ti%2==0 for ti in t);return tuple(ti//2 for ti in t)
def conj(a):return (a[0],-a[1],-a[2],-a[3])
A=[q for q in product((-1,1),repeat=4) if prod(q)==1];B=[q for q in product((-1,1),repeat=4) if prod(q)==-1];g=(-1,-1,-1,-1);one=(2,0,0,0);J=(0,0,2,0)
mons=[k for n in range(4) for k in combinations(range(3),n)];W=[[prod(q[i] for i in m) for m in mons] for q in B];terms=PARAM['field_terms'];cf=list(map(F,PARAM['field_coefficients']));assert len(cf)==4*len(terms)+96
@lru_cache(None)
def relative(a,b):
 x,y=B[a],A[b];y=(y[0],y[3],y[2],y[1]) if x[0]>0 and x[1]<0 else y
 return qmul(conj(y),x)
def score(s,p,a,b):
 z=relative(a,b);q=-dot(z,P[1])**2/4
 o=sum(W[s][i]*W[a][j]*(-1)**(p*k)*dot(z,cf[4*n:4*n+4]) for n,(i,j,k) in enumerate(terms));off=4*len(terms)
 t=cf[off+2*s+p]+cf[off+16+8*s+a]+cf[off+80+8*p+a]
 return q+o-t

def latent(s):
 x,y,z=B[s][:3];return (1-x)*(1-y*z)//4

def seed(s):
 v=[score(s,p,a,b) for p,a,b in product(range(2),range(8),range(8))];assert all(v)
 m=[mask([x>0 for x in v[p*64:(p+1)*64]]) for p in range(2)]
 assert all(((x>>(8*a))&255).bit_count()%2==0 for x in m for a in range(8))
 return [6*latent(s),*m],min(map(abs,v))

def geometry(dps=80):
 # classification from fixed geometry, not atlas; two inherited scales
 mp.mp.dps=dps;pp=[[mp.mpf(v.numerator)/v.denominator for v in r] for r in P];nn=[tuple(mp.mpf(v.numerator)/v.denominator for v in n) for n in N];cs=mp.cos(mp.pi/24);sn=mp.sin(mp.pi/24)
 def physical(q):
  if max(map(abs,q))==2:
   j=qmul(q,J);return tuple((cs*x+sn*y)/2 for x,y in zip(q,j))
  return tuple(map(mp.mpf,q))
 md=mp.inf
 def contain(q):
  nonlocal md
  bits=[]
  for a,b,c in tri:
   v=[cross(sub(nn[y],nn[x]),sub(q,nn[x])) for x,y in ((a,b),(b,c),(c,a))];md=min(md,*map(abs,v));assert all(v);bits.append(min(v)>0 or max(v)<0)
  return mask(bits)
 out=[]
 for a,b in product(B,A):
  phase=[]
  for _ in range(2):
   a,b=qmul(a,g),qmul(b,g);m=[(x+y)/2 for x,y in zip(physical(a),physical(b))];phase.append([dot(row,m) for row in pp])
  out.append([tuple(contain([x/mp.mpf(v) for x,v in zip(q,sc)]) for q in phase) for sc in scales])
 return out,str(md)

es=[mask([e in {(a,b),(a,c),(b,c)} for a,b,c in tri]) for e in E]
def syndrome(v):return xor(es[i] for i in range(50) if v>>i&1)

def decoder():
 weights=[]
 for a,b in E:
  x,y=N[a],N[b];d=sub(y,x);weights.append(1-dot(x,d)*dot(y,d)/dot(d,d))
 scale=lcm(*(w.denominator for w in weights));iw=[int(w*scale) for w in weights];assert min(iw)>0
 cuts=[mask([((c>>a)^(c>>b))&1 for a,b in E]) for c in range(0,1<<15,2)];assert len(set(cuts))==16384 and all(syndrome(c)==0 for c in cuts)
 wt=[[sum(iw[10*j+k] for k in range(10) if v>>k&1) for v in range(1024)] for j in range(5)]
 def energy(v):return sum(wt[j][(v>>(10*j))&1023] for j in range(5))
 basis={}
 for i,t in enumerate(es):
  u=1<<i
  while t:
   k=t.bit_length()-1
   if k not in basis:basis[k]=(t,u);break
   v,w=basis[k];t^=v;u^=w
 assert len(basis)==36
 @lru_cache(None)
 def decode(t):
  orig=t;v=0
  for k in sorted(basis,reverse=True):
   if t>>k&1:w,u=basis[k];t^=w;v^=u
  assert t==0
  (e1,m),(e2,_)=sorted((energy(v^c),v^c) for c in cuts)[:2];assert e2>e1 and syndrome(m)==orig
  return m,F(e2-e1,scale)
 return decode

def order(q):return sum(F(c)*prod(q[i] for i in m) for m,c in PARAM['order_terms'])

def generate():
 coords,margin=geometry();coords2,_=geometry(100);assert coords==coords2
 decode=decoder();result=[];score_margin=None
 for s in range(8):
  m,sm=seed(s);score_margin=sm if score_margin is None else min(score_margin,sm);q=B[s]
  for p in range(3):
   syn=[xor((0,*coords[i][f])[(p+j)%3] for j,v in enumerate(m) for i in range(64) if v>>i&1) for f in range(2)]
   d=[decode(t) for t in syn];assert d[0][0]==d[1][0]
   result.append({'state':s,'phase':p,'q2':q,'order_score':str(order(q)),'syndromes':syn,'mask':d[0][0],'gaps':[str(v[1]) for v in d],'edges':[E[i] for i in range(50) if d[0][0]>>i&1]});q=qmul(q,g)
 result.sort(key=lambda x:F(x['order_score']));assert len({x['mask'] for x in result})==len({tuple(x['q2']) for x in result})==24
 assert all(F(a['order_score'])<F(b['order_score']) for a,b in zip(result,result[1:]))
 for i,x in enumerate(result):x.update(index=i+1,aett=i//8+1,part='identity' if tuple(x['q2'])==one else 'Q8_nonidentity' if max(map(abs,x['q2']))==2 else 'tesseract')
 return {'states':result,'min_score_margin':str(score_margin),'min_midpoint_determinant':margin,'min_decode_gap':str(min(F(g) for x in result for g in x['gaps'])),'nonzero_field_coefficients':sum(map(bool,cf)),'order_coefficients':len(PARAM['order_terms'])}

if __name__=='__main__':
 out=generate();(ROOT/'generated.json').write_text(json.dumps(out,indent=2));print({k:v for k,v in out.items() if k!='states'})
