# E8 variational feedback and exact D4 moment quotient

Base 40bda05209457ffa0d29e9d568838d55f289e75c. Frozen geometry, reviewed reconstructed atlas, 15 nodes/53 segments/50 atoms, 42 triangles, P, g, two prior affine calibrations, row-even anchored model, latent pair (9,10), exactly two exceptional templates. Original 40-line catalog absent. Prior reflected even field Q and unique inverse witness retained, not an independent generator. No changes to atlas, projection, decoder, or master.

## Antipodal variables and density obstruction

For each of four antipodal b-axis pairs in each of 16 physical row/phase blocks, write n_j=D_j+D_{-j}, m_j=D_j-D_{-j}. n=0,2 when m=0, n=1 when m=±1. A full-pair creation/removal leaves every signed moment unchanged. Use energy maximization with Q=-(p_y dot relative quaternion)^2.

Enumerate 477 alternative local selections that keep each signed mixed axis fixed and vary full/empty axes; exact rational Q differences. A common arbitrary penalty in row count k fails: 6 conflicting opposite count transitions. Even allowing arbitrary independent count functions for any TWO of state/phase/row, one omitted control, fails (24,11,25 contradictory grouped transition pairs for state/phase, state/row, phase/row respectively). Additive state/count + phase/count + row/count model LP margin -.2468005019; all three pairwise control tables sufficient numerically, not a forward law. 

Across two rows in a single physical phase, move a complete antipodal pair from higher-count row to lower-count row whose counts differ by2. This preserves total count, multiset of row counts (not ordered row counts), every signed antipodal variable, and even parity. 27 strictly improving transfers in10 of16 profiles,63 tied transfers. Thus any energy equal to sum Q plus arbitrary function invariant under these transfers cannot have all targets as global maxima; this includes arbitrary functions of signed moments and row-count histogram. It does not exclude arbitrary spatially indexed count interactions.

Express each row in common relative-quaternion antipodal axes with consistent signs and ascending Q levels. Only20 distinct even occupancy vectors occur. There are18 conflicting groups among35 distinct signed odd vectors if the even completion must minimize one common state/phase/row-independent row potential. Even allowing arbitrary local potential depending on TWO controls and signed odd vector leaves conflicts: state/phase6, state/row1, phase/row8. This follows because two different even completions of the same signed odd vector cannot both be unique optimizers of the same conditional objective. No claim for nonunique ground states.

## Collective threshold feedback (conditional, not a generator)

Let M_(p,r)=sum_j D_(p,r,j) (2 z_(r,j)), z=conj(sigma_a(b))*a, and G_p=sum_r M_(p,r). Fit a shared threshold of the form B(p,r)+sum_c <v_c(r),C_c>, C=(M_(p,r), M_(1-p,r), G_p,G_(1-p)). B has arbitrary common row/phase background, 16 coefficients; v_c linear in three independent raw a sign bits, 4x4 coefficients/channel, 64 total. No explicit state index or state-specific threshold table. The odd moments here are INPUTS from the prior inverse witness. LP maximum strict threshold margin .0422566768237; rational L1 witness has67/80 nonzero coefficients, all240 full/empty-axis inequalities checked exactly, min margin .0009973191253. This shows conditional feasibility of shared feedback, not fewer nonzero threshold coefficients than earlier pairwise tables.

Using only P_x or P_y or both projected moment components fails numerically (margins -.1793533,-.1976290,-.0815459). Every coordinate triple from four quaternion components fails; exact rational nonnegative dual certificates for all four triple subspaces, margins -.0287459784,-.0403164505,-.0028100123,-.0358223727. Hence any proper coordinate subset fails within this specific feedback class. Not an exclusion of arbitrary three-dimensional subspaces, nonlinear projections or other feedback architectures.

## A reciprocal scalar variational model and global counterexamples

Stack the 16 row counts in k, 64 quaternion moment components in M; B is the common background above and K maps M to feedback. A single scalar objective (maximize):
F_s(D)=sum Q_j D_j - k dot B - k^T K M + h_s dot M.
Variation with respect to k gives threshold B+KM; variation with respect to M gives reciprocal odd response h_s-K^T k. h_s is a shared Walsh polynomial, lexicographic state labeling from prior inverse witness, independent degrees in s and row a, arbitrary two-phase contrast. 16+64 shared background/feedback coefficients. All local moves preserve row-even parity.

Test all3584 two-bit flips across eight targets. For external degrees (s,a)=(0,1),(1,1),(1,2),(2,1),(2,2), numerical LP margins -.46501647,-.36681073,-.19922636,-.34383402,+.01822203. Last model uses472 scalar coefficients. All16256 alternative single-row even configurations (127 per each of128 blocks) feasible with margin .00203222446. L1 rational witness has437 nonzero coefficients, exact minimum objective advantage .0009901153970 over all single-row replacements. This is a local-stability certificate only. More coefficients than prior 401-nonzero threshold replay, so not an improved description-length result. All coefficients fitted from inverse targets.

Global control: for each state perform66 starts (all-zero, all-one,64 independent random row-even starts), exact maximization over128 choices in each row with other rows held fixed, random row order and fixed RNG. Candidate ordering floating; final objective differences evaluated exactly with rational coefficients. All528 runs terminate within14 sweeps, none reaches target, all have strictly higher objective than target. Per-state best positive gaps approximately48.51,47.76,39.56,57.92,47.46,49.02,58.73,39.40. Therefore this particular learned energy CANNOT be a global selector, despite exact local stability. Four additional finite LP counterexample-refinement rounds use two-bit comparisons, cross-state competitors/complements, violated row comparisons and new block-ascent candidates. All four LPs remain feasible, with positive margins .0182220,.00261538,.00203222,.00203222 and new higher-objective competitors each round. No exhaustive global optimum and no impossibility certificate for the entire 472-parameter class.

