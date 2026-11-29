# E8 component-anchored transitions, geometric fields and controls

Base aded0cd9ab87edd2b803b5c9bbff2787bb6a5bc9. Frozen reviewed reconstructed atlas, 15 nodes, 53 segments/50 atoms, 42 triangles, T=±1^4, C=R(7.5°)±e_i, original P, right g=(-1-i-j-k)/2 and prior two rounded global affine calibrations. Original 40-line catalog absent. No new grid, scaling per rune, orientation, defect source or change to rational decoder. Two calibrations of same projection are not independent historical data.

## Controls and cubic quotient

Reproduced prior ranks and 109 joint cubic-compatible unordered triples. The diagonal hexagon-even syndrome space has dimension35, all of it lies in joint quartic image, so quartic aggregate representability is not specific to the atlas. Cubic residual has dimension7 on this space. For independent uniform syndromes on this space expected compatible triple count is 2024/128=15.8125; this expectation is for an ideal uniform null, not the conditional samples.

240 initial random atlases matching atomic counts, zero hexagon parity and distinct syndromes: 5–26 cubic triples, maximum disjoint packing distribution {2:3,3:10,4:51,5:99,6:69,7:8}; all quartic-compatible. Three further 120-atlas groups matched atom count, exact direction counts, or exact owner+direction counts; all retained hexagon parity and distinct syndromes. Ranges of aggregate cubic triples 5–26,8–34,9–53; medians15,17,16. Full-phase cubic cross-only feasible unordered triples 0–6 in all groups vs34 atlas. All samples have all quartic aggregate triples. Count control overlaps initial RNG stream; no independence or calibrated p-value claimed.

Quotient classes: zero {Gebo,Hagalaz,Nauthiz,Isa,Sowilo,Ingwaz,Dagaz}; nonzero repeated {Thurisaz,Raidho,Perthro}, {Ansuz,Wunjo,Laguz}, {Kenaz,Algiz,Ehwaz}, {Jera,Eihwaz}; six other runes singleton. 105 of109 triples arise from three zeros or one zero and equal nonzero residues, four from distinct residues. Exact fixed subspace under central inversion in hexagon-even syndrome space has dimension18; cubic residual restricted to it has rank1. All seven zero-residual glyphs central-invariant; two other central-invariant glyphs Jera/Eihwaz have same nonzero residue. Full target residual span rank7. Not a derivation of 1+7+16.

Two additional 120-atlas controls preserve owner+direction counts, central symmetry status and (second group) full height. Symmetric masks sampled by inversion orbits, with same single/pair orbit counts per class; asymmetric samples reject invariant syndromes. Aggregate cubic triples ranges41–122 and40–135, medians59 and58; one sample in each group >=109. Full-phase cubic cross-only ranges1–65 and1–64; 28 and16 samples >=34. Quartic full-phase cross-only count range82–681 and105–596, atlas601. Symmetry accounts for much of the earlier signal; no claim that the atlas uniquely optimizes these properties. Controls do not preserve full topology or decoder minimality.

## Arbitrary circular selectors

For all 64 oriented orbit segments, test endpoint membership XOR in a disk, and separately membership of midpoint. Enumerate disk ranges by vertices of the 3D parameter arrangement |p|^2=2c·p+h. Nonempty strict chambers have vertices since normals span R3; include all subsets of tied sites (overapproximation for exclusion). Numerical geometry: double precision tolerance, 96 near-collinear triples per 128-endpoint frame rechecked at 100 decimal digits with literal decimal projection; 32 numerically singular, 64 finite, added12 distinct (flux,parity) records per frame, no target changes. Not a symbolic proof of geometric completeness. Final even endpoint masks159140/159175, distinct even joint fluxes145851/145870; midpoint masks21863 each. Each of four source geometries admits only Gebo/Hagalaz/Dagaz in joint aggregate (same mask read in both frames), two masks each of weight2. Explicit strict disk witnesses in both frames with same orbit mask for each selector type. None of the four distinct masks permits any ordering of this triple in full phase with arbitrary even-pair variables and latent zero or (9,10).

XOR of two arbitrary disks of same selector type and source frame: allow both even-even and odd-odd, not require individual parity even. Group fluxes by frame difference and parity, exact C++ pair-XOR lookup. Endpoint pair/H12: 273856889/273086190 candidate distinct-flux pairs, 23/19 target triples, max disjoint packings5/5. Midpoint pair/H12: 11182177/11197955 pairs, 3/3 triples, max2/2. Packing optima independently checked by exact finite recursion. This excludes these one/two-disk models subject to numerical range classification; does not exclude arbitrary curved fields, multiple different primitive types or more disks.

## Variational test and conditional geometric anchor

