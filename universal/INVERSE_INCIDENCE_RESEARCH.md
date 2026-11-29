# Inverse incidence audit: 8+16

## Frozen inputs

The reviewed atlas and the actual two-polytope angular witness, not a new projection: T=±1^4, C=±e_i rotated 7.5° in XZ and YW, central_bundle:3 from master/universal/out/witness_parameters.json. Reproduced 53 distinct supporting lines and 892 intersection points from finite polytope edges; recovered node frame has 9/15 nodes within tolerance 0.2, max deviation 0.26738344. All original 53 segment directions supported with disjoint 25 T / 28 C attribution; 50 atomic edges, 22 T / 28 C. This is angular support, not an exact 4D embedding.

The binary glyph/atomic-edge matrix has 24 rows and 50 columns; 42 edges used, 31 distinct column profiles including zero. Column frequency histogram (number of glyphs: number of edges): 0:8, 1:12, 2:6, 3:6, 4:4, 5:10, 13:4. All four left-mast atoms have the same 13-state profile. Each of six parallel 45-degree edges has a distinct profile. A direction-only activation rule is insufficient.

## Inverse geometric threshold tests

At each edge independently permit either polarity and an arbitrary threshold. Features: signed side, absolute line distance, finite segment distance, midpoint distance, nearest endpoint distance, along-line coordinate in the recovered grid; also dot, absolute dot, distance to line/finite segment/midpoint for any same-owner source line within 3.5 degrees of the canonical direction. Repeated column profiles must select identical subsets of the 24 vertices. Solve for a single global row/vertex bijection by exact refinement of the joint membership classes; only geometric features use numerical tolerances. Even the combined domain (independent choice of feature and threshold at each edge) has no solution: 11 search nodes in the recovered pair frame, 20 in the original H12 frame. No universal rejection of arbitrary geometric predicates.

## Positive exact inverse face result

Permit each edge's active states to be a union of one face or its complement in each shell, including empty/full. T face masks plus complements: 154; C: 146. No vertex labels assumed. There are C(24,8)=735471 potential assignments of glyphs to the C shell. Exactly 75 satisfy the necessary per-column cardinalities; all 75 satisfy T-face pair intersection cardinalities; all 75 admit a C-face mapping; exactly 9 admit a simultaneous T-face mapping. Full backtracking exhausted every candidate, no node limit reached (max 4666). All nine witness bijections also pass the stronger restriction that polarity is shared across the two shells independently for each column.

The eight-state C shell lists:
1. Fehu Hagalaz Kenaz Mannaz Nauthiz Othala Thurisaz Uruz
2. Algiz Ehwaz Fehu Kenaz Mannaz Othala Thurisaz Uruz
3. Algiz Dagaz Fehu Kenaz Mannaz Othala Thurisaz Uruz
4. Algiz Ehwaz Fehu Gebo Mannaz Othala Thurisaz Uruz
5. Algiz Dagaz Fehu Gebo Mannaz Othala Thurisaz Uruz
6. Ansuz Kenaz Perthro Raidho Sowilo Thurisaz Tiwaz Uruz
7. Ansuz Berkano Kenaz Raidho Sowilo Thurisaz Tiwaz Uruz
8. Ansuz Kenaz Perthro Sowilo Thurisaz Tiwaz Uruz Wunjo
9. Ansuz Berkano Kenaz Sowilo Thurisaz Tiwaz Uruz Wunjo

Uruz and Thurisaz appear in all nine; Isa, Eihwaz, Jera, Ingwaz, Laguz appear in none. The other sixteen states are the complement. This does not identify a unique partition, the unit state, or historical order. It is an exact descriptive face/complement reconstruction of all glyphs, not an independent generative rule: the choice of faces for each line is learned from the atlas.

## Obstruction to coupling by a single supporting normal

All nine partitions split the left-mast 13-state profile into 8 T and 5 C states. A T face or complement of cardinality 8 is a facet with supporting normal along a signed coordinate axis. For such normal the C shell rotated by 7.5 degrees has one unique maximizer (cos 7.5° > sin 7.5°), and cannot expose a three-vertex face whose complement has size five. Thus all nine fail even when each shell may have its own polarity, if both proper faces must share one supporting normal. Numerical LP of all proper face pairs independently confirms the obstruction. The canonical unrotated control also fails. This is a geometric reason to investigate coupled but distinct normals/dual incidences, not to reset the projection.

## Exploratory null

100 degree-preserving 2x2-swap samples of the 30 distinct nonzero profiles: 90 have at least 75 cardinality-compatible partitions. Initial cardinality filtering alone is not exceptional. 13 completed full face-model null samples: zero admit any exact face partition, no solver truncations in completed samples. Seven further requested samples did not finish before local timeout. The samples preserve row and column sums of distinct profiles (not weighted 50-edge row sums), are correlated MCMC draws, and do not provide a calibrated historical p-value.

## Reproducibility / scope

Local executed scripts and result JSONs delivered in inverse_incidence_reproduction.zip. This commit contains the report; no CI run, no master/atlas edits. The atlas is the reviewed reconstruction, not the unavailable author's original glyph data. Future work should seek a spatial rule that determines the face pair for each edge without using the target incidence matrix. The exact nine-partition result provides constraints for this search, not evidence that the final mapping already exists.
