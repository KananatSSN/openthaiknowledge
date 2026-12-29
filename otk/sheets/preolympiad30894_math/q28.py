"""ข้อ 28 — 4⁵ = 1024 and 5⁴ = 625, so b² − a² = 25 − 16 = 9.

aᵇ = p and bᵃ = q. ``solve`` goes through the ways to write p as a power, ``check`` searches a and b."""
import math

PARAMS = {'p': 1024, 'q': 625}
ANSWER = 9
VARIANTS = [{'p': 8, 'q': 9}, {'p': 243, 'q': 125}, {'p': 64, 'q': 36}]


def solve(p=1024, q=625):
    for b in range(1, p.bit_length() + 1):
        a = round(p ** (1 / b))
        if a ** b == p and math.isclose(a * math.log(b), math.log(q)):
            return b * b - a * a


def check(p=1024, q=625):
    return next(b * b - a * a for a in range(1, 40) for b in range(1, 40) if a ** b == p and b ** a == q)
