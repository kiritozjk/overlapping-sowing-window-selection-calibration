# Selection calibration and exact feasible outcomes for overlapping dry-spell windows

Research note v0.1. Jingkun Zhang, Independent Researcher (ORCID 0009-0002-5055-2527).

Sharp 45% to 85% selected-date success at 65% reported average under exact coordinatewise calibration, using same overlapping 21-day rainfall trajectories. General exact feasible success patterns: internal failure runs at least 15 days for 21-day windows excluding 7-day dry spells. Linear programs with physically realizable outcomes and exact DP checks. Selection calibration is established; new candidate contribution is exact dry-spell trajectory constraints. No empirical or global priority claim.

Reproduction: run Python 3 verify.py with NumPy/SciPy, compile main.tex using Tectonic; verify SHA256SUMS. All checks internal, no external peer review. See PRIOR_ART.md. Astra and ChatGPT contributed mathematical work; AI collaborators are not scholarly authors.

Supplement (SUPPLEMENT.md): exact trajectory support and necessary-and-sufficient O(m) marginal-coherence inequalities for every W>=K>=1. Run verify_extension.py for exact enumeration of 81,534 trajectories over 147 parameter triples and 1,050 independent LP comparisons. Minimum up/down-time polytope theory is prior art; the contribution here is its exact dry-window interpretation. The original PDF is unchanged.

## Published version and archive

- [GitHub release v0.1](https://github.com/kiritozjk/overlapping-sowing-window-selection-calibration/releases/tag/v0.1)
- [Zenodo version DOI 10.5281/zenodo.24707126](https://doi.org/10.5281/zenodo.24707126)
- [Zenodo concept DOI 10.5281/zenodo.24707125](https://doi.org/10.5281/zenodo.24707125)
- Release commit: `30960116657539923bf335d8fd048827ad48f48f`.
- Downloaded Zenodo archive: 142,957 bytes; MD5 `7ffb993b1b23ef74f6578c8ea04a3fa7`; SHA256 `d33a237601ee6bc8cc171d4343b76d405f4ac91df4c1fb2fe5c0a7a02796b22d`. All 14 archived files matched the tagged Git blob hashes. Extraction integrity passed.

This DOI entry is a post-release update to the main branch README only. The immutable tag and archived SHA256SUMS apply to the published snapshot, not this updated README. Publication and archiving do not constitute peer review or a verified claim of global priority.
