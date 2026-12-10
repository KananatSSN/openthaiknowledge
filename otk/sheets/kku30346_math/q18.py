"""ข้อ 18 — y = x² − 1 is not one-to-one, so it has no inverse function; y = √(5x − 3) has range [0, ∞), not ℝ. Both false (option 4).

The answer is the option. ``f`` is (a, b, c) for y = ax² + bx + c. ``solve`` reads the forms; ``check`` samples points.
"""

from fractions import Fraction

PARAMS = {"f": (1, 0, -1)}
ANSWER = 4
VARIANTS = [{"f": (0, 2, -1)}, {"f": (2, 4, 1)}, {"f": (0, -1, 5)}]
_OPT = {(True, False): 1, (False, True): 2, (True, True): 3, (False, False): 4}


def solve(f=(1, 0, -1)):
    return _OPT[(f[0] == 0 and f[1] != 0, False)]


def check(f=(1, 0, -1)):
    a, b, c = f
    xs = [Fraction(k, 4) for k in range(-80, 81)]
    ys = [a * x * x + b * x + c for x in xs]
    one_one = len(set(ys)) == len(ys)
    rng_all = any(((5 * x - 3) ** 0.5).real < 0 for x in xs if 5 * x - 3 >= 0)
    return _OPT[(one_one, rng_all)]
