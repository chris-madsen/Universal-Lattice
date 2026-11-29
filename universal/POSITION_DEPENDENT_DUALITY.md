# Position-dependent dual-face coupling

Frozen reviewed atlas and two-polytope configuration, 50 atomic edges of the 53-segment scaffold. All nine previously feasible inverse face/complement partitions. No changes to the projection, polytope positions or glyphs. Pair frame is numerical, not an exact embedding.

## Shared projected ray: position groups

Require the same projected normal direction modulo pi for edges sharing a feature; hidden normal components and face choices may differ by edge. Exact C++ joint row-bijection search on inherited numerical angular-cell domains. In both canonical and pair-recovered frames:
- Midpoint squared radius (nine groups): only partition 1 feasible; other eight excluded with no solver limit reached. One common witness independently checked against all 50 columns in both frames.
- Midpoint polar angle modulo pi: only partition 1 feasible.
- Distance of supporting line from center, direction plus absolute distance of line, direction plus midpoint radius, midpoint/direction modulo central inversion: partitions 1–5 feasible; 6–9 excluded.
- Supporting line (signed offset and direction): all nine feasible.
- Midpoint-only free angles: timed out in both frames; unresolved.

Partition 1 conflicts with earlier signed dual-face intersection condition (only 6–9). The radius has nine classes whereas 31 distinct incidence profiles exist; radius alone cannot determine a unique pair of active vertex masks.

## Affine radial angle law

Let r be midpoint distance, L=min and H=max squared radii of the four left-mast atoms. The mast T face is a facet with common projected normal along one of four coordinate-axis rays. Any affine angular law modulo pi must have the form

theta(r) = arg(P e_j) + pi*k*(r^2-L)/(H-L) mod pi

for integer k. Canonical radii are integer multiples of 1/16, L=17/16 and H=32/16, so k modulo 15 exhausts the affine laws: 60 cases. Six feasible (zero-based axis j,k): (2,3),(2,7),(2,12),(3,3),(3,8),(3,12). All directly verified for every column.

Pair frame L=1.947777881, H=3.676459323 (rounded), k=-12..12 tested: 100 cases, 12 feasible, all directly verified. Of four common parameter pairs (accounting for canonical periodicity), exactly one admits a common row bijection in both frames: j=2,k=3. C++ found it in 198 search nodes; direct angular-cone domains verified all 50 columns in both frames. In one-based notation j=3, projected e3 is vertical. Canonical angles reduce to 18,54,90,126,162 degrees (five unoriented rays, 36-degree spacing). This is a fitted compatibility law, not evidence of fifth-order symmetry in F4. The recovered pair frame does not have those exact five angles.

Common witness mapping (not unique labeling): T vertices lexicographic signs (-1,+1)^4, IDs 0..15: Algiz, Tiwaz, Ehwaz, Berkano, Isa, Eihwaz, Raidho, Laguz, Gebo, Jera, Dagaz, Perthro, Ingwaz, Sowilo, Wunjo, Ansuz. C IDs 16..23 = rotated (-e1,+e1,-e2,+e2,-e3,+e3,-e4,+e4): Uruz, Kenaz, Nauthiz, Fehu, Hagalaz, Othala, Mannaz, Thurisaz.

## Positional ray and provenance checks

Rays from center to midpoint, endpoints, either, with 90-degree rotation allowed, nearest intersection point, or any intersection within 0.2 of endpoints or midpoint all fail for all nine in canonical, pair and H12 frames. Midpoint radial direction plus arbitrary constant offset is also impossible analytically: the four left-mast atoms share a facet, but their center-to-midpoint directions differ modulo pi.

Rays to either endpoint of any same-owner source line within 3.5 degrees of the canonical tangent permit all nine; source-line midpoint rays fail. Closest one or two source lines (including ties) fail all nine; closest four or eight permit all nine, for both max endpoint distance to extended line and finite source segment. These remain relaxed inverse choices, not a unique source correspondence.

At tolerance 0.2, only 14/50 atomic edges (9/42 used) have both endpoints near the same owner source supporting line whose angle differs from canonical by <=3.5 degrees, in both recovered frames. 0/50 have both endpoints within 0.2 of the same finite source segment under those conditions. Including C diameters does not change counts. Snapping endpoints to nearest intersection-cloud points gives 20/50 extended line matches in pair frame and 16/50 in H12. This is stronger metric correspondence than 53/53 angular support; it does not contradict the angular witness.

## Reproducibility and limits

Local executed scripts and outputs bundled in position_duality_reproduction.zip. Combinatorial search uses exact binary masks; angular cones, frame recovery and geometric tests use numerical tolerances. Free-midpoint solver and an inefficient affine-radius prototype stopped; subsequent finite affine searches completed. No CI run. The user's original glyph source is unavailable; unchanged reviewed reconstruction is the target. Normal components, polarity, and face selection still learned from target matrix; no independent face-pair selection rule, unit state, generator or historical order established.
