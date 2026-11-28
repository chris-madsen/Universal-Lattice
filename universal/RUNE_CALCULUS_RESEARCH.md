# Rune Calculus: ports and 4D incidence audit

Research note, 2026-11-28. The reviewed rune atlas is preserved unchanged in
`render_futhark_atlas.py` (blob bcfe5115023a547db9679ad49f29741599a5e990).
The semantics below are experimental, not claims about the historical meanings
of the runes.

## Reproduce

From the repository root, with Python 3.10+ and matplotlib, numpy, networkx,
sympy installed:

```sh
python universal/render_futhark_atlas.py
python universal/rune_calculus_review.py --atlas universal/render_futhark_atlas.py --out universal/out/rune_calculus_review.json
python universal/audit_4d_crossings.py
```

The analysis script retains a frozen fallback snapshot of the reviewed atlas.
Use the explicit --atlas option when evaluating a changed glyph set; the
original source_blob field labels the reviewed baseline, not an arbitrary
subsequent version of that file. The 4D audit reads witness_parameters.json and
reports actual finite edge-pair intersections; it does not assign physical
edges to the canonical lattice strokes.

## Port contract (experimental)

* Orient every elementary segment by increasing y.
* Split at actual geometric intersections, including points outside the 15
  canonical nodes. In the alternate bridge model, separate the two pairs of
  straight-through arms at four-arm crossings.
* Inputs are used vertices of indegree zero; outputs are used vertices of
  outdegree zero. Order each set lexicographically by (x,y).
* Matrix rows correspond to outputs, columns to inputs; entries count paths.
* A port has an identity (rune instance, direction, ordinal), a coordinate, and
  a value type. A coordinate alone is not a globally unique port identifier.
* Operator values can be first-class in a host language. The current matrix
  model itself is first-order; higher-order operations require explicit
  operator types and evaluation/composition primitives.

The two intersection models give the same input/output port locations for
all 24 reviewed runes. Nine have ports away from their respective bottom/top
boundary. All ports are canonical support nodes.

Node indices by column: x=0: 0..4; x=1: 5..9; x=2: 10..14.
Within each column y=0,1,1.5,2,3 in that order.

| Rune | Inputs | Outputs |
|---|---|---|
| Fehu | 0 | 4,13,14 |
| Uruz | 0,10 | 4 |
| Thurisaz | 0 | 4 |
| Ansuz | 0,11,13 | 4 |
| Raidho | 0,10 | 4 |
| Kenaz | 10 | 14 |
| Gebo | 0,10 | 4,14 |
| Wunjo | 0 | 4 |
| Hagalaz | 0,10 | 4,14 |
| Nauthiz | 5,11 | 3,9 |
| Isa | 5 | 9 |
| Jera | 5,6 | 8,9 |
| Eihwaz | 5,13 | 1,9 |
| Perthro | 0,8,10 | 4,6,14 |
| Algiz | 5 | 4,9,14 |
| Sowilo | 0 | 14 |
| Tiwaz | 3,5,13 | 9 |
| Berkano | 0 | 4 |
| Ehwaz | 0,7,10 | 4,14 |
| Mannaz | 0,10 | 4,14 |
| Laguz | 0,13 | 4 |
| Ingwaz | 0,10 | 4,14 |
| Dagaz | 0,10 | 4,14 |
| Othala | 0,10 | 9 |

## 4D audit

The existing construction uses angular support (within 2 degrees) on a
canonical frame recovered approximately from a projected intersection cloud.
It does not prove a specific 4D finite edge lift for each canonical stroke.

For the H12 witness with 32 T1 edges, 32 T2 edges and 24 C16 edges,
the audit examined 3828 unordered edge pairs. 300 pairs have parallel or
collinear projected directions and are excluded from the transverse test;
2970 nonparallel projected line intersections are outside at least one finite
segment. Of the 558 remaining pairs, 312 have matching lifts within 1e-8,
and 246 have different lifts. All 234 strictly interior/interior projected
crossings have different lifts.

| Pair | Matching lifts | Different lifts |
|---|---:|---:|
| T1/T1 | 96 | 26 |
| T1/T2 | 0 | 116 |
| T1/C16 | 0 | 24 |
| T2/T2 | 96 | 20 |
| T2/C16 | 0 | 36 |
| C16/C16 | 120 | 24 |

These are pair counts, not counts of distinct planar intersection locations.

### Stronger exact obstruction for this witness

All points of a unit 16-cell edge have Euclidean norm <= 1, whereas every
point of an unscaled tesseract edge has norm >= sqrt(3), since three coordinates
are fixed at +/-1. Orthogonal rotations preserve these norms. Hence neither
tesseract 1-skeleton intersects the C16 1-skeleton.

For the T1/T2 pair, a rotated T2 edge varies in one of the two rotation
planes and has a fixed rotated square corner in the other plane. With angles
pi/8 and pi/4, neither coordinate of that fixed corner equals +/-1.
At least one coordinate of any T1 edge in that plane must be fixed at +/-1.
Thus the two 1-skeletons cannot intersect in 4D. This proof assumes the
centered, unscaled H12 witness, not arbitrary 24-cell realizations.

So direct 4D edge incidence cannot provide cross-layer signal mixing for this
particular witness. The angular readout deliberately constructs a new planar
arrangement. A junction semantics is a separate choice unless a richer lift
(e.g. faces, arrangement lines, explicit interaction maps) is supplied and
validated.

## Next research target

Introduce provenance records for projected edges (layer, source vertex IDs,
4D endpoints, projected endpoints), including affine line and finite-segment
distinctions. Compare them to each canonical stroke and node without assuming
that angular support implies spatial coincidence. Classify each candidate
junction as actual incidence, projection-only, ambiguous or unsupported.
Preserve separate geometry, incidence, and computational semantics.

The join/bridge choices in the current rune graph analysis remain
experimental and cannot be inferred merely from stroke colors.
