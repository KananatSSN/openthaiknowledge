"""ข้อ 5 — A = (−∞, −½] ∪ [1, 2) and B = (½, 3): the common part is [1, 2) and 6 − 2 = 4.

``p`` and ``q`` are the 1 and 2 of (x − 1) and (2 − x). ``check`` tests 24ths."""
from fractions import Fraction

PARAMS = {'p': 1, 'q': 2}
ANSWER = 4
VARIANTS = [{'q': 3}, {'p': 2, 'q': 3}, {'p': Fraction(3, 2)}]


def solve(p, q):
    return 6 * p - q


def check(p, q):
    step = Fraction(1, 24)
    S = [x for x in (k * step for k in range(-240, 241))
         if x != q and (2 * x + 1) * (x - p) / (q - x) >= 0 and 2 * x * x - 7 * x + 3 < 0]
    assert len(S) == (S[-1] - S[0]) / step + 1
    return 6 * S[0] - (S[-1] + step)
