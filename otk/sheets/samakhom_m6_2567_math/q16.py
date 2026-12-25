"""ข้อ 16 — the mean of all is near 88/3, so n is 18 or 19, and n − 1 is a multiple of 3: n = 19 and x = 570 − 528 = 42.

``mean`` is the 88/3. The answer lists the possible x. ``check`` tries every n and x."""
from fractions import Fraction

PARAMS = {'mean': Fraction(88, 3)}
ANSWER = (42,)
VARIANTS = [{'mean': 17}, {'mean': Fraction(39, 4)}, {'mean': Fraction(87, 7)}]


def solve(mean):
    # without x the mean is from 3n/2 (x = 3n) to 3(n + 2)/2 (x = 3)
    out = set()
    for n in range(2, int(2 * mean / 3) + 1):
        if 3 * (n + 2) >= 2 * mean:
            x = Fraction(3 * n * (n + 1), 2) - mean * (n - 1)
            if x % 3 == 0:
                out.add(x)
    return tuple(sorted(out))


def check(mean):
    out = set()
    for n in range(2, 60):
        data = [3 * k for k in range(1, n + 1)]
        out |= {x for x in data if Fraction(sum(data) - x, n - 1) == mean}
    return tuple(sorted(out))
