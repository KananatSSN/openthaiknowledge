"""ข้อ 14 — day 6 earns 85·150 + 60·100 = 18750; day 7 has 120 and day 9 124; children total 257 and adults 365, a gap of 108, not
133 (statement 3 is false); on day 7 the 4 fewer adults are 3⅓% of that day's 120 visitors.

The answer is the false statement. ``check`` recomputes each claim in floats."""

from fractions import Fraction

PARAMS = {'adults': (93, 85, 58, 75, 54), 'kids': (38, 60, 62, 27, 70)}
ANSWER = 3
VARIANTS = [{'kids': (38, 60, 62, 52, 70)}, {'adults': (93, 85, 58, 75, 60)}, {'adults': (93, 85, 58, 100, 54)}]
NOTE = "Statement 4 is read as a share of the day's visitors (4/120); against the children it would be 6.45%."


def solve(adults=(93, 85, 58, 75, 54), kids=(38, 60, 62, 27, 70)):
    sts = [adults[1] * 150 + kids[1] * 100 == 18750, adults[2] + kids[2] < adults[4] + kids[4], sum(adults) - sum(kids) == 133,
           Fraction(kids[2] - adults[2], adults[2] + kids[2]) == Fraction(1, 30)]
    bad = [i + 1 for i, s in enumerate(sts) if not s]
    return bad[0] if len(bad) == 1 else tuple(bad)


def check(adults=(93, 85, 58, 75, 54), kids=(38, 60, 62, 27, 70)):
    tot = [a + k for a, k in zip(adults, kids)]
    sts = [abs(adults[1] * 150.0 + kids[1] * 100.0 - 18750) < 1e-9, tot[2] < tot[4], abs(sum(kids) - sum(adults) + 133) < 1e-9,
           abs(100 * (kids[2] - adults[2]) / tot[2] - 10 / 3) < 1e-9]
    bad = [i + 1 for i, s in enumerate(sts) if not s]
    return bad[0] if len(bad) == 1 else tuple(bad)
