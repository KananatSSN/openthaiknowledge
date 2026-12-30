"""ข้อ 4 — 20 of 32. The answer is the option number.

``check`` compares with every option; o lists the options in tenths of a percent."""
PARAMS = {'o': (625, 650, 675, 700, 725)}
ANSWER = 1
VARIANTS = [{'o': (650, 625, 675, 700, 725)}]


def solve(o=(625, 650, 675, 700, 725)):
    return o.index(1000 * (8 + 6 + 6) / (2 + 5 + 8 + 6 + 6 + 5)) + 1


def check(o=(625, 650, 675, 700, 725)):
    people = {10: 2, 20: 5, 30: 8, 40: 6, 50: 6, 60: 5}
    ok = [k for k, v in enumerate(o, 1) if v * sum(people.values()) == 1000 * sum(n for a, n in people.items() if 30 <= a < 60)]
    return ok[0] if len(ok) == 1 else None

