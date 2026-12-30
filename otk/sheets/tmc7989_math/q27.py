"""ข้อ 27 — The points are (20 + 5k, 22 + 43k); n > 1000 needs k = 23, the point (135, 1011) with the sum 1146.

``check`` walks along the line; low is the 1000."""
PARAMS = {'low': 1000}
ANSWER = 1146
VARIANTS = [{'low': 500}]


def solve(low=1000):
    k = (low - 22) // 43 + 1
    return 42 + 48 * k


def check(low=1000):
    m = 1
    while True:
        n, rest = divmod(22 * 5 + 43 * (m - 20), 5)
        if rest == 0 and n > low:
            return m + n
        m += 1

