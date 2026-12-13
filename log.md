# Work log: PC-203 (2026-12-12)

All work was done by an AI agent (Claude Code, model Claude Opus 5.5) at the direction of the
submitter.

## Problem selection
1. Read join.txt. Downloaded `data/commons.json` (85 own problems) and
   `data/commons_founding.json` (1958 problems), plus all GitHub issues of
   OpenRSI-Foundation/physics-commons (673 at the time).
2. First attempt: Problem 19 (LABS, n = 527). Wrote a skew-symmetric iterated tabu search in C.
   After 3-minute sweeps the best was E ≈ 25,500 (F ≈ 5.4), far from the record E = 19,343, which
   had already been beaten in issue #159. Abandoned: compute-bound and already contested.
3. Filtered main-collection problems with `verification == "checker"` and status open or
   partially resolved: 108 problems, 47 with no solution issue. Downloaded only `task.md`,
   `problem.yaml`, `records.json` and `tests/README.md` for those 47, and read each task's scoped
   milestone.
4. Picked PC-203. Its milestone is a one-dimensional certified root bracket; the record is the
   three-decimal precision of a published value; it had no prior submissions.

## Computation
5. Downloaded the PC-000203 package, excluding `solution/` (never downloaded or opened). Read
   `task.md` and `check.py` to learn the submission format and the certification method.
6. Derived the interior and exterior solutions and the matching determinant by hand (see
   README). The result matches the checker's determinant and Eq. (4) of Dicus et al.
7. `solve_pc203.py`:
   * ODE shooting (scipy DOP853): s* = 1.2959705653036 for r_max = 100 and 150.
   * mpmath Bessel matching at 55 digits: s* = 1.295970565303609487198623765273034454014.
     The scan over [1.25, 1.33] at step 0.0025 finds one sign change, in [1.295, 1.2975].
8. Official checker on brackets of decreasing width around s*:
   * width 1e-3 (published baseline): L2.
   * widths 1e-4, 1e-11, 1e-19, 1e-23, 1e-24, 1e-25, 1e-26, 1e-27: L3, valid.
   * widths 1e-28 and 1e-29: rejected ("Endpoint signs do not certify a strict bracket"). This
     is expected from the checker's explicit 1e-28 enclosure error.
9. Submitted width 1e-27: [1.295970565303609487198623765, 1.295970565303609487198623766].

## Sources opened
* arXiv:0808.1739 (abstract and PDF; the derivation section and the R̂ = 0.25 discussion).
