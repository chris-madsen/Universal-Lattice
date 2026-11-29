# E8 weighted dynamics, least-action dominance and thermal obstruction

Base dcbf8d8c180898b39fd545b4e8bbefd3eecde6d9. Frozen reviewed reconstructed atlas, 15 nodes/53 segments/50 atoms, 42 triangles, T,C,P,g, two inherited global affine calibrations, row-even anchored model, latent pair (9,10) in exactly two templates. Original 40-line catalog absent. No geometry, decoder, atlas or master changes. Reflected Q remains inverse-discovered, not independently established.

## Minimal weighted Markov quotient

For each antipodal b-axis define m_i=D_i-D_-i and t_i=D_i+D_-i-1, with m_i^2+t_i^2=1. Row-even parity means m has even support. On full even masks (128), involution C:D_i -> 1-D_-i preserves m and negates t. Previous 41-state moment quotient discards all t.

In each transported physical phase midpoint coordinates are d(a,b)=u(a)+v(b) with v(-b)=-v(b). Thus squared-displacement cost L=sum over two phases ||d(a,b)-d(a,b')||^2 is independent of row and invariant under simultaneous endpoint inversion. On two distinct antipodal axes its four endpoint costs have two sign-product levels, unequal for every tested axis pair in both calibrations (min spread .0620575239983/.061-scale as recorded in weighted_graph.json; numerical inputs). Consequently C is an automorphism of any pair-flip generator with rates depending only on L. Quotient states: zero moment8 (16 even completions modulo C), each of24 root moments2 (4 completions modulo C), each of16 corner moments1. Total72.

Minimality among strong lumpings refining the m partition: for two zero axes i,j, transition to moment m+e_i+e_j uses a unique choice of endpoints. Its cost determines t_i*t_j because two sign-product costs distinct; all relative signs thus observed, leaving only common sign undetermined. For the other three costs V=sum w, lengthV=sum length*w, sqV=sum length^2*w with w=1-(p dot tangent)(q dot tangent), all four endpoint costs of every axis pair are distinct (minimum separation across frames/rows/costs .0001559633). The same one-transition observation determines both zero-axis signs, hence full128 states required. These arguments apply to strictly monotone cost-to-rate functions and state-independent pair rates; numerical nondegeneracy checked at 1e-10. No claim for arbitrary rates or state-dependent interactions. Exact finite partition refinement on rate-label counts and numerical refinement with exp(-beta cost), beta .1,1,10, and reciprocal cost confirms all rows in both frames (41->72 for L, 41->128 otherwise), no further rounds needed. Number72 alone does not establish E6 root geometry.

## Why weighted convolution alone cannot select templates

For a fixed state, row, phase, arbitrary strictly positive state-independent pair rates r_g, generator A f(D)=sum_g r_g[f(D XOR g)-f(D)]. Pair toggles generate all128 even masks. Characters chi_K=(-1)^{|K intersect D|}, indexed by subsets modulo full-set complement, diagonalize A with eigenvalues -2 sum_{g: |K intersect g| odd} r_g. Eigenbasis independent of geometric weights; unique stationary distribution uniform. In particular E[(-1)^D_i(t)]=(-1)^D_i(0) exp(-2t sum_{g containing i}r_g), so sign of each marginal bias cannot reverse. This is an analytic limitation of state-independent symmetric pair-flip kinetics, not arbitrary quantum, transient joint-mode or state-dependent dynamics.

## True minimal pair-event action in the anchored inverse model

For each cost and frame, Dijkstra on all128 row masks gives minimum cost from empty configuration using actual24 nearest axial pair flips. Positive weights; verify reconstructed paths, mod-2 boundary and all Bellman inequalities to 1e-9. Sum row costs for both physical families using the same two-visible-phase transition cost per raw orbit pair, as prior convention. Latent costs cancel between covers with exactly two identical transitions.

Independently regenerate all842 compatible physical seeds (421 ordered triple/latent choices, two kernels per choice) from all12144 ordered distinct triples with exact GF2 rank111 and fixed latent mask. Verify equality with prior census. Exact combinatorial dynamic programming over all candidate covers, using numerical costs (tie tolerance1e-10), gives separate minima:

frame | cost | min total | reflected witness
---|---|---:|---:
0 | L |103.039518|113.774402
0 | V |381.707548|421.728393
0 | lengthV |193.482471|213.437485
0 | sqV |98.198978|108.721181
1 | L |106.234308|117.215105
1 | V |380.904900|420.930913
1 | lengthV |196.205102|216.200537
1 | sqV |100.885530|111.724534

A single competing complete cover, found by minimizing sum of eight normalized costs, strictly improves all eight by 7.64–9.28% (each frame/cost ratio recorded). Its physical bit count424 vs454. Its sum Q is strictly higher by exact rational 44255242875067205133888226618379/40000000000000000000000000000000 (~1.10638107188), using literal decimal P. Same two latent flags, different rune triples:
Jera/Tiwaz/Perthro (latent), Eihwaz/Isa/Raidho, Thurisaz/Othala/Berkano (latent), Mannaz/Ingwaz/Ehwaz, Uruz/Algiz/Ansuz, Wunjo/Kenaz/Hagalaz, Fehu/Nauthiz/Laguz, Dagaz/Gebo/Sowilo.
Exact joint syndrome replay and independent rational decoder all48 frame/glyph cases, strict minimum gap3/20. Thus no nonnegative combination of these additive costs (minimize) and sum Q (maximize), with at least one positive coefficient, selects the earlier unique reflected witness over this competitor in the anchored inverse family. This does NOT contradict uniqueness conditional on the hard reflected even-axis-order constraints; competitor is outside that stricter class. All path comparisons numerical with substantial strict gaps; Q and replay exact. Not a forward generator: cover is selected from target-compatible options.

69 of128 target row blocks (all16 profiles) also have an alternative with same occupied count, strictly higher Q and lower action in all eight metrics; none of those alternatives preserves the same signed m. This excludes an independent-row objective of these costs plus arbitrary count-only penalty, not arbitrary odd response.

## Local kinetic integrability and a parameter-free-in-glyphs forward test

For x_i=1-2D_i, endpoint-local rates r_g(D)=exp[-beta c_g + beta/2 (H_i|j x_i + H_j|i x_j)], g flips i,j. Log forward/reverse ratio is beta(H_i|j x_i+H_j|i x_j). For two adjacent flips g=(i,j),h=(i,k), commuting square circulation is 2 beta x_i (H_i|j-H_i|k). Thus reversibility iff endpoint coefficients independent of neighbor (all incident pairs), in which case Gibbs potential sum_i H_i D_i suffices. Exact algebraic criterion for this endpoint-local rate class, positive beta. Nonzero circulation is not alone a selection law.

Separate geometry-only generator module (no atlas or witness imports, but retains inverse-discovered Q). Eight states s are the negative sign-product T half B in lex order. For row a and phase p, anchor is P physical(s*g^(p+1))/2 in corresponding frame. For each endpoint pair, u,v are projections along unit tangent of the two centered endpoint displacements from anchor in that phase. Test H_i|j=Q_i+1-||d_i-anchor||^2 (radial, reversible), Q_i+1-u^2 (tangent), or Q_i+1-u*v (pair_w); analogous H_j. Barriers L or V summed over both phases. beta=.25,1,4, both frames, 36 configurations. These are exploratory geometric ansatz choices, no fitted coefficients and no target used to generate physical masks, not a fully blind study because Q was previously inferred. Compute unique stationary probability on128 even masks in each of128 state/phase/row blocks, take maximum-probability configuration, form eight physical templates. All4608 numerical solves positive/normalized to tolerance, max residual <4e-15, no ties at1e-10. Radial all0 circulation; tangent/pair_w all128 blocks nonzero. Separate evaluation on fixed outputs allows both latent flag options independently as relaxed upper bound, same generated bits read in both frames. All36 models give zero exact target syndromes in either frame, not even one complete triple. Does not exclude other rates, times, state couplings, or alternate probability readouts. Important next step is genuine collective inter-row/inter-phase dynamics, not simply local irreversibility.

## Finite-temperature elimination of even occupation

For previous fitted reciprocal energy F_s(D)=sum QD-k^T B-k^T K M+h_s^T M, condition on signed m and tau=B+KM. Trace out all even completions exactly. For beta>0 (maximization convention):
log Z_s(beta,m)= beta F_s^red(m) + sum_{m_j=0} log(1+exp(-2 beta |Q_j-tau_row|)).
Equivalent softplus replacement of the zero-temperature 2 max(0,Q_j-tau_row). This is an exact equilibrium marginal for this energy class, not a Markov lumpability statement.

For each of eight targets compare zero signed moment (all64 axes zero) and prior explicit higher-energy competitor from dynamics.json (conditionally maximize its even completion). For large beta, log weight gap >= beta Delta F - N_target log2 with Delta F>0. For small beta compare zero moment, using log2-beta d <= log(1+exp(-2 beta d)) <= log2 for d>=0. Rational enclosure .693<log2<.694 verified by positive atanh(1/3) series and tail bound. Choose rational cutoffs .36,.45,.47,.42,.48,.41,.51,.44 for states0..7. Verify strict positive low-beta lower bounds (minimum1.7518279628) on entire [0,cutoff], and strict high-beta lower bounds (minimum .5504349554) at cutoff and increasing thereafter. All checks exact Fraction arithmetic, not a temperature grid or floating proof. Thus for every beta>0 and each of eight states, target signed moment is not a global maximum of the marginalized Gibbs distribution under the specific previous learned energy. Even entropy cannot rescue that witness. Does not exclude other coefficients, objectives or nonequilibrium steady states.

## Reproduction and limits

Local archive e8_weighted_dynamics_reproduction.zip, 34 files: README, seven executed steps weighted_graph.py, lumping.py, action.py, verify_action.py, kinetic.py, evaluate.py, thermal.py, inherited dependencies, data and logs. Python NumPy SciPy. All seven steps rerun in sequence successfully; initial kinetic JSON serialization error corrected. Archive integrity tested. GF2, decoder, Q and thermal certificates exact; geometric costs, partition numerical checks and stationary solves floating. No CI. Report-only commit. No independent full generator, no historical claim. Main advances: exact structural distinction between 41/72/128 states, additive least-action Pareto counterexample to the prior reflected witness, and all-temperature exclusion for the fitted reciprocal energy. Next seek nonlocal geometric interaction linking row and phase configurations, with actual generating dynamics evaluated independently of target, rather than treating compatibility, local stability, or inverse minima as generation.