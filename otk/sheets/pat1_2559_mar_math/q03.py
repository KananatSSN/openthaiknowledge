"""ข้อ 3 — n/m = s/r (both are log_b a), so m < r gives n < s. Then ก and ข hold, and n/s < 1 with m < r gives ค.

``signs`` are the three printed inequality signs. ``check`` tests every m, n, r, s up to 12 for which such a and b exist."""
from fractions import Fraction

PARAMS = {'signs': ('<', '<', '>')}
ANSWER = 'กขค'
VARIANTS = [{'signs': ('>', '<', '>')}, {'signs': ('<', '>', '<')}, {'signs': ('>', '>', '>')}]


def solve(signs):
    return ''.join(n for n, s, t in zip('กขค', signs, ('<', '<', '>')) if s == t) or 'ไม่มี'


def check(signs):
    ok = [True] * 3
    for m in range(2, 13):
        for r in range(m + 1, 13):
            for n in range(1, 13):
                s = Fraction(n * r, m)
                if s.denominator != 1 or len({m, n, r, s}) < 4:
                    continue
                s = int(s)
                a, b = 2.0, 2.0 ** (m / n)
                assert abs(r - s * (m / n)) < 1e-9 and a > 1 and b > 1
                pairs = ((m + n, r + s), (m ** n, r ** s), (Fraction(n, s) ** m, Fraction(n, s) ** r))
                for i, (x, y) in enumerate(pairs):
                    ok[i] &= x < y if signs[i] == '<' else x > y
    return ''.join(n for n, t in zip('กขค', ok) if t) or 'ไม่มี'
