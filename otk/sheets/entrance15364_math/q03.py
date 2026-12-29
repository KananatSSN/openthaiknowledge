"""ข้อ 3 — log₄(log₂ x) = 64, so log₂ x = 2¹²⁸; and log₂ 4^(2ⁿ) = 2ⁿ⁺¹.

``check`` tries n and takes the logs from the inside out."""
from fractions import Fraction as F

PARAMS = {'y': 2}
ANSWER = 127
VARIANTS = [{'y': 1}, {'y': 3}]


def solve(y=2):
    return 2 * 8 ** y - 1


def check(y=2):
    def log2(m):
        assert m & (m - 1) == 0
        return m.bit_length() - 1
    for n in range(1, 5000):
        inner = F(log2(2 * 2 ** n), 2)          # log₄ of log₂ x
        if inner.denominator == 1 and inner.numerator & (inner.numerator - 1) == 0:
            if F(log2(inner.numerator), 3) == y:
                return n
