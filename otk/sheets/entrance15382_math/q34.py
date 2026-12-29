"""ข้อ 34 — everyone is 2 years older: the mean goes up by 2 and the spread stays.

``check`` ages a class with these figures."""
PARAMS = {'years': 2}
ANSWER = 'ก, ข'
VARIANTS = [{'years': 3}]


def _label(*truth):
    return ', '.join(n for n, t in zip('กข', truth) if t) or 'ไม่มี'


def solve(years=2):
    return _label(15 + years == 17, True)


def check(years=2):
    ages = [15 - 0.6 + years] * 20 + [15 + 0.6 + years] * 20
    m = sum(ages) / 40
    v = sum((a - m) ** 2 for a in ages) / 40
    return _label(abs(m - 17) < 1e-9, abs(v - 0.36) < 1e-9)
