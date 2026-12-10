"""ข้อ 43 — the power is 1 when the exponent is 0 with a non-zero base (x = 2; x = 1 makes 0⁰), or the base is 1, or −1 with an even
exponent (no integer roots): one integer.

The answer is the count. ``solve`` reasons by cases; ``check`` evaluates every integer in a range exactly."""

from fractions import Fraction

PARAMS = {'base': (1, -8, 9, -2), 'expo': (1, -3, 2)}
ANSWER = 1
VARIANTS = [{'base': (1, -8, 9, -3)}, {'expo': (1, -5, 6)}, {'base': (1, 0, 0, 0), 'expo': (1, -1, 0)}]
NOTE = 'Integer roots are searched in [−60, 60]; outside it the base and exponent are both far from the special values.'


def solve(base=(1, -8, 9, -2), expo=(1, -3, 2)):
    B = lambda x: sum(c * x ** (3 - i) for i, c in enumerate(base))
    E = lambda x: sum(c * x ** (2 - i) for i, c in enumerate(expo))
    cand = set()
    for x in range(-60, 61):
        if E(x) == 0 and B(x) != 0:
            cand.add(x)
        if B(x) == 1:
            cand.add(x)
        if B(x) == -1 and E(x) % 2 == 0:
            cand.add(x)
    return len(cand)


def check(base=(1, -8, 9, -2), expo=(1, -3, 2)):
    B = lambda x: sum(c * x ** (3 - i) for i, c in enumerate(base))
    E = lambda x: sum(c * x ** (2 - i) for i, c in enumerate(expo))
    n = 0
    for x in range(-60, 61):
        b, e = B(x), E(x)
        if b == 0 and e <= 0:
            continue
        if e >= 0:
            val = Fraction(b) ** e
        else:
            val = 1 / Fraction(b) ** (-e)
        n += val == 1
    return n
