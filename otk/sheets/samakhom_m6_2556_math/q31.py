"""ข้อ 31 — (a − b)(a + b + 1) = p² with factors of different parity, so p = 2 and the factors are ±1, ±4: four triples.

``e`` is the 2 of p², and a, b ≠ −1. The answer lists (a, b, p). ``solve`` splits pᵉ into factors; ``check`` tests the printed equation."""
from fractions import Fraction

PARAMS = {'e': 2}
ANSWER = ((-3, -2, 2), (-3, 1, 2), (2, -2, 2), (2, 1, 2))
VARIANTS = [{'e': 1}, {'e': 3}, {'e': 4}]


def solve(e):
    out = []
    for i in range(e + 1):
        for s in (1, -1):
            u, v = s * 2 ** i, s * 2 ** (e - i)           # a − b and a + b + 1
            if (u + v - 1) % 2 == 0:
                a = (u + v - 1) // 2
                if a != -1 and a - u != -1:
                    out.append((a, a - u, 2))
    return tuple(sorted(out))


def check(e):
    powers = {p ** e: p for p in range(2, 60) if all(p % d for d in range(2, p))}
    out = []
    for a in range(-30, 31):
        for b in range(-30, 31):
            if a != -1 and b != -1:
                v = (Fraction(a, 1 + b) - Fraction(b, 1 + a)) * (1 + a + b + a * b)
                if v in powers:
                    out.append((a, b, powers[v]))
    return tuple(sorted(out))
