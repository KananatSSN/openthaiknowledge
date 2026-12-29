"""ข้อ 33 — the class 6–9 holds 10; d₁ = d₂ = 6, so the mode is 5.5 + 4/2.

``check`` crosses the two diagonals drawn in the histogram."""
from fractions import Fraction as F

PARAMS = {'cum': (4, 14, 18, 24)}
ANSWER = '7.5, 10'
VARIANTS = [{'cum': (4, 14, 22, 24)}, {'cum': (6, 14, 16, 24)}]


def solve(cum=(4, 14, 18, 24)):
    freq = [b - a for a, b in zip((0, *cum), cum)]
    i = freq.index(max(freq))
    d1, d2 = freq[i] - freq[i - 1], freq[i] - freq[i + 1]
    return f'{float(F(3, 2) + 4 * i + F(4 * d1, d1 + d2)):g}, {freq[i]}'


def check(cum=(4, 14, 18, 24)):
    freq = [cum[0], cum[1] - cum[0], cum[2] - cum[1], cum[3] - cum[2]]
    top = max(freq)
    i = freq.index(top)
    left, lo, hi = 1.5 + 4 * i, 0.0, 4.0
    for _ in range(100):
        t = (lo + hi) / 2
        rising = freq[i - 1] + (top - freq[i - 1]) * t / 4
        falling = top + (freq[i + 1] - top) * t / 4
        lo, hi = (t, hi) if rising < falling else (lo, t)
    return f'{round(left + lo, 6):g}, {top}'
