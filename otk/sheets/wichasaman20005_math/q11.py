"""ข้อ 11 — mod 7 the bases are 1, 2, 3, 4, 5: 1 + 2⁸ + 3⁴ + 4² + 5 = 1 + 4 + 4 + 2 + 5 ≡ 2.

Bases b, b + 1, … with the given exponents, divisor m. ``check`` builds the whole integer and divides."""

PARAMS = {'b': 995, 'exps': (16, 8, 4, 2, 1), 'm': 7}
ANSWER = 2
VARIANTS = [{'b': 1000}, {'m': 9}, {'b': 2015, 'm': 11}]


def solve(b=995, exps=(16, 8, 4, 2, 1), m=7):
    return sum(pow((b + i) % m, e, m) for i, e in enumerate(exps)) % m


def check(b=995, exps=(16, 8, 4, 2, 1), m=7):
    total = 0
    for i, e in enumerate(exps):
        x = 1
        for _ in range(e):
            x *= b + i
        total += x
    return total % m
