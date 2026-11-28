"""Follow-up: exact algebraic projection, Weyl stabilizer, and triality obstructions.
Run: python universal/audit_f4_triality.py
Uses the existing common-projection audit and the reviewed glyph snapshot.
"""
from collections import deque
from pathlib import Path
import json
import math
import numpy as np
from audit_f4_common_projection import evaluate, WITNESSES, b
from rune_calculus_review import AETTS, atoms, map_edges

X = np.array([-3, 0, 12, 13], dtype=np.int64)
Y = np.array([5, -17, -2, 3], dtype=np.int64)
ALGEBRAIC = np.array([X / math.sqrt(322), Y / math.sqrt(327)])


def weyl_group():
    # Matrices stored as twice the actual Weyl matrices, hence exact integers.
    e = np.eye(4, dtype=np.int64)
    roots = (e[1]-e[2], e[2]-e[3], e[3], e[0]-e[1]-e[2]-e[3])
    generators = [2*e - 4*np.outer(r,r)//(r@r) for r in roots]
    I = 2*e
    group = {tuple(I.ravel()): I}
    queue = deque([I])
    while queue:
        g = queue.popleft()
        for s in generators:
            h = g@s
            assert not (h%2).any()
            h = h//2
            key = tuple(h.ravel())
            if key not in group:
                group[key] = h
                queue.append(h)
    assert len(group) == 1152
    return list(group.values())


def mixed_counts(report):
    s,l = [set(map(tuple, es)) for es in report['shell_segments']]
    return [sum(not(set(es)<=s or set(es)<=l) for es in group.values())
            for group in AETTS]


def main():
    old = {(x["a"],x["b"]) for x in json.loads((b.OUT/"segments.json").read_text())["segments"]}
    assert X@Y == 0 and X@X == 322 and Y@Y == 327
    baseline = evaluate(WITNESSES["angular_margin"], old)
    algebraic = evaluate(ALGEBRAIC, old)
    assert mixed_counts(baseline) == [5,5,5]
    assert mixed_counts(algebraic) == [0,4,7]
    # K is the orthogonal projector times 322*327.
    K = 327*np.outer(X,X) + 322*np.outer(Y,Y)
    G = weyl_group()
    stabilizer = [g for g in G if np.array_equal(g@K,K@g)]
    assert len(stabilizer) == 2
    assert all(np.array_equal(g,2*np.eye(4)) or np.array_equal(g,-2*np.eye(4))
               for g in stabilizer)
    # A geometric half-turn is not the fixed-point-free sign action on Hurwitz units.
    shapes = {name: atoms(es) for aett in AETTS for name,es in aett.items()}
    rotated = {n:map_edges(es,lambda p:(2-p[0],3-p[1])) for n,es in shapes.items()}
    fixed = [n for n in shapes if rotated[n]==shapes[n]]
    pairs = [(n,m) for n in shapes for m in shapes if n!=m and rotated[n]==shapes[m]]
    assert len(fixed)==9 and not pairs
    short = set(map(tuple,baseline["shell_segments"][0]))
    no_short = [n for g in AETTS for n,es in g.items() if not set(es)&short]
    assert len(no_short)==7
    result = dict(algebraic=algebraic, baseline_mixed=mixed_counts(baseline),
                  algebraic_mixed=mixed_counts(algebraic), weyl_order=len(G),
                  stabilizer=[(g/2).tolist() for g in stabilizer],
                  halfturn_fixed=fixed, halfturn_distinct_pairs=pairs,
                  no_short_supported_edge=no_short)
    path=b.OUT/"f4_triality_audit.json"
    path.write_text(json.dumps(result,indent=2)+"\n")
    print(path)


if __name__=="__main__":
    main()
