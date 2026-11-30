# Futhark, Yi Jing and standard genetic code: comparative audit

Base 2f885b80ae4b9bf0aab41a7bf7493321f2f0d5fa. Frozen reconstructed Futhark v1 model and earlier mixed-group phase-0 torsor convention. No geometry, field coefficients, atlas or master changes. This compares 64 pair states, not the 24 glyphs themselves; no biological or historical origin claim.

## Shared binary coordinates and different graphs

Raw pairs (a,b) in B×A transported to Q8×Q8 by (a conj(B[0]),b conj(A[0])) in doubled quaternion convention. Label +1=000, -1=111, +i,+j,+k the three single-bit vectors; antipodes via complement. This is a chosen identification. Form a 2×3 bit array with two trigrams as rows, three nucleotides as columns. The natural same-phase nearest-neighbor graph of the raw pairs is K_(2,2,2,2) Cartesian square (verify exact integer dot products on all2016 pairs). Yi Jing one-line change graph Q6 degree6,192 edges,0 triangles. Rune pair graph degree12,384 edges,512 triangles. Codon single-nucleotide mutation graph H(3,4), product of three tetrahedra, degree9,288 edges,192 triangles. All contain Q6 in chosen alignment, not mutually isomorphic. Enumerate 15 ways to partition six bits into three pairs: codon/rune graph edge overlap192 in six cross-row pairings,256 in nine with two within-row pairs. Exactly three pairings are invariant under simultaneous cyclic permutation of the columns, all cross-row. The common uncolored graph automorphism group for aligned columns has order768 (64 translations times12 coordinate permutations), exhaustive permutation check.

## Exact common operations

C simultaneous conjugation by g on Q8×Q8 induces cyclic coordinate permutation on each trigram, corresponding to cyclic codon-position permutation for a uniform nucleotide code. This is NOT the right g phase shift of the previous model. C fixes exactly the four central elements of Q8×Q8 (King Wen 1,2,11,12), cycles the other60 into20 triples. In aligned codon coordinates fixed states are homogeneous codons. Group orders1:1,2:3,4:60, unlike elementary abelian F2^6. Reversal R of all six lines is a quaternion-pair anti-automorphism, verified on4096 products. Complement N is multiplication by central (-1,-1). R C R=C^-1, N commutes with both. R,C,N generate order12 common graph symmetries. None of these observations proves that the binary labeling is unique or that the genetic translation function shares the symmetries.

## King Wen pair law

K(x)=R(x) unless R(x)=x, then N(x). Verify all32 pairs using OEIS A102241 historical order. K has no fixed points; quaternion inversion has4; agreement12/64. K C=C^-1 K holds52/64, not full. Radisic's 2026 preprint arXiv:2601.07175 proves unique optimum for reverse/complement equivariant matchings in Q6, total Hamming cost120 rather than192 complement-only; this is a pair law, not the ordering of the pairs. Independently extend exact finite comparison to quaternion-pair and codon graph distances. On the twelve generic four-element R/N orbits reversal strictly preferable in Q6 and quaternion-pair graph; four palindrome and four anti-palindrome orbits forced. Quaternion-pair distance total80 versus128 complement-only, unique optimum. Codon graph distance76 versus96, four generic tie orbits and16 optimal matchings. All three conclusions restricted to matching by R or N; not global optimality over arbitrary perfect matchings. The quaternion-pair result follows because R and N both change the two trigram coordinates in a non-palindromic pair, and reversal costs2 unless both become antipodes, when it coincides with complement and costs4.

## Compare actual field and genetic translation

Compute the frozen v1 field masks by its rational score function, no refit. Of18 nonempty masks (16 physical,2 latent), all row-even, none invariant under K or C or R; two invariant under N. Each K pair connects distinct lower-trigram rows, so cannot itself be a row-even event. No direct identification of v1 excitation with classical pair matching established under the chosen mapping.

NCBI translation table1, stop as one label. Under all24 consistent nucleotide bijections shared across three aligned positions, C changes the translation label for every one of60 nonfixed codons; four homogeneous codons trivially unchanged. Test a much larger family for synonymous King Wen partners: 15 bit pair partitions ×6 orders ×24^3 independent per-position nucleotide bijections =1,244,160 maps. Exact counts of mappings with 0..6 same-translation-label pairs:655872,317184,122496,53760,77952,9984,6912. Maximum6 of32, no full preservation. Random unrestricted matching expectation10/7 same-label pairs; max from a search is not a significance measure. This only tests one proposed semantic relationship, not every possible I Ching/genetic-code correspondence.

## Calendar

Meng Xi / Jing Fang gua qi tradition associates four cardinal hexagrams 29,30,51,58 with equinoxes and solstices, their24 lines with solar terms, remaining60 hexagrams each with6+7/80 days, giving365.25. Documented historical association. Cardinal set disjoint from the four fixed points of C (1,2,11,12). Six pairwise Hamming distances of center: four3, two6; calendar cardinal set: three2, two4, one6. Hence no 6-cube isometry maps these sets. Same 4+60 partition sizes not an identification.

## Reproduction and limits

Local archive futhark_iching_genetic_audit.zip: audit.py, frozen model.py and parameters.json, results.json, mapping.csv, run.log and README. All final stages executed; archive integrity checked. Mapping.csv shows one explicit bijection of all64 states, not a historically privileged correspondence. Group, distance and genetic tests integer-exact; spectra numerically evaluated and rounded after tolerance check. No CI. Report-only commit. Primary comparison shows exact shared symmetry structure, a restricted variational pair law that survives the quaternion metric, and important failures of direct semantic, excitation and calendar identification.

Sources:
- https://oeis.org/A102241
- https://arxiv.org/abs/2601.07175 (preprint; Lean formalization not independently executed)
- https://www.ncbi.nlm.nih.gov/datasets/docs/v2/data-processing/taxonomy-processing/genetic-codes/
- https://doi.org/10.3390/sym7031211
- https://www.academia.edu/103143811/Mind_the_Gap_Acoustical_Answers_to_Cosmological_Concerns_in_First_Century_b.c.e._China
