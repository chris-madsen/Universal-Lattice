# Rune selection and aett order: geometric audit

## Scope and reproducibility

This is an exploratory audit of the reviewed reconstruction, not an
independent historical corpus. It uses the frozen 24-glyph snapshot from
rune_calculus_review.py, matching the reviewed render_futhark_atlas.py
blob bcfe5115023a547db9679ad49f29741599a5e990. No operator matrices or
computational semantics are used as selection criteria. Planar
intersections are treated as graph vertices for topology.

Run from repository root with Python, networkx, sympy and GCC-compatible
C++17 (the enumerator uses unsigned 128-bit integers):

    python universal/rune_selection_audit.py

The JSON contains all census strata, feature matches, permutation tests,
and symmetry checks. Default seed is 20261128 and 30,000 permutations.
The 50 elementary edges are the original 53 listed segments minus three
redundant complete verticals. The two experimental extra diagonals are
excluded from the census. The 76 supported straight spans include
collinear unions with canonical endpoints. Enumerate sets of up to five
maximal straight strokes, rejecting collinear touching/overlapping spans
to avoid counting the same geometry twice. Count fixed-position figures,
not quotient classes under translation/reflection.

## Exact census

| Maximal strokes | Connected full-height figures | Connected reviewed runes |
|---|---:|---:|
| 1 | 5 | 1 |
| 2 | 281 | 4 |
| 3 | 10158 | 10 |
| 4 | 243277 | 6 |
| 5 | 4107162 | 2 |

There are 4,360,883 connected figures and 9,794,370 total figures of up
to five strokes. Jera has two connected components. Arbitrary subsets of
the 50 elementary edges touching both height boundaries number
1,125,831,188,414,464.

Matching each rune's stroke count, width, full height and component count
gives expected 1.503 symmetric figures per 24 independent uniform draws,
versus 18 observed. Expected C16 usage is 16.937 versus 8 observed.
Vertical strokes (18.746 vs 18) and cycles (5.976 vs 8) are less distinctive.
Symmetries here are vertical/horizontal reflections and half-turns about
the glyph bounding box, not arbitrary 4D transformations.

Five glyphs are uniquely determined within the census by their full
observed feature tuple: Gebo, Hagalaz, Nauthiz, Ingwaz, Dagaz. The tuple
includes stroke count, width, symmetry mask, component count, cycle rank,
vertical presence and four color edge counts. These are post-hoc
fingerprints, not independent generative rules.

## Aett grouping

For the fixed 24 glyphs there are 9,465,511,770 labelled partitions into
three groups of eight. Requiring I to use no C16 and II to consist entirely
of symmetric acyclic figures leaves 79,459 partitions; additionally
requiring six vertical-bearing glyphs in each group leaves 10,332.
The original partition satisfies these conditions but is not unique.
Equal six-per-group vertical counts alone have probability 0.1631 under
random labelled partition conditional on the observed total.

Mean within-aett Jaccard distance, minimized over horizontal translations
and reflections, is 0.768307 versus 0.805810 in random partitions
(Monte Carlo lower-tail p=0.0401). The individual ordering tests are null:
mean consecutive within-aett distance 0.772397 versus 0.765510
(p_lower=0.5557); corresponding positions of adjacent aettir 0.848201
versus 0.839631 (p_lower=0.5767). Swapping the historically variable
Eihwaz/Perthro and Dagaz/Othala pairs is also reported as a sensitivity
check, not a reconstruction of actual artifact glyphs.

## Lattice symmetry

The original 53-segment lattice (50 normalized edges) has only identity
and half-turn among the four rectangular isometries. The 55-segment
variant (52 normalized edges) admits both reflections too, but these
do not preserve the color labels. Neither rectangular symmetry group
has an element of order three. Thus the geometric 3x8 structure cannot
be obtained simply as three orbits of size eight under these symmetries.

## Limits

The review itself preferred symmetry and the first-aett absence of C16;
the tests therefore quantify the reconstruction, not historical design
probabilities. The uniform baseline includes many unletterlike figures,
and the features were explored after viewing the data. A real holdout
must digitize independent dated inscriptions before testing a frozen
selection rule, including alternate glyphs and negative-control scripts.
No unique rule selecting or ordering the 24 runes has been found.
