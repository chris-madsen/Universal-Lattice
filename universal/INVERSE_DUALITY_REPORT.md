# Inverse dual-face coupling

Frozen reviewed atlas, 50 atomic edges of the 53-segment scaffold, original central_bundle:3, T=±1^4, C=±e_i rotated 7.5° in XZ and YW. No scaling, projection change or atlas edits. The pair witness supports all 53 directions, not an exact embedding of all 15 nodes.

The one-replacement graph of the nine eight-state subsets is K1 + C4 + C4: edges (2,3),(2,4),(3,5),(4,5),(6,7),(6,8),(7,9),(8,9). No historical interpretation follows.

For a proper T face fixing signs on a nonempty coordinate subset, its polar C face D consists of the corresponding signed axes. Transport D via R to the rotated C. For each column allow both proper faces or simultaneous complements, with empty/full shells separately allowed. Exact global bijection solver (symmetry reduction by simultaneous signed permutations) tested 15 predicates × 9 partitions, no limits reached, maximum 544 nodes. Positive witnesses independently validated against all 31 column profiles.
- Equal/opposite dual face: 0.
- Either containment: 0.
- Nonempty signed intersection: 6,7,8,9.
- Disjoint from dual face or from opposite dual face: 1,2,3,6,7,8,9.
- Share at least one unsigned coordinate axis: all 9.
- Disjoint/equal axis supports or either directional support inclusion: 0.
The six common members of partitions 6–9 are Ansuz, Kenaz, Sowilo, Thurisaz, Tiwaz, Uruz; independent choices Perthro/Berkano and Raidho/Wunjo. Choosing intersection over disjointness has no independent justification. For all nine partitions multiple distinct nontrivial C profiles pair with the same T face; a deterministic C-face selector depending only on the T face is insufficient.

## Angular constraints
Left mast in all nine partitions has 8 active T and 5 active C vertices. Under shared polarity the proper T facet normal is a coordinate axis and the proper C face is a triangle. Its local normal has three absolute coordinates equal to M, fourth less than M, norm at least sqrt(3)*M. Its dot with a signed T axis in world coordinates is at most (cos(7.5°)+sin(7.5°))*M. Minimum attainable angle = arccos((cos(7.5°)+sin(7.5°))/sqrt(3)) = 49.62629853°. No coupling moving normals by less than this works. Of the 24 F4 root lines, 8 expose vertices and 16 expose edges of the rotated C, none exposes a triangle. Hence mapping a T facet normal to an F4 root direction cannot suffice.

## Shared projected normal direction
Allow independent hidden components of the two normals but require their nonzero planar projections to be on the same oriented ray, up to common sign. Scale of each normal is free. Compute projected normal-cone relative interiors with LP and angular arrangement cells (58 samples, 29 critical directions). Combinatorial search exact on numerical domains.
- Free shared angle per edge: all nine feasible, 8164 combined masks before cardinality matching.
- Ray perpendicular to line or parallel to line: 0/9 in canonical, pair-recovered, H12 frames.
- One fixed offset from line tangent: left mast forces 0,34.54995993,65.27470363,124.86219079 degrees modulo 180. All fail for all nine in all three frames.
- One free angle per each of 10 canonical parallel-direction families: all nine infeasible. Exact C++ search tracks angular-cell masks and global row bijection; node counts 6704,10168,10168,10168,1604,1234,2718,698,1234. No limits. Python prototype completed first partition then timed out; C++ finished all nine.

A successful common-ray selector must use additional data beyond edge direction, or abandon the common-ray restriction. Position-dependent coupling remains open. No unique mapping, independent line activation law, or historical derivation established. Local executed scripts and outputs are in inverse_duality_reproduction.zip delivered with the report. CI not run. Reconstructed atlas, not author's original unavailable glyph data.