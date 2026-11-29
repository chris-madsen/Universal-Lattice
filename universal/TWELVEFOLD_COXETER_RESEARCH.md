# Twelvefold Coxeter research on the frozen 8+16 witness

Unchanged reviewed atlas, 50 atomic edges of the 53-segment scaffold, T=±1^4, C=±e_i rotated 7.5° in XZ and YW, original central_bundle:3 P. Canonical unit 24-cell eigenplanes are auxiliary state coordinates, not replacement projections. No fivefold radial assumption in new cycle/arc tests. The original pair has angular support for 53/53 segments, not an exact embedding of all 15 nodes.

## Exact structure

W(F4) as permutations of doubled unit vertices: 1152 elements. The conjugacy class of a Coxeter element c has 96 members, 48 up to inverse. Each has two 12-cycles, c^6=-I. Split tesseract vertices by sign product into two cross-polytope frames, plus the eight axis vertices. Every c cyclically permutes the three frames; each 12-cycle visits each frame four times. In one cycle the four successive T-to-T steps have Hamming distance 1, in the other all distance 3. Exact Q_i dot Q_c(i) equals +2 and -2 on the two cycles (doubled unit vectors). Eigenvalues exp(±i*pi/6), exp(±5i*pi/6). Projector onto 30° plane is (I+(c+c^T)/sqrt(3))/2 in canonical coordinates, giving squared radii (1±1/sqrt(3))/2, ratio sqrt(2+sqrt(3)). Phase offset 15° numerically verified; half of this is 7.5°, not evidence of a causal relation to original rotation.

Physical pair common symmetry group: 32 elements, orders 1:1, 2:7, 4:16, 8:8. The two support planes can be preserved/swapped, within each plane the intersection of rotated square symmetry groups is C4. No physical isometry of order 12. Transported c distorts distances (max error 2 for all 96); after unit normalization .06728–.13025. For 64/96, c^3 is a physical isometry (checked to 1e-8); all c^6 are inversion. The original projection plane is not preserved by c^3 (canonical-matrix leakage >= .1806).

## Inverse arc tests

All nine inverse face partitions, precomputed same-polarity/common-projected-ray domains of direction_coupling_input.txt, no radial constraint. One global row bijection, not per-column labels. Exact mask refinement on numerical cone domains. 48 orders x 9 partitions per rule, no solver limit hits.
- One contiguous arc on merged angular order: 0/432.
- One arc independently per cycle: 0/432.
- Up to two arcs per cycle: 419/432, all nine partitions represented.
- Up to two arcs on merged order: 432/432. Three also 432/432.
- Two merged-order arcs with shared start separation: 0/5184 (all 12 possible separations, step 15°); shared center separation: 0/10368 (24 possible separations, step 7.5°). Zero/one arc allowed without separation restriction.

Single-arc obstruction independent of projection constraints: every partition has an activation profile of four T states and zero C states (atomic edge indices 24, 37, 49 depending on partition). Such a face must be a square of T. Exhaust 96 c x 24 squares: none is one arc per cycle. T-only runs have length <=2, four T states require two pairs in different cycles, but in one orbit each T-to-T consecutive pair differs in three coordinates and cannot be an edge of a square.

## Two eigenplanes: positive XOR reconstruction

Form both intrinsic angular orders in 30° and 150° eigenplanes, one arc per plane (empty/full allowed), independent start and width per column. Test union/intersection/XOR/difference; also same-width common interval with fixed relative phase and either orientation, with/without optional single arc. All 5184 cases completed, 16 feasible (only independent XOR, 8 of 48 orders and partitions 4 and 5). All other operations/modes fail. Same-width XOR cannot generate odd-cardinality profiles. Common eight-state shell of variants 4 and 5: Algiz, Fehu, Gebo, Mannaz, Othala, Thurisaz, Uruz + Ehwaz or Dagaz. Four of eight successful conjugate pairs have physical c^3. Explicit inverse witness c index 11 (48-order indexing), partition 4, decoded all 24 exact fixed-position glyphs from stored arc parameters. Parameters chosen using target matrix, not an independent generator.

Further require center relation theta5 = f*theta1+delta mod 2pi, f=±1 or ±5, or common difference/sum of widths. All 96 additional cases (16 prior successes x 6 rules) infeasible, no limits. Empty/full intervals exempt from center constraints. Angular centers quantized in half-steps (7.5°). This excludes these simple couplings, not all nonlinear choices of arcs.

## Direct cycle traces on actual projection

96 conjugates x 58 cyclic templates (rooted paths, chords, triangles, two interleaved ring paths/rungs, induced real edges, hull boundaries) x 3 readouts x 2 accumulations x 2 antipode options = 66816 cases. Original projection and pair-recovered grid, canonical tangent tolerance 2°, line/finite endpoint tolerance .2. 12 give 24 distinct masks; none also full height for all 24. Best angular one exact Ingwaz (11 distinct, 24 full-height); best extended line one exact Isa (22 distinct, 12 full-height); finite zero atlas matches.

## Reproduction and limits

Local archive twelvefold_coxeter_reproduction.zip contains executed scripts, exact inverse witness, results, input domains, atlas snapshot, solver and Matplotlib plot. Compile direction_coupling_search.cpp with g++ -O3 -std=c++17 to /tmp/position_coupling_search. Run audit_coxeter_cycles.py, audit_coxeter_extended.py, audit_coxeter_structure.py, audit_coxeter_cycle_readout.py, audit_coxeter_arc_coupling.py, audit_coxeter_eigenplanes.py, audit_coxeter_xor_coupling.py, reconstruct_coxeter_xor.py. Optional audit_twelvefold_rays.py rechecks prior axis/radius comparison. Exact combinatorics; floating eigenplanes, projection and inherited numerical normal-cone domains. CI not run. This commit contains report only; master and atlas untouched. No unique mapping, independent activation law, or historical derivation established.