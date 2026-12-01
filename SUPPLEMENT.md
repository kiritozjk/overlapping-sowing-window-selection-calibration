# Supplement: exact coherence for all dry-run window widths

Research note v0.1, Jingkun Zhang, Independent Researcher (ORCID 0009-0002-5055-2527). Supplement to main.pdf. December 1, 2026. CC BY 4.0 for original scholarly text; MIT for original code. Astra and ChatGPT contributed to the research workflow; AI tools are not scholarly authors.

## Definitions and scope

Let W >= K >= 1 and m >= 1 be integers. A binary wet/dry trajectory has m+W-1 days. Candidate i is successful (Y_i=1) if its W-day window contains no K consecutive dry days. Put L=W-K+1 and U=max(1,K-L+1). A run is internal if it has both a preceding and a following opposite symbol.

**Theorem 1 (exact trajectory support).** A binary string y of length m is attainable if and only if every internal 0-run has length at least L and every internal 1-run has length at least U. The first and last runs are unrestricted by these minima. This includes W=21,K=7 (L=15,U=1), the case studied in the main note.

Proof. A maximal dry run of length at least K from day s through e causes failures precisely at candidate indices in [s-L+1,e-K+1] intersected with [1,m]. An untruncated interval has length at least L. An internal 0-run is a union of such intervals, none of which can be truncated at an endpoint, so its length is at least L. If L<K, two successive qualifying maximal dry runs have s' >= e+2, so the intervening successful gap between their untruncated failure intervals is at least 1+K-L. These intervals cannot touch or overlap in this case; clipping at the outer boundary does not affect an internal gap. If L>=K, the required minimum success run is simply one.

Conversely, for each maximal 0-run [a,b] set a dry segment from day a+L-1 through b+K-1, replacing the start with 1 if a=1 and the end with m+W-1 if b=m. Each such segment has length at least K (also for a boundary run), and its failure interval clipped to [1,m] is exactly [a,b]. For consecutive 0-runs with endpoints b,a', the number of intervening wet days is a'-b-1+L-K, at least one because the internal success run has length at least U. Set all other days wet. For the all-zero and all-one strings use the all-dry and all-wet trajectories, respectively. This proves exact attainability. In particular, the main note's L-only criterion is valid when L>=K, including W=21,K=7. It must not be applied without the additional success-run constraint when L<K.

**Theorem 2 (exact marginal coherence).** Let p_i in [0,1] be proposed marginal success probabilities, and for j>=2 define d_j=max(0,p_(j-1)-p_j), u_j=max(0,p_j-p_(j-1)). There exists a distribution of wet/dry trajectories with P(Y_i=1)=p_i for all i if and only if, for every i,

    p_i + sum_{j=max(2,i-L+1)}^i d_j <= 1,
    p_i >= sum_{j=max(2,i-U+1)}^i u_j.

Empty sums are zero. For the W=21,K=7 case the second inequality is automatic. The test takes O(m) arithmetic operations with rolling sums.

Necessity. On any allowed path, each 1-to-0 transition at j occupies state 0 at i whenever j<=i<j+L, even when the horizon ends before j+L. The corresponding transition events for j in that interval are disjoint and contained in {Y_i=0}. Each event has probability at least d_j. The same argument for 0-to-1 transitions gives the U inequality.

Sufficiency. Construct a population on the nonatomic unit interval, initialized with a set of measure p_1 in state 1. Initially no point is locked because the leading run is free. Process times i=2,...,m. When p increases, switch exactly u_i of eligible 0 mass to 1, locking each switched point in state 1 for U dates including i. When p decreases, switch exactly d_i of eligible 1 mass to 0, locking each for L dates including i. No simultaneous opposing switches are necessary. Before a downward switch, locked 1 mass is exactly the sum of u_j over j<i with j+U>i; these cohorts are disjoint. The second inequality guarantees p_(i-1)-locked mass >= d_i. Before an upward switch, locked 0 mass is the sum of d_j over j<i with j+L>i; the first inequality guarantees enough eligible 0 mass. Measurable subsets of each eligible set of any required measure exist. Thus each step can be carried out, the prescribed marginals are attained, and each resulting binary path satisfies the internal-run requirements. Theorem 1 supplies a physical wet/dry trajectory for each possible binary path; assign its population mass to that trajectory. This proves sufficiency.

## Why it matters

Marginal predictions for overlapping sowing windows can therefore be checked for physical coherence without enumerating trajectories or solving a general linear program. Failure of a test means no joint wet/dry law has those marginals, not merely a poor calibration score. Passing the test does not identify the joint law or ensure selection calibration. The main note's LP bounds remain the method for sharp selected-date success under coordinatewise calibration. No empirical forecasting performance is inferred.

## Verification

Run verify_extension.py (Python, NumPy, SciPy). Exact enumeration compared the predicted and attainable supports over 147 parameter triples and 81,534 rainfall trajectories, without mismatch. An independent convex-hull LP was compared against the coherence inequalities in 1,050 seeded cases: 625 feasible, 425 infeasible, zero mismatches. These finite tests are supplementary to the proofs and do not replace them.

## Prior-art boundary

Minimum up/down-time constraints and associated binary-state polytopes are established in unit commitment. See Rajan and Takriti, *Minimum up/down polytopes of the unit commitment problem with start-up costs*, IBM Research Report RC23628 (2005); Bendotti et al., *The min-up/min-down unit commitment polytope*, Journal of Combinatorial Optimization 36 (2018), DOI 10.1007/s10878-018-0273-y; and *Generalized min-up/min-down polytopes*, Discrete Optimization (2024), https://www.sciencedirect.com/science/article/pii/S1572528624000458. Also see *Extended formulations for binary optimal control problems*, DOI 10.1007/s10107-024-02162-4. We do not claim the abstract minimum-run polytope is novel. The contribution claimed here is the direct exact mapping from overlapping dry-run windows and the consequent marginal-coherence diagnostic in the forecasting setting. This is a bounded prior-art screen, not a comprehensive novelty determination.
