"""ข้อ 6 — Tuesdays adding to 85 must be 3, 10, 17, 24, 31, so the month has 31 days; the next month's Fridays are 3, …, 31, so it also has
31 days and ends on a Friday. The month after starts on Saturday, and its 24th is a Monday.

The answer is the weekday (0 = Sunday, 1 = Monday, …). ``check`` tries every first weekday and month length."""

from fractions import Fraction

PARAMS = {'s1': 85, 'd1': 2, 's2': 85, 'd2': 5, 'day': 24}
ANSWER = 1
VARIANTS = [{'day': 25}, {'day': 10}, {'day': 1}]
NOTE = 'The answer 1 is Monday.'


def solve(s1=85, d1=2, s2=85, d2=5, day=24):
    # 5 matching days sum 5d + 70
    f1 = Fraction(s1 - 70, 5)
    f2 = Fraction(s2 - 70, 5)
    assert f1.denominator == 1 and f2.denominator == 1
    len1 = int(f1) + 28                              # the last matching day is the month's last day
    first1 = (d1 - (int(f1) - 1)) % 7
    first2 = (first1 + len1) % 7
    assert (first2 + int(f2) - 1) % 7 == d2
    len2 = int(f2) + 28
    first3 = (first2 + len2) % 7
    return (first3 + day - 1) % 7


def check(s1=85, d1=2, s2=85, d2=5, day=24):
    out = set()
    for first in range(7):
        for L1 in (28, 29, 30, 31):
            if sum(d for d in range(1, L1 + 1) if (first + d - 1) % 7 == d1) != s1:
                continue
            f2 = (first + L1) % 7
            for L2 in (28, 29, 30, 31):
                if sum(d for d in range(1, L2 + 1) if (f2 + d - 1) % 7 == d2) != s2:
                    continue
                f3 = (f2 + L2) % 7
                out.add((f3 + day - 1) % 7)
    return out.pop() if len(out) == 1 else tuple(sorted(out))
