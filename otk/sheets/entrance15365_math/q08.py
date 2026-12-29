"""ข้อ 8 — the total grows to 2,880, so a = 1,220 and b = 1.22; the relatives average 1.19.

``check`` finds a by trying whole prices."""
from fractions import Fraction as F

PARAMS = {'index': 120, 'old': (600, 800, 1000), 'new': (660, 1000)}
ANSWER = 19
VARIANTS = [{'index': 125}, {'index': 115}]


def solve(index=120, old=(600, 800, 1000), new=(660, 1000)):
    a = F(index * sum(old), 100) - sum(new)
    return sum(100 * F(p) / q for p, q in zip((*new, a), old)) / 3 - 100


def check(index=120, old=(600, 800, 1000), new=(660, 1000)):
    a = next(a for a in range(1, 5000) if 100 * (sum(new) + a) == index * sum(old))
    return sum(F(100 * (p - q), q) for p, q in zip((*new, a), old)) / 3
