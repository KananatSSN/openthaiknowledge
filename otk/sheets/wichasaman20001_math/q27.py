"""ข้อ 27 — f′ = k(x² − 16), f = k(x³/3 − 16x) + C. ก: f″ = 2kx gives −64k² < 0, true. ข: f(4√3) = C ≠ 2C in general, false.
ค and ง: the odd part cancels, leaving 2C and C, true. 3 statements.

The answer is how many of ก–ง hold for every such cubic, with critical points ±p and ข read as
f(q) = m·f(0). ``solve`` uses the odd part g = k(x³/3 − p²x), whose zeros are 0 and ±√3 p, so ข holds
identically only when m = 1 and q is one of them; ``check`` tests random k, C."""

import math
import random

PARAMS = {'p': 4, 'q': 4 * math.sqrt(3), 'm': 2}
ANSWER = 3
VARIANTS = [{'m': 1}, {'p': 2, 'q': 3, 'm': 1}, {'p': 1, 'q': 0.5}]


def solve(p=4, q=4 * math.sqrt(3), m=2):
    b_holds = m == 1 and any(abs(q - z) < 1e-12 for z in (0, math.sqrt(3) * p, -math.sqrt(3) * p))
    return 1 + b_holds + 1 + 1


def check(p=4, q=4 * math.sqrt(3), m=2):
    rng = random.Random(9)
    holds = [True] * 4
    for _ in range(50):
        k, C = rng.choice([-1, 1]) * rng.uniform(0.5, 3), rng.uniform(1, 5)
        f = lambda x: k * (x ** 3 / 3 - p * p * x) + C
        f2 = lambda x: 2 * k * x
        holds[0] &= f2(-p) * f2(p) < 0
        holds[1] &= abs(f(q) - m * f(0)) < 1e-9
        holds[2] &= abs(f(-p) + f(p) - 2 * f(0)) < 1e-9
        holds[3] &= abs(sum(f(x) for x in (-2, -1, 0, 1, 2)) / 5 - f(0)) < 1e-9
    return sum(holds)
