"""Brute-force sequences for ข้อ 21–26 (checks only)."""


def arithmetic(i, ai, j, aj, count=60):
    d = (aj - ai) / (j - i)
    first = ai - (i - 1) * d
    return [first + k * d for k in range(count)]


def geometric(i, ri, j, rj, count=400):
    ratio = (rj / ri) ** (1 / (j - i))
    first = ri / ratio ** (i - 1)
    out, term = [], first
    for _ in range(count):
        out.append(term)
        term *= ratio
    return out
