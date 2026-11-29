# E8 Boolean orbit occupancy and phase-wise degree obstruction

Base 9250be4432eac30fd9fc075faff34d76b3a4b6b7. Frozen reviewed reconstructed atlas, 15 nodes, 53 segments / 50 atoms, 42 triangles, T=±1^4, C=R(7.5°)±e_i, original P, original right multiplication g=(-1-i-j-k)/2. No new grid, scaling per rune, orientation, defect source or change to rational decoder. Original 40-line catalog unavailable. The two inherited global affine calibrations of the same projection are not independent historical observations.

## Reproduction checks

Reconstructed all masks directly from render_futhark_atlas.py. For each of 64 latent pairs, use the actual physical midpoint of its two visible phases; divide centered projected coordinates by the documented global axis scales (1.33661335,1.32845388) and (1.35207044,1.2795411). These rounded scales reproduce the published orbit flux ranks 35/35, joint43; distinct nonzero fluxes 58/56; 1903 distinct aggregate target syndromes for 2024 unordered triples; joint full phase rank131, cross-only rank117 including seed parity. The fixed latent transition (9,10) in original labeling corresponds to negative sign-product T vertex 1 paired with positive sign-product T vertices 3 and 5, costs .2683977526/.2673121347. Containment strictly separated from boundary at 1e-10. This is a reconstruction from the reports, not a byte-for-byte replay of their unavailable local scripts.

## Boolean degree filtration of odd orbit occupancy

Each T half has three independent sign bits, fourth determined by product. The 64 latent pairs are therefore a six-dimensional Boolean cube (set bijection, not group isomorphism Q8×Q8 ≅ additive F2^6). Write odd occupancy f(x1,x2,x3,y1,y2,y3) in unique squarefree algebraic normal form over F2; x refers to negative sign-product half and y to positive. Even cardinality is equivalent to absent degree-six monomial. Any function of degree≤5 automatically even. Evaluate monomials on all 64 labels and map their binary truth tables to flux syndromes W. No enumeration of arbitrary truth tables necessary; exact GF2 linear algebra, all 2024 target triples.

Degree | domain dimension | ranks pair/H12/joint | feasible triples pair/H12/joint | max disjoint packings pair/H12/joint
---|---:|---|---|---
0 | 1 | 1/1/1 | 0/0/0 | 0/0/0
1 | 7 | 7/7/7 | 0/0/0 | 0/0/0
2 | 22 | 21/21/21 | 24/28/0 | 4/3/0
3 | 42 | 32/32/36 | 290/440/109 | 7/7/6
4 | 57 | 35/35/43 | 2024/2024/2024 | 8/8/8
5 | 63 | 35/35/43 | 2024/2024/2024 | 8/8/8

Thus minimum maximum Boolean degree is four in relaxed aggregate-only model. Exact recursive packing on 109 joint cubic triples (1236 memo states) confirms six, so at least two of eight masks must have degree≥4. This is an algebraic degree bound in specified sign coordinates, not a physical interaction-body count or bound on real polynomial thresholds. Degree4 image equals unrestricted even-mask image; high capacity, not selection. Affine changes of independent sign bits preserve degree.

## Separate-half degree obstruction and exact dual certificate

Restrict bidegree to (r,s) in the two triples of bits. Maximum joint disjoint packings, rows r=0..3, columns s=0..3:
0 0 0 0
0 0 1 1
0 2 7 8
0 2 8 8

Bidegree(2,2) means every row and column of 8×8 mask has even parity (degree≤2 on three bits iff even truth table). Image joint rank42 versus43 unrestricted; 1393 compatible triples. Extract linear functional from GF2 elimination, supported entirely on H12 triangle coordinates. Its triangle list in canonical 0-based node numbering:
(0,6,7),(0,7,11),(2,3,9),(2,3,14),(2,5,6),(2,6,13),(2,8,14),(2,9,13),(4,7,8),(4,7,13),(4,8,12),(4,12,13),(5,6,12),(5,11,12),(6,7,13),(7,8,11),(8,11,12),(9,12,13).
On orbit flux columns this functional is exactly alpha(row) XOR beta(column), in lexicographic sign order:
alpha=00001111, beta=01110001.
Hence any row/column-even mask has zero functional. Target values are 1 exactly for Fehu,Tiwaz,Mannaz, 0 for other21; all24 aggregate parity is 1, exact obstruction to a partition into eight bidegree(2,2) masks. At least one cubic-in-one-half contribution necessary. This invariant is derived by inverse analysis, not a geometry-only forward selector.

