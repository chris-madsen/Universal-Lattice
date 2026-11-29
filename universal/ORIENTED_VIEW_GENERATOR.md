# Oriented view and Boolean-cube obstruction

Scope: the reviewed atlas, 50 atomic lattice edges; fixed baseline and algebraic F4 projection witnesses and prior grid readouts. No per-state fitting. Executed locally, CI not run.

## Exact binary incidence results

Represent each glyph by its 50-bit edge-incidence mask. Gaussian elimination over GF(2) gives linear rank 21, affine rank 21. Thus every subset of 16 masks has affine rank at least 13, ruling out 16-state affine XOR generators with four switches (indeed degree <=2 Boolean polynomials, whose nonconstant monomials number 10).

The kernel of the 50 x 24 mask matrix has dimension 3. Its seven nonzero dependencies have supports of sizes 4,4,5,5,5,6,7. In particular no subset of eight or sixteen masks has XOR zero. Consequently, in any bijection of any sixteen atlas glyphs to the vertices of a 4-bit cube, the algebraic normal form of the edge selector has a nonzero degree-4 coefficient (XOR of all sixteen outputs). Similarly any eight glyphs encoded by three bits require a nonzero cubic coefficient. This is a fixed-position result, not a result modulo independent placement. Nonlinear geometry including threshold functions is not excluded.

Exactly two unordered four-mask relations:
- Hagalaz XOR Nauthiz XOR Algiz XOR Ehwaz = 0.
- Ansuz XOR Nauthiz XOR Isa XOR Laguz = 0.

A glyph is contained in at most five atlas glyphs including itself; a glyph contains at most four including itself. Hence neither monotone union nor monotone intersection of four independent fixed masks can produce sixteen atlas glyphs, even with a fixed base mask.

## Oriented view experiment

Input states: 24 unit Hurwitz quaternions. Use each of the 24 permutations of the fixed generic vector (1,3,9,27), and left/right quaternion multiplication. This represents a regular oriented viewing vector, not a complete oriented flag. For each of the two dual 24-cell shells, construct exact facet incidence using integer coordinates: six vertices per facet, three facets per edge. Select edges from seven visibility/vertex halfspace rules (visible, interior-visible, silhouette, hidden, positive endpoints, negative endpoints, crossing). Compare to the identity view by six set operations (direct, XOR, union, intersection, newly visible, lost). Read out independently on two fixed projections by angular, extended-line and finite-segment support, combining shells by five operations (short, long, union, intersection, XOR). Total 24*2*7*6*2*3*5 = 60,480 parameter cases; not necessarily distinct functions.

Results: 3,050 cases produce 24 distinct masks; 719 cases additionally produce 24 full-height masks. Every one of these 719 cases has zero atlas matches, even allowing horizontal translations and horizontal/vertical reflections in evaluation. Across all cases, at most two distinct glyphs match up to equivalence; at most one exact fixed-position glyph. Finite segment readout yields zero matches. One 24-distinct-output case reproduces Isa, but has an empty state and fails full height.

No rune generator found. Visibility selection and independent Boolean switches are not sufficient under these tested conditions. The next meaningful class would be genuinely nonlinear incidence constructions with oriented multi-step relations or cancellations; this audit does not establish that such a generator exists.

Local reproduction files audit_flag_generator.py and flag_generator_results.json, together with the prior rooted_f4_generator_reproduction.zip and dependency snapshots, are packaged separately. Report only committed; no glyph edits.
