"""PC-203: first E = -m c^2 threshold crossing for a charged shell of radius R = 1/32.

Units m_e = c = hbar = 1, coupling s = Z*alpha, kappa = -1, E = -1:
    G' - G/r = (s/p) F,   F' + F/r = (2 - s/p) G,   p = max(R, r).

Method A (independent of Bessel functions): shoot the radial ODE in double
precision. Inside the shell the regular solution is G = sin(q r),
F = (q cos(q r) - sin(q r)/r)/a with a = s/R and q^2 = a(a-2). Integrate outward
from R and locate the coupling where the exponentially growing exterior mode
switches sign (the square-integrable threshold state).

Method B (high precision): outside the shell, eliminating F = (r G' - G)/s gives
    r G'' + G' + ((s^2-1)/r - 2 s) G = 0,
which in x = sqrt(8 s r) is the modified Bessel equation of imaginary order
i*nu, nu = 2 sqrt(s^2-1); the decaying solution is K_{i nu}(x). Because
F = (r G' - G)/s on both sides (a R = s), continuity of (G, F) at R is continuity
of (G, G'). With k = q R and x0 = sqrt(8 s R) = sqrt(s)/2 the matching
determinant (times R) is
    D(s) = k cos(k) K_{i nu}(x0) - (x0/2) sin(k) K'_{i nu}(x0).
Its first root in [1.25, 1.33] is the threshold coupling.
"""

import mpmath as mp
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

R = 1.0 / 32


def shoot(s, r_max=150.0):
    a = s / R
    q = np.sqrt(a * (a - 2.0))
    G0 = np.sin(q * R)
    F0 = (q * np.cos(q * R) - np.sin(q * R) / R) / a

    def rhs(r, y):
        G, F = y
        return [G / r + (s / r) * F, -F / r + (2.0 - s / r) * G]

    sol = solve_ivp(rhs, (R, r_max), [G0, F0], method="DOP853", rtol=1e-13, atol=1e-300)
    return sol.y[0, -1]


def determinant(s):
    s = mp.mpf(s)
    R_ = mp.mpf(1) / 32
    k = mp.sqrt(s * (s - 2 * R_))
    x0 = mp.sqrt(8 * s * R_)
    nu = 2 * mp.sqrt(s * s - 1)
    K = mp.re(mp.besselk(1j * nu, x0))
    dK = mp.re(mp.diff(lambda x: mp.besselk(1j * nu, x), x0))
    return k * mp.cos(k) * K - (x0 / 2) * mp.sin(k) * dK


def main(digits=40, half_width_exp=-27):
    # Method A
    for r_max in (100.0, 150.0):
        sA = brentq(lambda s: shoot(s, r_max), 1.25, 1.33, xtol=1e-15)
        print(f"method A (ODE shooting, r_max={r_max:g}): s* = {sA:.13f}")

    # Method B
    mp.mp.dps = digits + 15
    grid = [mp.mpf("1.25") + mp.mpf("0.0025") * i for i in range(33)]
    vals = [determinant(g) for g in grid]
    sign_changes = [(grid[i], grid[i + 1]) for i in range(32) if vals[i] * vals[i + 1] < 0]
    print("determinant sign changes on [1.25,1.33]:", [(mp.nstr(a, 6), mp.nstr(b, 6)) for a, b in sign_changes])
    lo, hi = sign_changes[0]
    sB = mp.findroot(determinant, (lo, hi), solver="anderson")
    sB = mp.findroot(determinant, sB)
    print("method B (Bessel matching, mpmath):   s* =", mp.nstr(sB, digits))
    print("sign of D just below/above root:", mp.sign(determinant(sB - mp.mpf(10) ** half_width_exp)),
          mp.sign(determinant(sB + mp.mpf(10) ** half_width_exp)))
    print("Z_crit = s*/alpha with alpha = 1/137.035999177:", mp.nstr(sB * mp.mpf("137.035999177"), 12))
    return sB


if __name__ == "__main__":
    main()
