# Hidden normal coupling

Frozen reviewed atlas and T + rotated C16 pair; no change of projection or glyphs. Extend POSITION_DEPENDENT_DUALITY.md with theta=pi/2+3*pi*(r^2-L)/(H-L) mod pi in each frame. Pair embedding remains approximate.

## All compatible vertex mappings

The bitmask solver exhausts the domains for the sole compatible partition (partition 1) in 1000 nodes. 32 distinct global bijections; each independently checked against all 50 column domains in both frames. Eight antipodal pairing configurations. Five pairs are invariant: Algiz/Ansuz, Dagaz/Eihwaz, Ehwaz/Sowilo, Gebo/Laguz, Kenaz/Uruz. Each has disjoint atomic edge masks. No unique absolute vertex label; local +e1 of C may be Uruz or Kenaz.

## Hidden components

With orthonormal projection rows P and kernel basis K, normalize common planar ray u to unit length modulo sign, n=P^T u+K h. Infer proper faces and common polarity from atlas (oracle); empty/full shell imposes no normal constraints. 28 edges have nontrivial faces in both shells (24 direct, 4 complemented left mast); 12 T-only, 2 C-only, 8 unused. Independent gate/polarity rule still needed.

Seven affine feature sets for h=W f, with separate coefficients per shell: constant; ray; midpoint+ray; endpoints+ray; midpoint+tangent+ray; midpoint+tangent+length+squared radius+ray; squared radius+tangent+ray. All fail necessary normal equalities for all 32 mappings in both frames, before sign inequalities. Richest feature set minimum max equality residual across mappings (T/C) 0.358344/0.028349 canonical and 0.564699/0.028239 pair. Numerical linear algebra, not symbolic certificates. One mapping tested quadratic/cubic feature sets: quadratic midpoint/tangent/u fits equalities but fails T forced-sign inequalities; cubic fits forced-sign inequalities with 168 coefficients per shell, not verified as a full deterministic generator.

## Coupling h_C=H h_T

Left mast fixes both hidden lifts. Required scale 0.0935677433 or 0.4603676199 across mappings, excluding orthogonal H with normalized shared projection. Mast-calibrated scaled rotations/reflections pass at most 17/28 both-active columns canonical, 15/28 pair. Identity at most 11/28 both frames; negative identity 12/28 canonical, 9/28 pair.

For arbitrary linear H, prescribed C lifts span 2D, excluding singular H. Solve for G=H^-1 by T normal equalities on columns with uniquely prescribed C lifts. All 32 mappings in each frame have rank-four consistent systems, uniquely determining invertible candidates. Test full relative-interior cone constraints by LP with either common sign. No candidate passes all 28 columns. Best 15/28 canonical, 18/28 pair. Reject homogeneous linear cross-coupling, even with separate H per frame and oracle gates. Does not reject cross-coupling depending on visible components, arbitrary nonlinear functions, or other radial laws.

## Five rays and phi

Canonical squared radii j/16, j in {1,4,5,9,13,16,17,20,32}; L=17/16, H=32/16. Hence theta=90+36*(j-17) degrees mod 180, giving five rays arithmetically. Pair frame six distinct rays within numerical precision: 31.4458604,71.9278139,90,96.9320172,137.4139707,161.0773991. The identity phi=2 cos36 degrees does not supply independent evidence of a rune-generating mechanism or fifth-order F4 symmetry.

Local scripts hidden_mapping_enumeration.cpp, enumerate_hidden_mappings.py, audit_hidden_normal_lifts.py, audit_hidden_coupling.py, audit_hidden_all_mappings.py executed and delivered with dependency snapshots/results in reproduction archive. CI not run. No independent line-activation law established.