## Restricted fourth-order directions

Joint cubic quotient has dimension7 in full orbit flux space. None of the 15 degree-four monomial columns, nor any pair, spans total target residual modulo cubic image. One 3-column set suffices for aggregate-only complete cover: x1*x2*x3*y2, x1*x2*y1*y2, x2*y1*y2*y3. Its quotient rank3, 145 feasible triples, packing8. Search uses total residual first, exact GF2 and small numerical packing MILP. This is a minimum number of additional monomial directions in this coordinate basis, not unique or coordinate-invariant; coefficients and choice inferred from target. No phase-wise claim for these three terms.

## Full phase restriction with common latent pair

For each orbit let c0,c1,c2 be joint ordered three-phase readout columns in both calibrations, c0 latent initially. Fix latent pattern l=0 or precisely pair(9,10), exactly two templates with latter. An arbitrary seed per orbit is (l,u,u+f+l) over F2, where u is unconstrained and f is the odd occupancy polynomial. Joint phase output is sum u(c1+c2)+f*c2+l(c0+c2). This representation exactly parametrizes all seeds with prescribed latent and polynomial constraints. Test all 12144 ordered distinct triples; parity automatic for degree≤5 and even latent seed. No target-dependent frame changes.

Degree | joint phase rank for homogeneous part | distinct unordered triples with latent0 / fixed pair | exact cover with two latent templates
---|---:|---|---
2 | 86 | 0/0 | no
3 | 105 | 34/1 | no
4 | 114 | 601/199 | yes
5 | 116 | 1208/484 | yes

Within degree≤4 model, minimize number of degree4 templates; optimum7. Independently exact combinatorial certificate: all 100 disjoint pairs among 35 cubic-compatible (triple,latent flag) options were tested for completion using the degree≤4 options with exactly two latent templates; no completion (9258 memo states). Explicit cover:
Fehu/Ingwaz/Laguz, Thurisaz/Othala/Wunjo (latent), Ansuz/Tiwaz/Mannaz (latent), Raidho/Kenaz/Uruz, Hagalaz/Nauthiz/Dagaz (cubic), Jera/Algiz/Eihwaz, Sowilo/Isa/Perthro, Berkano/Gebo/Ehwaz.
Track GF2 elimination coefficients, reconstruct eight 192-bit seeds; exact joint phase replay, same bits in both frames. Odd occupancy counts 28,26,24,32,28,30,30,30 (not minimized). Rational decoder independently computes particular edge solution from syndrome then minimizes over 16384 root-fixed cuts with integer weights w*44200; all24 unique atlas masks, min gap3/20. Seven-quartic bound is conditional on degree≤4 and fixed-pair model; not a bound when degree5 or arbitrary latent patterns allowed. Triple ordering inferred, not historical order.

## Scope / next step

Local reproduction archive e8_boolean_orbit_reproduction.zip contains executed audit.py, results.json and run.log. Python NumPy SciPy. Geometry floating with rounded inherited calibration scales; GF2, exact packing certificates and rational decoder integer arithmetic; MILP for other packings and cover construction. All stated finite computations completed. No CI, no master/atlas changes. Report-only commit. No independent full generator. The result excludes low Boolean degree of odd occupation but does not exclude low-degree real-valued fields followed by nonlinear thresholding. Need derive a common orientation-sensitive nonlinear law from original geometry (rather than fit eight polynomial coefficient vectors); compare with null atlases before treating the minimum degree as rune-specific. The variational link between projected root transition cost and rational decoder weight is still unresolved.
