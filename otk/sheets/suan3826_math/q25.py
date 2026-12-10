"""ข้อ 25 — Monday to Friday spend 140; with Saturday 20% of the total T and Sunday 0.4T + 100, T = 600: Saturday 120 and Sunday
340, so only "Saturday is 4 × Thursday" holds (option 4).

The answer is the true statement. ``check`` tries totals."""

from fractions import Fraction

PARAMS = {'week': (15, 40, 20, 30, 35), 'sat': 20, 'times': 2, 'more': 100}
ANSWER = 4
VARIANTS = [{'week': (15, 40, 20, 30, 35), 'sat': 20, 'times': 2, 'more': 220}, {'week': (10, 40, 20, 30, 20), 'sat': 20, 'times': 2, 'more': 120}, {'week': (15, 20, 20, 30, 35), 'sat': 25, 'times': 2, 'more': 0}]


def solve(week=(15, 40, 20, 30, 35), sat=20, times=2, more=100):
    t = Fraction(sum(week) + more, 1 - Fraction(sat, 100) * (1 + times))
    sa = t * sat / 100
    su = times * sa + more
    sts = [su == sum(week) + sa, sa == sum(week), su == 17 * week[1], sa == 4 * week[3]]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)


def check(week=(15, 40, 20, 30, 35), sat=20, times=2, more=100):
    t = next(t for t in range(1, 10 ** 6) if t == sum(week) + t * sat / 100 + times * t * sat / 100 + more)
    sa = t * sat / 100
    su = times * sa + more
    c = lambda a, b: abs(a - b) < 1e-9
    sts = [c(su, sum(week) + sa), c(sa, sum(week)), c(su, 17 * week[1]), c(sa, 4 * week[3])]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)
