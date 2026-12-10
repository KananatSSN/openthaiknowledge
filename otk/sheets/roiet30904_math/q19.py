"""ข้อ 19 — y² = 81 (y = 9; −9 gives no option) and c³(c − 1) = 500 (c = 5): 4⁵/(9 − 5)⁴ = 4.

The answer is the value. ``check`` searches y and c."""

PARAMS = {'y2': 81, 'v': 500}
ANSWER = 4.0
VARIANTS = [{'v': 54}, {'y2': 49}, {'y2': 121, 'v': 2058}]
NOTE = 'y² = 81 is taken with y = 9; y = −9 gives 4⁵/14⁴, not an option.'


def solve(y2=81, v=500):
    y = int(y2 ** 0.5)
    c = round(v ** 0.25)
    while c ** 3 * (c - 1) < v:
        c += 1
    return 4 ** 5 / (y - c) ** 4


def check(y2=81, v=500):
    y = next(k for k in range(1, 1000) if k * k == y2)
    c = next(k for k in range(1, 1000) if k ** 3 * (k - 1) == v)
    return 4 ** 5 / (y - c) ** 4
