"""ข้อ 39 — positive terms force both differences and both ratios positive; aₙ/bₙ → p/q < 1 gives p < q; cₙ/dₙ → a limit below 1
allows equal ratios (cₙ = dₙ/2), so statement 4 can fail; if Σcₙ diverges its ratio is at least 1, and so is dₙ's.

The answer is the statement that need not hold. ``solve`` uses the witness cₙ = 2ⁿ⁻¹, dₙ = 2ⁿ; ``check`` tests a grid of sequences."""

from fractions import Fraction

PARAMS = {'g': 4}
ANSWER = 4
VARIANTS = [{'g': 3}, {'g': 5}, {'g': 6}]


def solve(g=4):
    r_c = r_d = Fraction(2)
    c1, d1 = Fraction(1), Fraction(2)
    lim = c1 / d1 * (r_c / r_d) ** 50
    assert lim < 1 and not r_c < r_d
    return 4


def check(g=4):
    pos = [Fraction(k, 2) for k in range(1, 2 * g + 1)]
    vals = pos + [-v for v in pos]
    sts = [True] * 5
    N = 400
    for a1 in pos[:3]:
        for p in vals:
            for b1 in pos[:3]:
                for q in vals:
                    if all(a1 + n * p > 0 and b1 + n * q > 0 for n in (0, N)) and p / q < 1:   # lim aₙ/bₙ = p/q
                        sts[0] &= p > 0 and q > 0
                        sts[2] &= p < q
    for c1 in pos[:3]:
        for r in vals:
            for d1 in pos[:3]:
                for s in vals:
                    if c1 * r > 0 and d1 * s > 0 and (abs(r) < abs(s) or (r == s and c1 < d1)):   # positive terms, lim cₙ/dₙ < 1
                        sts[1] &= r > 0 and s > 0
                        sts[3] &= r < s
                        sts[4] &= not (r >= 1) or s >= 1
    bad = [i + 1 for i, x in enumerate(sts) if not x]
    return bad[0] if len(bad) == 1 else tuple(bad)
