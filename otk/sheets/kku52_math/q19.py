"""ข้อ 19 — a ≡ 3, b ≡ 4, c ≡ 5 (mod 7): a² + bc + 5 ≡ 9 + 20 + 5 = 34 ≡ 6.

The answer is the remainder. ``check`` tries actual numbers."""

PARAMS = {'m': 7, 'r': (3, 4, 5), 'k': 5}
ANSWER = 6
VARIANTS = [{'k': 0}, {'r': (1, 2, 3)}, {'m': 11, 'r': (3, 4, 5), 'k': 1}]


def solve(m=7, r=(3, 4, 5), k=5):
    a, b, c = r
    return (a * a + b * c + k) % m


def check(m=7, r=(3, 4, 5), k=5):
    out = {(a * a + b * c + k) % m for a in range(r[0], 100, m) for b in range(r[1], 60, m) for c in range(r[2], 60, m)}
    return out.pop() if len(out) == 1 else None
