# Rooted 24-state generator audit (1+7+16)

The 24 input states are the unit Hurwitz quaternions: 8 coordinate vertices (Q8) and 16 half-sign vertices. The identity is distinguished. The output must follow a single rule for all states; the reviewed glyph atlas is used only for evaluation, not selection of edges.

## Exact obstruction

For the common orthographic witness with rows (-3,0,12,13)/sqrt(322), (5,-17,-2,3)/sqrt(327), exact integer direction comparison gives:

- 24 distinct F4 root lines -> 24 distinct projected directions.
- 72 distinct chord directions of the short-root shell -> 72 distinct projected directions.
- 192 distinct chord directions of the combined short/long shells, including inter-shell chords -> 186 projected directions. Fiber histogram: 182 singletons, two doubletons, two tripletons. No zero projected chord.

For any fixed finite chord template whose orbit stays in these shells, the number of spatial directions is invariant under orthogonal group action. To project to Isa (one direction) the template must have at most three directions; to project to Berkano (five directions) at least five. Contradiction. This rules out direct common projection of one template orbit for this witness, not arbitrary nonlinear readout or other projections.

All 24 reviewed atlas glyphs are distinct even modulo horizontal translation and horizontal/vertical reflection. A rule equivariant under central inversion with no fixed anchor yields antipodal states that are equivalent under a half-turn, so such a rule also cannot produce all 24 classes.

## Experiments

25 direct graph rules: shortest path unions, common-neighbor induced graphs, lenses, star symmetric differences and unions in the 24-cell edge graph, dual incidence bipartite graph, and union graph; quaternion root cycle, axis and full vertex motion; dual face boundary, incidence spokes, minimal containing face, dual face intersection/symmetric difference/union/incidence difference.

17 of the 25 rules give 24 distinct 4D edge sets, yet none gives even a complete rune direction set when all directions must be supported by a 2-degree angle tolerance, in either common projection witness.

Expanded to 34 rules by adding separating-bisector edge cuts (two tie conventions in each of three graphs) and dual 24-cell facet boundaries, their symmetric differences and unions.

Common readout to 50 atomic lattice edges uses the independently recovered grid from the previous full F4 line arrangement. Tests: angular-only (2 degrees); angular plus both endpoint distances to extended line <= sqrt(2)/10; angular plus both endpoint distances to finite segment <= sqrt(2)/10. Two fixed projection witnesses. No per-state translation or scaling of the geometry at readout.

Maximum distinct exact glyph matches over the 34 rules:
- baseline: angular 0; extended line 1; finite segment 0.
- algebraic: angular 0; extended line 2; finite segment 0.
The more permissive evaluation modulo horizontal translation and horizontal/vertical reflections does not improve the maxima. Best rule is full quaternion vertex motion, with Gebo in baseline and Isa and Nauthiz in algebraic witness, after extended-line readout. It identifies inverse pairs (13 distinct undirected edge sets), and is not a generator of 24 glyphs.

## Status

No successful generator found. The 1+7+16 decomposition is exact on the input states, but not a proven mapping onto glyphs. An actual generator must retain orientation or an anchor, change the selected edge set across states, and use one fixed readout. All results are conditional on the reconstructed atlas and the two prior projection witnesses. This is a finite test, not a proof of impossibility for all mechanisms.

Local Python script audit_rooted_f4_generator.py and JSON results were executed and packaged separately. This commit documents results, not the full implementation. CI not run.
