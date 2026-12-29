"""ข้อ 28 — f(x) = x² − 4x + 14 (least value 10 at x = 2), and its integral from 0 to 3 is 9 − 18 + 42 = 33.

``check`` builds f from its slope and adds thin strips."""
PARAMS = {'m': 4, 'low': 10, 'end': 3}
ANSWER = 33
VARIANTS = [{'low': 12}, {'m': 2, 'end': 6}]


def solve(m=4, low=10, end=3):
    c = low + (m / 2) ** 2
    return end ** 3 / 3 - m * end ** 2 / 2 + c * end


def check(m=4, low=10, end=3):
    n = 6000

    def f(x):
        return low + (x - m / 2) ** 2   # the slope 2x − m vanishes at m/2
    h = end / n
    return h / 3 * sum((1 if i in (0, n) else 4 if i % 2 else 2) * f(i * h) for i in range(n + 1))