Recompute all384 nearest axial latent edges and exact common-seed cover compatibility; exactly nine adjacent compatible pairs, all incident to original root10 (raw zero-based T vertex pair (1,5)). Earlier partner34=(4,5), partner9=(1,3). Test L=sum squared phase displacements, V=sum w, sum length*w and sum squared length*w, w=1-(p·t)(q·t) from rational decoder extended numerically to physical transition segments. All four global minima incompatible; best compatible pair (9,10) ranks33,5,23,39 respectively in each frame (ties by tolerance1e-10). L global min multiplicity16, V and weighted versions2. All costs invariant under central inversion, verified. Even in root10 star, (10,34) strictly lower on every tested cost than any compatible edge. Hence nonnegative combinations of these costs cannot repair the selection in that star.

New conditional restriction: retain first raw quaternion component. At first visible phase this is the C16 vertex, second component is T; at second visible phase the shells exchange. Among six first-component-preserving neighbors of root10, (9,10) is selected by all four costs in both frames; among six second-component-preserving neighbors, (10,34). First restricted L minimum .2683977526/.2673121347, V 1.4059958669/1.4106170738. Selection uses geometry once root10 and component choice fixed, not an inverse compatibility filter. Root10 positive horizontal extremum and first-component preservation are hypotheses motivated by earlier inverse results, not independently established physical principles.

## Common component-preserving pair births

For 64 orbits indexed by two T halves, retain fixed first component in elementary nearest axial pair transitions. In each family of64 this graph is eight connected K_(2,2,2,2) components of size8; boundary space over F2 is exactly even parity in every row. Fix latent pattern zero or (9,10), exactly two exceptional templates, same bits and ordered triples both calibrations. Cross family restrictions in initial two visible phases (row=first fixed, col=second fixed, even=arbitrary per-family even):
phase1/phase2 | joint rank | cross-only unordered triples | latent-pair unordered triples | exact cover
---|---:|---:|---:|---
row/row |111|227|63|yes
row/col |111|135|71|no
col/row |110|114|54|no
col/col |109|79|3|no
row/even |113|567|241|yes
col/even |113|579|314|yes
even/row |115|1208|484|yes
even/col |114|867|328|no
even/even |115|1208|484|yes

Exact GF2 membership, all12144 ordered distinct triples, exact recursive covers. Six cross-only templates must each contain one of the known six hitting-set runes; both exceptions exclude them. Of four strict component choices, only same first component in both phases succeeds. Fixing physical C endpoint anew each phase is row/col and fails. Thus a single preserved raw component is a stronger candidate than repeated shell anchoring; not a forward template law.

Row-even odd occupancy f requires degree in second three sign bits <=2. Express seed=(l,u,u+f+l), u row-even. Restrict total degree:
degree | joint rank | cross-only triples | latent-pair triples | cover
---|---:|---:|---:|---
2|78|0|0|no
3|96|7|0|no
4|108|34|12|no
5|111|227|63|yes

Explicit cover (first two latent): Fehu/Tiwaz/Ansuz, Thurisaz/Othala/Berkano, Jera/Gebo/Raidho, Eihwaz/Nauthiz/Perthro, Uruz/Isa/Ehwaz, Wunjo/Kenaz/Hagalaz, Dagaz/Ingwaz/Sowilo, Mannaz/Algiz/Laguz. Reconstruct actual row-even seed bits by tracked elimination and realize each row boundary by nearest axial edges, pairing selected vertices and using a common neighbor for antipodes. Exact 256 chain edge occurrences (not minimized); same seeds in both frames, joint replay and independent rational decoder all24 unique minima with gap3/20. This is constrained inverse reconstruction.

## Almost unique inverse and unavoidable global participation

Each visible family has56 row-even degrees of freedom; joint phase rank111 on112 variables. Kernel dimension1, physical bitmasks 0x9005a90095a0090 and 0x22140a50284400 (16 and12 bits). Each feasible ordered triple and fixed latent choice has precisely two physical seeds. Exhausted both for all334 cross-only and87 latent-compatible ordered triples (842 seeds,290 unordered options). In 286 of290 options even the minimum active-row count is8; four have minimum7. Exact-cover MILP with 24 equality constraints and exactly2 latent templates: min total active-row occurrences63 of64, min maximum rows8; min odd occurrences168, min physical seed bits408, min number of degree5 templates6. Separate objectives, not one simultaneous optimum. Solver optimal bounds and exact candidate/witness verification; not symbolic optimality certificates for these four minima. This sharply reduces inverse freedom relative to unrestricted common cross-only kernel11 for fixed target; simple one-row local model cannot work. Need explain collective coupling across almost all eight components instead of learning their seeds.

## Reproduction and limits

Local archive e8_component_anchor_reproduction.zip, README lists all 13 Python steps plus C++ helper, JSON outputs. Reconstructed previous snapshot from the executed Boolean audit; no original local historical catalog. Geometry numerical, including high-precision disk degeneracy checks; GF2, row boundaries, and rational decoder exact. Several initial exploratory implementations timed out (Python disk pair search, unconstrained recursive cover, null cover); final versions completed, no incomplete experiment claimed as result. No CI, no master/atlas changes. Report-only commit. No independent full generator; conditional latent neighbor selection and common first-component-preserving pair births are the main advances. Next: derive the row-even pair-event chains from a shared orientation-sensitive nonlocal law, using near-unique inverse seeds as diagnostics rather than free templates.
