"""ข้อ 14 — day 6 earns 85·150 + 60·100 = 18750; day 8 (102) has fewer than day 7 (120); day 6 (145) has the most; on day 5 the
adults exceed twice the children by 93 − 76 = 17, not 15 (statement 4 is false).

The answer is the false statement. ``check`` recomputes each claim in floats."""

PARAMS = {'adults': (93, 85, 58, 75, 54), 'kids': (38, 60, 62, 27, 70)}
ANSWER = 4
VARIANTS = [{'kids': (39, 60, 62, 27, 70)}, {'adults': (93, 85, 58, 95, 54)}, {'kids': (38, 60, 62, 27, 100)}]


def solve(adults=(93, 85, 58, 75, 54), kids=(38, 60, 62, 27, 70)):
    tot = [a + k for a, k in zip(adults, kids)]
    sts = [adults[1] * 150 + kids[1] * 100 == 18750, tot[3] < tot[2], tot[1] == max(tot), adults[0] - 2 * kids[0] == 15]
    bad = [i + 1 for i, s in enumerate(sts) if not s]
    return bad[0] if len(bad) == 1 else tuple(bad)


def check(adults=(93, 85, 58, 75, 54), kids=(38, 60, 62, 27, 70)):
    days = list(zip(adults, kids))
    sts = [abs(days[1][0] * 150.0 + days[1][1] * 100.0 - 18750) < 1e-9, sum(days[3]) < sum(days[2]),
           all(sum(days[1]) >= sum(d) for d in days), abs(days[0][0] - 2.0 * days[0][1] - 15) < 1e-9]
    bad = [i + 1 for i, s in enumerate(sts) if not s]
    return bad[0] if len(bad) == 1 else tuple(bad)
