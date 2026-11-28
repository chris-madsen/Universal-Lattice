"""Compare the H12 witness with the 8+16 vertex decomposition.

Use the existing builder's direction clustering, segment readout, intersection
cloud and level recovery. No new lattice is declared: direction support and
node embedding are reported separately. Radius-scaled tolerances use the
tesseract circumradius as reference (H12 radius 2, tolerance 0.2).
"""
from pathlib import Path
import json
import math
import numpy as np
import build_universal_from_2T_plus_16 as b

ROOT = Path(__file__).resolve().parent


def run():
    witness = json.loads((ROOT / "out/witness_parameters.json").read_text())
    reference = json.loads((ROOT / "out/segments.json").read_text())
    old = {(x["a"], x["b"]) for x in reference["segments"]}
    P = np.asarray(witness["projection_matrix_rows"])
    T, te = b.source_polytope("T")
    C, ce = b.source_polytope("16")
    rot = b.double_rotation_matrix(1, math.radians(7.5), math.radians(7.5))
    empty = np.empty((0, 2))

    def support(v, e, core):
        dirs = b.edge_direction_vectors(v, e)
        if core:
            dirs = b.unique_line_representatives([*dirs, *v])
        return b.segments_from_family_angles(b.projected_family_angles(dirs, P), tol=2)

    def evaluate(name, t, c, t_core=False, c_core=True):
        st, sc = support(t, te, t_core), support(c, ce, c_core)
        union = st | sc
        cloud, raw, lines = b.intersection_cloud(t @ P.T, c @ P.T, empty, te, ce, [])
        xs, ys = b.snap_levels_from_cloud(cloud)
        distances = [min(math.dist((x,y), p) for p in cloud) for x in xs for y in ys]
        radius = float(np.linalg.norm(t[0]))
        return dict(name=name, t_count=len(st), c_count=len(sc), overlap=len(st & sc),
                    segment_count=len(union), missing=sorted(old-union), extra=sorted(union-old),
                    t_segments=sorted(st), c_segments=sorted(sc),
                    cloud=len(cloud), line_count=len(lines), x_levels=xs, y_levels=ys,
                    max_distance=max(distances), distances=distances,
                    hits_absolute=sum(d<=.2 for d in distances),
                    radius_scaled_tolerance=.1*radius,
                    hits_scaled=sum(d<=.1*radius for d in distances))

    cases = [
        evaluate("canonical_edges", T, 2*C, False, False),
        evaluate("canonical_core_both", T, 2*C, True, True),
        evaluate("H12_pair_edges", T, C@rot.T, False, False),
        evaluate("H12_pair_core16", T, C@rot.T),
        evaluate("H12_pair_core_both", T, C@rot.T, True, True),
        evaluate("H12_pair_equal_radius2", T, 2*C@rot.T),
        evaluate("H12_pair_equal_radius1", T/2, C@rot.T),
    ]
    assert cases[3]["segment_count"] == 53 and not cases[3]["missing"] and not cases[3]["extra"]
    assert (cases[3]["t_count"], cases[3]["c_count"], cases[3]["overlap"]) == (25,28,0)
    assert cases[4]["extra"] == [(0,9),(5,14)]
    assert cases[5]["hits_scaled"] == cases[6]["hits_scaled"] == 13
    out = ROOT / "out" / "eight_sixteen_audit.json"
    out.write_text(json.dumps(cases, indent=2) + "\n")
    print(out)


if __name__ == "__main__":
    run()
