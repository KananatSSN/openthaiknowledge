"""ข้อ 113 — log₇ a = 0 and log₇ b = −7 give a = 1 and (b⁷)^(1/14) = √b = √(ab).

``check`` searches the logarithms and compares the options; s is the factor of both right sides."""
PARAMS = {'s': 1}
ANSWER = 7 ** -3.5
VARIANTS = [{'s': -1}]


def solve(s=1):
    return 7 ** (-3.5 * s)


def check(s=1):
    found = [(p, q) for p in range(-30, 31) for q in range(-30, 31) if 3 * p - 4 * q == 28 * s and 5 * p - 7 * q == 49 * s]
    assert len(found) == 1
    p, q = found[0]
    a, b = 7.0 ** p, 7.0 ** q
    value = (b ** (7 * a) + 8 * p) ** (1 / 14)
    options = ((a * b) ** 0.5, b ** (1 / 7), a ** 0.5, (a * b) ** (1 / 7))
    assert [abs(o / value - 1) < 1e-9 for o in options] == [True, False, False, False]
    return value
