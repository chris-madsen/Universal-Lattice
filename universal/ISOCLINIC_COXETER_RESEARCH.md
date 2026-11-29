# Isoclinic Coxeter factors

Frozen T + C16 rotated by 7.5° in XZ and YW, original central_bundle:3, 53 segments / 50 atoms, reviewed atlas. The canonical unit 24-cell is used only as state coordinates. No fivefold radius law. The pair witness remains angular, not an exact metric embedding.

## Exact factorization

In quaternion coordinates (w,x,y,z)=(1,i,j,k), the original R is right multiplication by cos(pi/24)+j sin(pi/24); R^12 is right multiplication by j. For every Coxeter element c, c=c^3 c^-2, with opposite-handed isoclinic factors of 90° and 60°. Also c=(c^3)^-1 c^4, commuting factors of orders 4 and 3.

Exact doubled-integer Hurwitz quaternion products give the entire 96-member conjugacy class as q→a q b or q→b q a, where a∈{±i,±j,±k}, b=(1±i±j±k)/2 (independent signs). All 96 permutations distinct; factors exactly c^3 and c^-2. Thus 96=2×6×8.

Numerical matrix checks at 1e-8: 64/96 of c^3 commute with the original generator J, exactly the 64 whose transported c^3 is a physical isometry of the pair; 48/96 of c^2 commute; 16/96 both commute; 16/96 c^3=±J and none of the normalized c^2 complex structures equals ±J.

In the prior inverse XOR domain, eight inverse-equivalence orders work for each of partitions 4 and 5, i.e. 16 individual elements including inverses, and 16 order×partition cases. All use a=±i or ±k, none a=±j, regardless of handedness. Half have c^3 a physical isometry. In that half the same-handed 60° axis has absolute scalar product 1/sqrt(3) with J; in the other half the same-handed 90° axis is orthogonal. These restrictions are conditional on inherited face/common-ray and arc XOR domains.

## Factor predicates and mixed interactions

Each 12-cycle is indexed by (t mod 3,t mod 4). Allow independent Boolean functions of the indices, separately per edge and orbit. XOR, shared XOR, AND, OR each fail 432/432 (48 orders × nine partitions) at initial domain check. Singleton profile alone excludes separable XOR.

Subtract first row and first column over GF(2) in each 3×4 orbit table. The residual 2×3 rank equals the minimum number of rank-one mixed Boolean terms after arbitrary row/column terms. Rank≤1 per orbit, total≤1, total≤2 each fail 432/432. Two rank constraints also tested on the 16 earlier arc XOR cases: all 32 fail. Inherited domains therefore require at least one profile with total mixed rank≥3. No independent activation law follows.

## Geometry of arc centers

In the 16 earlier successes, lift midpoint, tangent, perpendicular normal, endpoints or perpendicular foot via P^T, project to the two intrinsic eigenplanes, allow any angular or dot-product cutoff and either polarity, retain contiguous arcs. All 36 feature pairs plus freely selectable features per edge/plane, two frames, two scores: 2368 cases, all fail. Next apply original R^k to lift, common k=0..23 across all edges (sign equivalence), free angular cutoffs; six same-feature rules or independently selectable features per edge/plane. 224 cases each testing all 24 phases, all fail; max six search nodes. Not a rejection of general hidden lifts or nonlinear phase laws.

## Exact replay

Replayed previous order-11 partition-4 XOR witness and asserted all 24 atom sets equal to target. In this fixed mapping, minimum-total-width per-edge arc choices give 160 active atom-state incidences and four cancelled incidences: edge 24 Raidho, 27 Ehwaz, 37 Thurisaz, 39 Eihwaz. This is not a universal minimum across mappings. Matplotlib atlas displays both exclusive contributions and cancelled edges. Arc parameters remain learned from the target.

Local reproduction archive isoclinic_coxeter_reproduction.zip contains executed scripts, data, solver, outputs and plot. No solver limits hit. Exact quaternion and mask arithmetic; geometry uses floating angles and inherited cone domains. CI not run. Report-only commit; master/atlas unchanged. No independent rune generator or historical derivation established.