## Exact elimination of the even occupation

For fixed signed m, k contribution is linear and threshold tau=B+KM is fixed. For nonzero m_j, n_j=1; for m_j=0, choose n_j=2 if Q_j>tau and 0 if Q_j<tau. Equality permits either. Row parity is automatic: number of nonzero m_j is even. Therefore
F_s^red(m)=h_s dot M + sum_{m_j!=0}(Q_j-tau_row) + 2 sum_{m_j=0} max(0,Q_j-tau_row).
This is an exact algebraic maximization over all even completions; no atlas in conditional completion. For the fitted local-stability witness, all eight targets are recovered exactly when their signed m is supplied. This is conditional completion, not prediction of m. Reduced block ascent from34 starts/state (zero and33 random), all272 terminate with higher exact objective,0 targets, confirming the global counterexamples. Same per-state best gaps as above. 

A row has128 even binary configurations, but only41 possible signed moments. Sixteen blocks reduce from128^16 to41^16 possibilities (factor ~8.14e7) for this variational class; not a claim that the earlier full physical GF2 space has 128 independent bits (it has112). Reduction valid for the specified objective, not automatically for arbitrary weighted physical dynamics.

## Atlas-independent D4 moment geometry

This result follows from pair parity alone and does not use target masks, P, or learned coefficients. In orthonormal antipodal-axis coordinates m in {-1,0,1}^4 with even support. Thus
Mspace = {0} union {±e_i±e_j:i<j} union {±1}^4,
= 1+24+16=41.
It is the intersection of D4 root lattice with [-1,1]^4. Nonzero shells are a 24-cell (norm sqrt2) and tesseract (norm2) in these axis coordinates; not necessarily literal original physical shells. Relative quaternions provide a common orthonormal basis for all rows, with axis sign/permutation fixed in target audit.

Each elementary nearest axial pair event in the original K_(2,2,2,2) toggles two distinct antipodal axes. Its change in signed moment is exactly a D4 root. Enumerate128 row masks and24 generators per mask. Quotient graph has precisely all pairs of distinct moment states whose difference is a D4 root:
- zero to root:24 edges;
- root to root:96 edges, exactly graph of 24-cell;
- root to corner:96 edges.
216 undirected edges; unweighted vertex degrees 24,13,6 by shells.
Strong lumpability for uniform pair flips: for any initial mask realizing a moment m, outgoing transition count to m' is 2^k where k is number of changed axes originally nonzero. Fiber sizes16/4/1 for zero/root/corner. This quotient adjacency has row sum24 and characteristic polynomial
lambda^9 (lambda-24) (lambda-12)^4 (lambda-4)^6 (lambda+4)^18 (lambda+8)^3.
Exact integer characteristic polynomial and all transition multiplicities checked. Detailed balance with fiber weights; uniform original row mask stationary shell probabilities1/8,3/4,1/8. Irreducible quotient, self-independent equilibrium cannot by itself distinguish eight states.

Target diagnostic: 128 state/phase/row blocks have13 zero,94 roots,21 corners; all24 root types and10 corner types occur (35 distinct moments). This is not a rune-selection proof: for94 independent uniform draws from24 roots probability of seeing all24 is ~0.631308 by exact inclusion-exclusion. No calibrated target-specific p-value.

## Why actual geometric weighted pair dynamics is not autonomous on 41 states

For fixed row and fixed endpoint-pair flip rates, strong lumpability under projection to signed m holds iff all four endpoint sign combinations of each distinct antipodal-axis pair have equal rates. Necessity follows already at m=0: vary full/empty axis statuses, the same prescribed signed change selects a different unique endpoint pair. Sufficiency follows from uniform-case multiplicities within each axis pair. This assumes rates depend on chosen pair, not on current global configuration. 

Test the four prior physical transition costs L=sum squared phase displacements, V=sum w, length*w and squared-length*w, w=1-(p dot t)(q dot t), in both inherited calibrations. In every case0/48 row/axis pairs have equal four sign costs (tolerance1e-10), minimum spread across all tests .0103876. Thus rates obtained by strictly monotonic functions of these costs fail the lumpability condition; numerical geometry check, not symbolic equality theorem. Uniform D4 dynamics discards energy-relevant even occupation. A nontrivial orientation-only effective dynamics must account for conditional even states or use a different physical event law. The exact variational elimination above is not a dynamical equivalence proof.

## Reproduction and limits

Local archive e8_variational_moment_reproduction.zip. README lists eleven executed scripts, prior geometry/witness snapshots, logs, coefficient files, exact certificates and counterexamples. Python NumPy SciPy SymPy. All final computations completed. Exact rational checks for density obstruction, coordinate-triple feedback duals, local variational witness and counterexample energy differences; exact finite graph and spectral arithmetic; LP/geometry and block-ascent candidate ordering numerical. Refitting limited to four rounds by design. Report-only commit, no CI, no master/atlas changes. No independent 24-glyph generator or historical inference. Main advance: D4 moment geometry is derived independently of atlas; reciprocal energy is merely locally feasible and globally falsified for the learned witness. Next seek geometry-defined interacting dynamics on these D4 moments with even occupation accounted for, rather than continuing to infer arbitrary odd field coefficients or mistaking local stability for global generation.