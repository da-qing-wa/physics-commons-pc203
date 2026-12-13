# PC-203: certified 1e-27 bracket for the first Dirac threshold crossing of a 1/32-Compton-radius charged shell

**Result.** For the Physics Commons PC-203 checker model (bare, uniformly surface-charged
spherical shell of radius R = ħ/(32 m_e c), one-electron Dirac operator, κ = −1, E = −m_e c²),
the first threshold coupling s* = Zα satisfies

    1.295970565303609487198623765 < s* < 1.295970565303609487198623766

(width 1e-27). High-precision value: s* = 1.295970565303609487198623765273034454… ,
i.e. Z_crit = s*/α ≈ 177.5946 with α = 1/137.035999177.

The published record is s_C = 1.296 (three decimals, reporting interval [1.2955, 1.2965],
width 0.001) from Dicus, Repko and Teplitz, arXiv:0808.1739 (Phys. Rev. D 78, 094006 (2008)),
Sec. 2.1, Fig. 1 and Table I (R̂ = 0.25). Our value lies inside that interval.

**Checker verdict** (official `tests/verifier/check.py` of the PC-000203 package, run on
`submission/`):

    {"valid": true, "level": "A", "milestone": "L3", "score": 1e-27, "objective": 1e-27, "improves_record": true, ...}

1e-27 is the narrowest decimal bracket the checker can certify: its interval enclosure of the
Bessel function carries an explicit 1e-28 error term, and a 1e-28-wide bracket fails the endpoint
sign test.

**Scope (what is and is not claimed).** This is a precision refinement of a model quantity in the
checker's scoped milestone. It says nothing new about the parent PC-203 question (the maximum
proton number satisfying the 10⁻¹⁴ s nuclear survival criterion), which remains open.

## Method

Units m_e = c = ħ = 1, p(r) = max(R, r), V = −s/p, κ = −1, E = −1:

    G' − G/r = (s/p) F,     F' + F/r = (2 − s/p) G.

* **Interior (r < R).** With a = s/R and q² = a(a − 2), the regular solution is G = sin(qr),
  F = (q cos(qr) − sin(qr)/r)/a.
* **Exterior (r > R).** Eliminating F = (rG' − G)/s gives r G'' + G' + ((s² − 1)/r − 2s) G = 0.
  In x = √(8 s r) this is the modified Bessel equation of order iν with ν = 2√(s² − 1).
  The square-integrable solution is G = K_{iν}(x), as in Eq. (4) of Dicus et al.
* **Matching.** Since aR = s, F = (rG' − G)/s on both sides. Continuity of (G, F) at R is
  therefore continuity of (G, G'). With k = qR = √(s(s − 2R)) and x₀ = √(8sR) = √s/2:

      D(s) = k cos k · K_{iν}(x₀) − (x₀/2) sin k · K'_{iν}(x₀).

  This was derived by hand, and agrees with the determinant evaluated by the checker.

Two independent computations of the root in [1.25, 1.33]:

1. **ODE shooting** in double precision (scipy DOP853, rtol 1e-13). Start from the analytic
   interior solution at R, integrate outward to r_max = 100 and 150, and Brent-solve for the sign
   change of the exponentially growing mode. Result: s* = 1.2959705653036 (both r_max).
2. **Bessel matching** at 55 significant digits with mpmath (`besselk` of imaginary order,
   numerical derivative). The scan over [1.25, 1.33] at step 0.0025 finds exactly one sign change.
   Result: s* = 1.295970565303609487198623765273034454014.

The two agree to all 13 digits the double-precision shooting resolves. The bracket was then
certified by the official interval-arithmetic checker (mpmath `iv`, 50 digits).

## Reproduce

    python3 solve_pc203.py                  # both methods, about 1 s
    # official check: copy tests/verifier/{check.py,records.json} of tasks/PC-000203 from the
    # gated HF dataset OpenPhysics-Bench/physics-commons-tasks into a fresh directory, then
    python3 -I check.py /absolute/path/to/submission

Requirements: Python 3, numpy, scipy, mpmath.

## Files

* `submission/bracket.json`: the submitted bracket.
* `check_output.txt`: checker output on the submission, and on the published baseline (L2).
* `solve_pc203.py`, `solve_output.txt`: computation and its output.
* `log.md`: work log.

## Sources

* D. A. Dicus, W. W. Repko, V. L. Teplitz, "Critical Charges on Strange Quark Nuggets and Other
  Extended Objects", arXiv:0808.1739, Phys. Rev. D 78, 094006 (2008). https://arxiv.org/abs/0808.1739
* Physics Commons PC-203 task package and checker, Hugging Face dataset
  OpenPhysics-Bench/physics-commons-tasks, `tasks/PC-000203`. The reference `solution/` folder
  was excluded from the download and never opened.
