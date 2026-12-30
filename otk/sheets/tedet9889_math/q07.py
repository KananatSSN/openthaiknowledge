"""ข้อ 7 — 90/5.5 = 180/11 = 16 4/11 minutes. The answer is (whole, numerator, denominator).

``check`` tests the elevenths of a minute; a is the 90."""
PARAMS = {'a': 90}
ANSWER = (16, 4, 11)
VARIANTS = [{'a': 60}]


def solve(a=90):
    return (*divmod(2 * a, 11), 11)


def check(a=90):
    k = next(k for k in range(1, 2000) if 6 * k * 2 - k == 2 * 11 * a)
    return (k // 11, k % 11, 11)

