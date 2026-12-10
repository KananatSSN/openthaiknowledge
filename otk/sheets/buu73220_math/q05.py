"""ข้อ 5 — lim_{x→1} f/g with f(1) = g(1) = f′(1) = g′(1) = 0, f″(1) = 3, g″(1) = 5 (f‴ = 4, g‴ = 6): L'Hôpital twice gives
f″(1)/g″(1) = 3/5.

The answer is 3/5. ``check`` builds the Taylor polynomials f, g through the third derivative and evaluates f/g at
x = 1 ± 10⁻⁵, averaging the two sides.
"""

PARAMS = {"f2": 3.0, "g2": 5.0, "f3": 4.0, "g3": 6.0}
ANSWER = 0.6
VARIANTS = [{"f2": 1.0}, {"g2": -2.0}, {"f3": 0.0, "g3": 12.0}]
TOL = 1e-6


def solve(f2=3.0, g2=5.0, f3=4.0, g3=6.0):
    return f2 / g2


def check(f2=3.0, g2=5.0, f3=4.0, g3=6.0):
    def ratio(t):
        return (f2 * t * t / 2 + f3 * t ** 3 / 6) / (g2 * t * t / 2 + g3 * t ** 3 / 6)

    return (ratio(1e-5) + ratio(-1e-5)) / 2
