"""ข้อ 23 — the slope a + 2b = −1 and the height b² = 5 − (a + b) give b² − b − 6 = 0: b = 3 or −2, a = −7 or 3.

5 is ``c``. The answer is the values of a in order. ``check`` tries whole a and b."""
import math

PARAMS = {'c': 5}
ANSWER = (-7, 3)
VARIANTS = [{'c': 1}, {'c': 11}, {'c': -1}]


def solve(c):
    d = math.isqrt(4 * c + 5)
    return tuple(sorted(-1 - (1 + s * d) for s in (1, -1)))


def check(c):
    out = set()
    for a in range(-40, 41):
        for b in range(-40, 41):
            t = a + b
            # f(x) − (−x + c) = (x − t)² for every x
            if all(x * x - a * x - a * b + x - c == (x - t) ** 2 for x in (0, 1, 2)):
                out.add(a)
    return tuple(sorted(out))
