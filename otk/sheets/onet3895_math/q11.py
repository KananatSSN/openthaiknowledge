"""ข้อ 11 — Friday +15, Saturday +10, Tuesday +10, Wednesday +5. The answer is the option number.

``check`` computes all changes; t is the value of Tuesday."""
PARAMS = {'t': 215}
ANSWER = 3
VARIANTS = [{'t': 225}]


def solve(t=215):
    return 3 if t - 205 < 15 else 1


def check(t=215):
    v = [205, 220, 230, 215, 205, t, 220]
    day = ('thu', 'fri', 'sat', 'sun', 'mon', 'tue', 'wed')
    up = {d: b - a for d, a, b in zip(day[1:], v, v[1:])}
    return ('tue', 'wed', 'fri', 'sat').index(max(up, key=up.get)) + 1

