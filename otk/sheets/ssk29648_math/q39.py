"""ข้อ 2.4 — Mark won 13 and lost 7: +26 − 7 = +19; Jackson won 7 and lost 13: +14 − 13 = +1. They are 18 steps apart.

The answer is the gap. ``check`` plays the games."""

PARAMS = {'mark': 13, 'jack': 7, 'up': 2, 'down': 1}
ANSWER = 18
VARIANTS = [{'up': 3}, {'jack': 10}, {'down': 2}]


def solve(mark=13, jack=7, up=2, down=1):
    return abs((mark * up - jack * down) - (jack * up - mark * down))


def check(mark=13, jack=7, up=2, down=1):
    m = j = 30
    for _ in range(mark):
        m, j = m + up, j - down
    for _ in range(jack):
        j, m = j + up, m - down
    return abs(m - j)
