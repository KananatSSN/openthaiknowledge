"""ข้อ 6 — in R, Cauchy ⇔ convergent (a Cauchy sequence is bounded, has a convergent subsequence by Bolzano–Weierstrass, and so converges).

A proof item; the answer records (Cauchy?, convergent?) for the partial sums xₙ = Σₖ≤ₙ 1/kᵖ (p = 2): both true for p > 1, both false
otherwise. ``check`` tests the Cauchy spread on [10⁴, 4·10⁴] and, separately, whether the increments over 10³ → 10⁴ → 10⁵ → 10⁶ shrink
geometrically.
"""

PARAMS = {"p": 2.0}
ANSWER = (True, True)
VARIANTS = [{"p": 3.0}, {"p": 1.0}, {"p": 0.5}]
NOTE = "A proof; recorded as both properties for one family of sequences, where they agree."


def solve(p=2.0):
    return (p > 1, p > 1)


def check(p=2.0):
    s, part = 0.0, {}
    for k in range(1, 10 ** 6 + 1):
        s += k ** -p
        if k in (10 ** 3, 10 ** 4, 4 * 10 ** 4, 10 ** 5, 10 ** 6):
            part[k] = s
    cauchy = part[4 * 10 ** 4] - part[10 ** 4] < 1e-3
    d = [part[10 ** 4] - part[10 ** 3], part[10 ** 5] - part[10 ** 4], part[10 ** 6] - part[10 ** 5]]
    convergent = d[1] < 0.5 * d[0] and d[2] < 0.5 * d[1]
    return (cauchy, convergent)
