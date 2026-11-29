# Clifford selection control experiment

## Scope and reproducibility

Frozen reviewed atlas (not the author's unavailable original glyph source), H12 53-segment scaffold, 50 atomic edges, 76 candidate maximal straight spans. Full height, at most five non-touching/non-overlapping collinear maximal strokes. Exact C++ census, independently checked against each stratum in rune_selection_audit.json. Two common F4 projection witnesses and all six globally consistent angular root assignments. All crossings are joins; bottom-to-top paths, consecutive equal directions collapsed; projective Clifford products modulo sign. This is not an exact 4D incidence model.

Local runs of clifford_selection_audit.py, clifford_selection_census.cpp, clifford_selection_joint_check.py succeeded. The scripts and input snapshots/results are delivered in the research bundle accompanying this report; this commit records results only. CI not run.

## Results

9,794,370 full-height figures, 4,360,883 connected. Exact arbitrary atomic-subset direction-mask DP: 1,125,831,188,414,464 full-height subsets without stroke limit (not a path census).

Counts below are distinct candidates, not summed candidate/rune pair matches:
- Grade multiset matching: 905,623–1,087,275; after matching stroke count, width, connected component count, and symmetry mask: 997–1915.
- Full projective Clifford path multiset: 7722–11106; matched geometry: 84–100.
- Raw directional path multiset: 4502; matched geometry: 64.
- Intersection of all six Clifford signature tests equals raw path multiset matches (4502, or 64 matched geometry).
Thus in this experiment Clifford encoding is no more selective than the input directional sequences.

## Berkano and rank

Only one of the reviewed 24 glyphs has rank four, while 4,639,916–6,176,460 candidate figures do. Among 69,468 figures matching Berkano's width, strokes and component count, 32,444–47,140 have rank four; 22,120–35,468 generate full projector algebra; 14,588–21,808 have a grade-four component along some path. Adding its symmetry mask leaves 112 rank-four candidates in each assignment. Rank four is not unique outside the atlas. Unbounded atomic subset rank-four fractions range from 99.9755000% to 99.9998388%.

Matched independent-draw null (same stroke count, width and components): 18/24 symmetric glyphs vs expectation 1.5030895; upper tail 9.83844e-28 under this artificial uniform model, not a historical probability. Expected rank-four count 3.22084–4.52559; conditioning on number of distinct directions drops expectation to 0.9144–1.0; conditioning also on symmetry gives exactly 1. Low rank is explained by directional complexity.

## Joint descriptive fingerprint (NOT an independent selection rule)

Starting from 64 fixed-position candidates matching all six Clifford signatures, stroke count, width, components and symmetry:
- Add original H12 atomic color counts and cycle rank: 39.
- Add ordered numeric path matrices in join and bridge models: 33.
- Add ordered color-word path matrices in both models: 32.
- Add degree histogram, branch and crossing counts: still 32.
After quotient by horizontal translation: 27 forms. After additionally quotient by horizontal/vertical reflections: 25 forms, comprising 24 reviewed forms plus one distinct Jera-like form.
Jera original strokes (3,9),(3,6),(8,11),(5,11); counterexample (0,6),(3,6),(8,11),(8,14). Both have identical fingerprints above. The distinction is relative placement of disconnected components; no glyph scaling allowed.
This uses known glyphs to define target fingerprints and cannot establish a generative criterion.

## Quaternion duality/order

For all six assignments, only 15 glyphs possess even path products. Six same-column adjacent-aett pairs have both nonempty even signatures. Compare exchanged chiral marginal multisets by mean multiset Jaccard distance. In 20,000 within-aett random permutations per assignment, lower-tail p ranges 0.23099–1.0. No distinct pair matched reversion of the full signature. Conjugation by each root reflection yields at most one unordered distinct matching pair, in only one assignment. No robust support for this duality as an explanation of the aett order. This does not exhaust possible group actions.

## Conclusion

The strongest descriptive feature is geometric symmetry. No independent selection criterion for the 24 runes or their historical order was found. Rank, Clifford signature, and quaternion duality do not by themselves supply one. The combined fingerprint near-match is explicitly post hoc and leaves a concrete counterexample. Future tests should define geometric rules before applying them to independent historical variants and compare against other straight-line writing systems; the original author glyph source should replace the reviewed reconstruction when available.
