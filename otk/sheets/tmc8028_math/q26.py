"""ข้อ 26 — Of N pupils 0.9N − 128 came: 0.49N and 0.49N − 248. So 0.08N = 120, N = 1500 and 735 − 248 = 487.

``check`` tries the numbers; d is the 248."""
PARAMS = {'d': 248}
ANSWER = 487
VARIANTS = [{'d': 256}]


def solve(d=248):
    n = (d - 128) * 100 // 8
    return 49 * n // 100 - d


def check(d=248):
    for n in range(100, 100000, 100):
        came, primary = 9 * n // 10 - 128, 49 * n // 100
        if came - primary >= 0 and primary - (came - primary) == d:
            return came - primary
    return None

