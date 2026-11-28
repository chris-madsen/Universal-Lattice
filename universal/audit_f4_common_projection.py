"""Common orthographic projection of both canonical F4 root shells.
Reuses the original H12 readout and intersection-cloud functions.
This proves numerical support/embedding, not exact edge incidence.
Run from the root: python universal/audit_f4_common_projection.py
"""
from itertools import product, combinations
from pathlib import Path
from fractions import Fraction
import json
import math
import numpy as np
import build_universal_from_2T_plus_16 as b

SHORT = np.array([s*v for v in np.eye(4) for s in (-1,1)] +
                 [np.array(v)/2 for v in product((-1,1), repeat=4)])
LONG = np.array([s*np.eye(4)[i]+t*np.eye(4)[j]
                 for i,j in combinations(range(4),2) for s,t in product((-1,1),repeat=2)])
SHELLS = (SHORT, LONG)
EDGES = [[(i,j) for i,j in combinations(range(24),2)
          if np.isclose(np.sum((v[i]-v[j])**2),d)]
         for v,d in zip(SHELLS,(1,2))]
WITNESSES = {
    "angular_margin": [[-0.8408469960238453,-0.2123030776690717,0.2079950662461274,0.4523735015528483],
                       [0.035908700093346,0.2874791272415066,0.9300569272093729,-0.2259655478340162]],
    "improved_line_incidence": [[-0.15248577962819224,0.034436527907879995,0.615220065224243,0.7727007725519047],
                                [0.2649504696456606,-0.9417108500958132,-0.10565669385303644,0.17837765131991817]],
}

def evaluate(rows, old):
    p=b.qr_projection(rows)
    assert np.allclose(p@p.T,np.eye(2),atol=1e-12)
    fam=[b.projected_family_angles(b.unique_line_representatives(v),p) for v in SHELLS]
    ss=[b.segments_from_family_angles(x,tol=2) for x in fam]
    union=ss[0]|ss[1]
    combined=b.projected_family_angles(b.unique_line_representatives(np.vstack(SHELLS)),p)
    uc=b.segments_from_family_angles(combined,tol=2)
    v=[s@p.T for s in SHELLS]
    cloud,_,lines=b.intersection_cloud(v[0],v[1],np.empty((0,2)),EDGES[0],EDGES[1],[])
    xs,ys=b.snap_levels_from_cloud(cloud)
    grid=np.array(list(product(xs,ys)))
    ds=[min(math.dist(x,c) for c in cloud) for x in grid]
    ls=np.array(lines)
    residual=np.abs(grid@ls[:,:2].T+ls[:,2])
    err={e:float(np.maximum(residual[e[0]],residual[e[1]]).min()) for e in sorted(old)}
    tol=.1*math.sqrt(2)
    target=sorted({b.orientation_deg_by_points(b.CANONICAL_NODES[i],b.CANONICAL_NODES[j]) for i,j in old})
    possible=b.segments_from_family_angles([i/2 for i in range(360)],tol=2)
    unwanted=sorted({b.orientation_deg_by_points(b.CANONICAL_NODES[i],b.CANONICAL_NODES[j]) for i,j in possible-old}-set(target))
    assert union==uc==old
    assert sum(d<=tol for d in ds)==15
    return dict(projection=p.tolist(),shell_segments=[sorted(x) for x in ss],
                shell_counts=list(map(len,ss)),overlap=len(ss[0]&ss[1]),
                union=len(union),missing=sorted(old-union),extra=sorted(union-old),
                combined_missing=sorted(old-uc),combined_extra=sorted(uc-old),
                max_angle_error=max(min(b.circular_distance_deg(a,f) for f in sum(fam,[])) for a in target),
                min_unwanted_angle_error=min(min(b.circular_distance_deg(a,f) for f in sum(fam,[])) for a in unwanted),
                cloud_points=len(cloud),line_count=len(lines),x_levels=xs,y_levels=ys,
                node_distances=ds,max_node_distance=max(ds),radius_scaled_tolerance=tol,
                node_hits_scaled=sum(d<=tol for d in ds),
                exact_line_hits=sum(e<=1e-8 for e in err.values()),
                approx_line_hits=sum(e<=tol for e in err.values()),
                max_line_endpoint_residual=max(err.values()),
                line_endpoint_residuals={str(k):v for k,v in err.items()})

def main():
    old={(x["a"],x["b"]) for x in json.loads((b.OUT/"segments.json").read_text())["segments"]}
    assert len(SHORT)==len(LONG)==24 and list(map(len,EDGES))==[96,96]
    results={name:evaluate(rows,old) for name,rows in WITNESSES.items()}
    # Exact angular support with an anisotropically scaled linear readout.
    p=np.array([[1,3,0,0],[0,0,1,2]])
    slopes={Fraction(int(y),int(x)) if x else None
            for x,y in (2*np.vstack(SHELLS)@p.T).astype(int) if x or y}
    exact=set()
    for i,j in combinations(range(15),2):
        a,c=b.CANONICAL_NODES[i],b.CANONICAL_NODES[j]
        if b.has_intermediate_collinear_point(a,c) and (i,j) not in b.TARGET_SEGMENTS: continue
        x,y=map(Fraction,a);X,Y=map(Fraction,c)
        if (None if x==X else (Y-y)/(X-x)) in slopes: exact.add((i,j))
    assert old<=exact
    results["exact_linear_readout"]=dict(matrix=p.tolist(),slopes=sorted(map(str,slopes)),
                                          count=len(exact),missing=sorted(old-exact),extra=sorted(exact-old))
    path=b.OUT/"f4_common_projection_audit.json"
    path.write_text(json.dumps(results,indent=2)+"\n")
    print(path)

if __name__=="__main__": main()
