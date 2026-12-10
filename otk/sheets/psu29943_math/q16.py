"""ข้อ 16 — three years ago F − 3 = 4(S − 3) and (S − 3) + (D − 3) = 12; in seven years F + 7 = 3(D + 7). So S = 11, F = 35 and
F + S = 46.

The answer is F + S now. ``check`` searches ages."""

from fractions import Fraction

PARAMS = {'ago': 3, 'k': 4, 'pair': 12, 'later': 7, 'm': 3}
ANSWER = 46
VARIANTS = [{'pair': 14}, {'k': 3}, {'later': 12}]


def solve(ago=3, k=4, pair=12, later=7, m=3):
    # F = k S − (k − 1) ago ; D = pair + 2 ago − S ; F + later = m (D + later)
    S = Fraction(m * (pair + 2 * ago + later) - later + (k - 1) * ago, k + m)
    F_ = k * S - (k - 1) * ago
    v = F_ + S
    return int(v) if v.denominator == 1 else None


def check(ago=3, k=4, pair=12, later=7, m=3):
    for S in range(0, 150):
        for F_ in range(0, 200):
            D = pair + 2 * ago - S
            if F_ - ago == k * (S - ago) and D >= 0 and F_ + later == m * (D + later):
                return F_ + S
    return None
