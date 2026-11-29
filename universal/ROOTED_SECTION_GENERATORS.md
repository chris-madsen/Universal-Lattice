# Rooted section generators

Tested 93 uniform section rules on the canonical 24 states (8 axes + 16 half-sign vectors), two existing orthographic witnesses, three existing lattice readouts. The reviewed rune atlas is used for evaluation only.

Rules: one affine hyperplane, normal q, q-b, or q+b; offset zero, half support, dot with b, dot with q, or dot with midpoint (q+b)/2; short shell, long shell, or both. Two independent hyperplanes normal to b and q, each offset zero, value at b, value at q, or half support. Degenerate parallel normals produce empty section in the two-cut experiment. Triangular faces (96 per shell) and octahedral facets used for section edges; floating tolerance, not exact rational section solver.

Maximum distinct reviewed glyph matches up to translation and reflections:
baseline angular 0, extended line 2, finite segment 1;
algebraic angular 0, extended line 1, finite segment 0.
Best rule: section of long shell by q dot x = (1+b dot q)/2, baseline extended-line readout. 24 distinct nonempty outputs; 20 full height; Isa and Eihwaz up to equivalence; zero fixed-position exact matches. No successful generator. A second visible-facet edge-selection experiment exceeded local execution time and is not included in the results.

Exact orbit obstruction: signed permutations of remaining 3 coordinates fixing b=e1 and preserving the 8+16 decomposition form a group of order 48. Orbits on the 24 states have sizes 1,1,6,8,8. Any equivariant spatial line selector has constant number of unoriented spatial directions on each orbit. If the readout preserves this count (e.g. direct projection injective on its direction set, no clipping/snapping or deletion), target histogram 1:1, 2:13, 3:9, 5:1 is impossible: all four multiplicities are odd, but only two singleton orbits are odd. Exhaustive allocation of the five orbit sizes among the four direction classes confirms zero compatible assignments. This is conditional; a fixed readout breaking the stabilizer symmetry may evade it, as may extra oriented input data. It does not exclude arbitrary generators or all projections.

Local reproduction archive contains the executed script, JSON, atlas and dependency snapshots. CI not run. No rune atlas edits.