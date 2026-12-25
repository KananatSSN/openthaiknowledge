"""ข้อ 30 — the share with poor sight is the same among women as in the whole village, so also among men. The women are 60/40 = 1.5
times the men in each group (ก); ข is the wrong way round, and in ค the ratios are equal: only ก.

``women`` is the percentage of women and ``times`` the 1.5. ``check`` uses actual counts."""
from fractions import Fraction

PARAMS = {'women': 60, 'times': Fraction(3, 2)}
ANSWER = 'ก'
VARIANTS = [{'women': 40}, {'women': 50, 'times': 1}, {'women': 50}]


def solve(women, times):
    return ('ก' if Fraction(women, 100 - women) == times else '') + ('ข' if women < 50 else '') or 'ไม่มี'


def check(women, times):
    seen = set()
    for poor in (100, 250, 400, 900):                    # people with poor sight among 1,000
        w = 10 * women
        # w₁/(w − w₁) = poor/(1000 − poor)
        w1 = Fraction(w * poor, 1000)
        assert w1 / (w - w1) == Fraction(poor, 1000 - poor)
        m, m1 = 1000 - w, poor - w1
        facts = (w1 == times * m1, m - m1 > w - w1, w1 / w > m1 / m)
        seen.add(''.join(n for n, f in zip('กขค', facts) if f) or 'ไม่มี')
    return seen.pop() if len(seen) == 1 else None
