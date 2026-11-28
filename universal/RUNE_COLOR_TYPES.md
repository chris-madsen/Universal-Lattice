# Experimental color types and channel semantics

The agreed 24 glyphs are unchanged. This study uses the canonical lattice
direction-provenance tags, not a unique lift of every stroke into 4D.

## Reproduction

```sh
python universal/rune_type_audit.py
python -m unittest discover -s universal -p test_rune_type_audit.py
```

The audit reads the live atlas when present, otherwise the reviewed snapshot.
The report is written to universal/out/rune_type_audit.json by default.
Dependencies: networkx, sympy (from the existing calculus analysis).

## Models

Source tags are A=T1, B=T2, C=C16; edge tag d has support {A,B}.
A port's proposed support is the union of its incident arms' supports.
This gives compound ports AC even though no AC-colored edge exists in the atlas.
The union of provenance tags is not a proof of a product, sum, intersection or
subtyping relation between value types.

Compare four scalar path models, holding the planar join rule fixed:
unrestricted join, identical color throughout, pairwise overlapping support,
and at least one common source throughout the path.

| Model | Matrices unchanged vs join | All geometric ports active | Zero matrices |
|---|---:|---:|---:|
| Unrestricted | 24 | 24 | 0 |
| Same color | 13 | 20 | 2 |
| Local overlap | 16 | 21 | 1 |
| Persistent source | 16 | 21 | 1 |

The last two models agree for this atlas but not in general: a-d-b is
locally compatible but has no common source. Fehu, Thurisaz, Raidho,
Wunjo, Algiz, Sowilo, Berkano and Mannaz change under the persistent-source
rule. Sowilo has no surviving path; Fehu and Algiz have inactive outputs.

A separate model treats a compound port as a tuple of independent lanes,
with no cross-source conversion. Each source contributes a separate path
count, not merely a Boolean path filter. 18 glyphs have all lanes active.
Kenaz is a projection AB -> B, Tiwaz is (C,A,C) -> (A,C), Eihwaz is a
three-lane permutation, and Perthro is the direct sum of a scalar identity
and the adjacency matrix of a three-vertex path. The latter spectrum is
{1, sqrt(2), 0, -sqrt(2)}, not the scalar model's pi/7 spectrum.

The internal nontrivial junction inventory contains 28 instances of 14
ordered input/output multiset patterns. Recovering all original scalar
paths requires the following disjoint-support local transitions:
A->B, B->A, A->C, B->C, C->A. This is a minimum set for the stated
local gate model, not a proof of physical conversions or independent
generators of an arbitrary language.

## Composition

There are 216 ordered rune pairs (self-composition included) matching
geometric arity; 60 also match ordered port support bundles, 62 match
after allowing a permutation of whole bundles, and 124 have pairwise
overlapping port support. Overlap is not a sufficient compatibility
criterion for independent lanes: adapters may need to discard, initialize
or explicitly convert data. These are syntactic counts only.

For a concrete single-type program, Laguz-dagger (A -> A,A),
Hagalaz (A,A -> A,A), and Laguz (A,A -> A) compose to multiplication by 3
under the scalar and source-preserving models. Dagger here means abstract
reversal with colors preserved, not geometrical reprojection.

## Architectural implication

Use a colored PROP / typed symmetric monoidal syntax with words of channel
types as objects and rune diagrams as morphisms. Retain the port grouping
and exact geometry as separate metadata. Define the semantics of each
local junction separately from its provenance. Provide explicit adapters
and permutations; do not silently cast different sources. The H12
direction-support proof alone does not determine mixing or crossing
semantics, even for equal colors. The first implementation should retain
both unrestricted and source-preserving interpretations.

The six regression tests check the reviewed fixture, not an independent
historical dataset. Geometry, port bundling and the computational meaning
of color remain distinct layers.
