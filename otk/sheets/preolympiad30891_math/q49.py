"""ข้อ 49 — x − k + 1 = 4x + 12 gives x = −(k + 11)/3, an integer only for k = 7 (x = −6).

(x − k + 1)/(x + c) = 4; the answer lists the options that work. ``check`` searches integer x."""

PARAMS = {'c': 3}
ANSWER = (7,)
VARIANTS = [{'c': 2}, {'c': 5}, {'c': 1}]
OPTIONS = (-7, -3, 3, 7)


def solve(c=3):
    return tuple(k for k in OPTIONS if (1 - k - 4 * c) % 3 == 0 and (1 - k - 4 * c) // 3 != -c)


def check(c=3):
    return tuple(k for k in OPTIONS if any(x != -c and x - k + 1 == 4 * (x + c) for x in range(-100, 101)))
