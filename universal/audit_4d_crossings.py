"""Audit actual finite 4D edge intersections under the H12 witness projection.
This does not assign physical edges to canonical rune strokes: H12 support is
angular, not a segment-by-segment lift. All tests are numerical, not exact.
"""
from itertools import product, combinations
from pathlib import Path
import argparse
import json
from collections import Counter, defaultdict
import numpy as np

EPS = 1e-8


def vertices_edges(kind):
    if kind == 'T':
        vertices = np.array(list(product((-1., 1.), repeat=4)))
        edges = [(i,j) for i,j in combinations(range(len(vertices)),2)
                 if np.count_nonzero(vertices[i] != vertices[j]) == 1]
    elif kind == '16':
        vertices = np.array([s*v for v in np.eye(4) for s in (-1.,1.)])
        edges = [(i,j) for i,j in combinations(range(len(vertices)),2)
                 if not np.array_equal(vertices[i], -vertices[j])]
    else:
        raise ValueError(f'Unsupported polytope: {kind}')
    return vertices, edges


def rotate(vertices, spec):
    R = np.eye(4)
    for (i,j), k in zip(spec['plane_decomposition'], spec['ratio'], strict=True):
        theta = np.deg2rad(spec['base_angle_deg'] * k)
        c,s = np.cos(theta), np.sin(theta)
        A = np.eye(4)
        A[i,i] = A[j,j] = c
        A[i,j], A[j,i] = -s,s
        R = R @ A
    return vertices @ R.T


def audit(witness):
    leader, cell = witness['leader_spec'], witness['approved_c16_spec']
    if leader['source_pair'] != ['T','T'] or cell['source_name'] != '16' or cell['orientation_seed_idx'] != 0:
        raise ValueError('This audit supports the fixed H12 T-T-C16 identity-orientation witness only')
    P = np.asarray(witness['projection_matrix_rows'], dtype=float)
    assert P.shape == (2,4) and np.linalg.matrix_rank(P) == 2
    t, te = vertices_edges('T')
    c, ce = vertices_edges('16')
    edges = [(name,i,j,v[i],v[j]) for name,v,es in
             [('T1',t,te),('T2',rotate(t,leader),te),('C16',rotate(c,cell),ce)] for i,j in es]
    rows = []
    excluded = Counter()
    for (la,i,j,a,b),(lb,k,l,c,d) in combinations(edges,2):
        p,q,r,s = (P @ v for v in (a,b,c,d))
        A = np.column_stack((q-p,r-s))
        if abs(np.linalg.det(A)) <= EPS:
            excluded['parallel_or_collinear_projection'] += 1
            continue
        u,v = np.linalg.solve(A,r-p)
        if not (-EPS <= u <= 1+EPS and -EPS <= v <= 1+EPS):
            excluded['outside_finite_segments'] += 1
            continue
        x = a+u*(b-a)
        y = c+v*(d-c)
        gap = float(np.linalg.norm(x-y))
        interior = bool(EPS < u < 1-EPS and EPS < v < 1-EPS)
        rows.append({'edges':[[la,i,j],[lb,k,l]],'parameters':[float(u),float(v)],
                     'point2':(P@x).tolist(),'lifts4':[x.tolist(),y.tolist()],
                     'distance4':gap,'same_point4':gap<=EPS,'interior_both':interior})
    by_layer = defaultdict(Counter)
    for row in rows:
        key = '/'.join(e[0] for e in row['edges'])
        kind = ('interior' if row['interior_both'] else 'endpoint') + ('_same4' if row['same_point4'] else '_different4')
        by_layer[key][kind] += 1
    return {'scope':'nonparallel finite projected edge pairs, not unique intersection points or rune junctions',
            'tolerance':EPS,'edge_counts':dict(Counter(e[0] for e in edges)),
            'candidate_pair_count':len(edges)*(len(edges)-1)//2,'excluded':dict(excluded),
            'intersection_pairs':len(rows),'by_layer':{k:dict(v) for k,v in by_layer.items()},
            'pairs':rows}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--witness',type=Path,default=Path(__file__).parent/'out'/'witness_parameters.json')
    parser.add_argument('--out',type=Path,default=Path(__file__).parent/'out'/'4d_crossing_audit.json')
    args=parser.parse_args()
    result=audit(json.loads(args.witness.read_text()))
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='pairs'},indent=2))


if __name__=='__main__':
    main()
