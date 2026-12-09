"""ข้อ 14 — x³ = x has roots 0, ±1 and x³ − 6x² + 11x − 6 = (x − 1)(x − 2)(x − 3), so the common root is 1: a + b = −2 with
2a + b = −5 gives a = −3, b = 1 and a − b = −4.

The answer is a − b. ``check`` finds the common root by testing integers."""

PARAMS = {'c': 2, 's': -5}
ANSWER = -4
VARIANTS = [{'s': -3}, {'c': 5}, {'c': -1, 's': 4}]


def solve(c=2, s=-5):
    a = s - (-c)                                  # a + b = −c and 2a + b = s
    b = -c - a
    return a - b


def check(c=2, s=-5):
    r = [x for x in range(-10, 11) if x ** 3 == x and x ** 3 - 6 * x * x + 11 * x - 6 == 0][0]
    for a in range(-50, 51):
        for b in range(-50, 51):
            if a * r * r + b * r + c == 0 and 2 * a + b == s:
                return a - b
    return None
