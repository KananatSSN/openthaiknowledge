"""ข้อ 12 — No factor may contain both 2 and 5, so the numbers are 2, 8, 5, 125 and 125 − 8 + 5 − 2 = 120.

``check`` searches all divisors; e is the exponent 4."""
PARAMS = {'e': 4}
ANSWER = 120
VARIANTS = [{'e': 3}]


def solve(e=4):
    # two powers of 2 and two powers of 5 with different exponents 1 and e − 1
    v = sorted((2, 2 ** (e - 1), 5, 5 ** (e - 1)))
    return v[3] - v[2] + v[1] - v[0]


def check(e=4):
    n = 10 ** e
    d = [v for v in range(2, n + 1) if n % v == 0 and v % 10]
    found = {a - b + c - n // (a * b * c) for a in d for b in d for c in d
             if a > b > c and n % (a * b * c) == 0 and c > n // (a * b * c) > 1 and n // (a * b * c) % 10}
    assert len(found) == 1
    return found.pop()
