# F4 projection and triality follow-up

Scope: fixed reviewed 24-glyph atlas, the same 15 canonical nodes, 53 listed
segments, angle clustering 1.5 degrees and support tolerance 2 degrees.
Node tolerance is 0.1 times outer circumradius. These are angular support
and approximate intersection-cloud embedding tests, not exact edge incidence.

## Exact frame

The rows (-3,0,12,13)/sqrt(322) and (5,-17,-2,3)/sqrt(327)
are orthonormal exactly. This is an algebraic witness obtained by rational
approximation to a numerical candidate, not a derivation from F4 symmetry.
It supports exactly the reference 53 segments, all 24 reviewed runes and
all 15 nodes. Short/long direction support counts are 37 and 22 with overlap 6.
Max required angular error 1.900928 degrees, min unwanted error 2.273049.
Max node distance 0.107120; normalized tolerance sqrt(2)/10.
43/53 pass the stronger approximate same-line endpoint test.

The local bounded search for equal-norm orthogonal integer rows, with
entries <=15 in absolute value, examined 38328 reduced frames (signed
coordinate permutations of the first row and global sign of the second).
No match under the specified angular screen was found.

## Coxeter planes and Weyl stabilizer

Coxeter eigenplane rotation angles are 30 and 150 degrees. Both projected
root shells have directions spaced by 15 degrees. The required 26.565 and
36.870 degree directions differ by 10.305 degrees, more than 4 degrees
from the nearest multiple of 15, so no orientation of a Coxeter plane
supports both within the chosen tolerance.

The Weyl group was generated using exactly doubled integer matrices.
For K = 327 X X^T + 322 Y Y^T, the stabilizer is exactly {I,-I};
orbit size 576. Separately, numerical eigendecomposition of the symmetric
parts of the group elements with two distinct eigenvalues of multiplicity
2 yielded 242 planes in six Weyl orbits. A 0.1-degree orientation scan
in these planes found no full match; this is not an exhaustive theorem
about every possible invariant plane.

## Color patterns

Mixed means a glyph cannot be covered entirely by either root shell alone.
The original witness gives mixed counts (5,5,5), while the algebraic
witness gives (0,4,7). Both meet the geometric criteria. Thus 3+5 is
not an invariant of the lattice.

A local Gaussian perturbation experiment (seed 42, 500 frames per
coefficient scale, row orthonormalization, angle tests only) gave:

| sigma | angular matches | of those, mixed counts 5,5,5 |
|---|---:|---:|
| .001 | 500 | 500 |
| .005 | 337 | 320 |
| .01 | 86 | 59 |
| .02 | 8 | 6 |

300000 random frames (seed 20261129), screened at 3.5 degrees before
clustered direction tests, yielded two angular matches, both also meeting
the node tolerance: mixed counts (5,3,2) and (0,4,7). This is a screened
sample with only two successes, not a reliable global frequency estimate.

## Quaternion correspondence

The short roots are the 24 Hurwitz units. Their regular left action is free.
The central sign action q -> -q has no fixed points; the global planar
half-turn fixes nine reviewed glyphs and maps no glyph to a distinct glyph
in this atlas. Hence no bijection intertwines those two actions.
For the algebraic projection, only +/-I in the Weyl group descend to
linear transformations of the projection plane. In particular left
multiplication by the order-three quaternion (-1+i+j+k)/2 does not descend.

Unoriented root directions identify +/-q, so there are only 12 short-root
lines. In the baseline projection seven glyphs have no short-root-supported
stroke at all: Fehu, Kenaz, Gebo, Isa, Algiz, Ehwaz, Dagaz. A direct
stroke-based assignment of a short root to every glyph fails for that
witness. A more general encoding is not ruled out.

Sixteen elementary Boolean geometry/provenance predicates were tested;
none is balanced 4:4 within any of the three aettir, hence no triple of
these predicates can form a complete 3-bit address. This is only a test
of the specified feature library, not a universal impossibility result.

The group decomposition 2T = Q8 + qQ8 + q^2 Q8 is exact, but no
geometry-derived rune-to-element bijection has been established.
Do not identify the three aettir with those cosets merely on cardinality.

## Reproduction

audit_f4_triality.py verifies the algebraic frame, two color patterns,
exact stabilizer and half-turn obstruction using the repository builder.
The additional numerical search was run in a local independent Python
implementation; the repo integration has not yet been executed in CI.
