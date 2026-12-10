"""ข้อ 12 — X divides 34 − 4 and 76 − 4: the largest is ห.ร.ม.(30, 72) = 6; Y is the least counting number leaving 3 on division by
4, 5, 6 and 9, which is 3 itself: 40·6 − 3 = 237.

The answer is 40X − Y. ``check`` tries every candidate."""

PARAMS = {'a': 34, 'b': 76, 'r': 4, 'divs': (4, 5, 6, 9), 's': 3}
ANSWER = 237
VARIANTS = [{'b': 94}, {'r': 1}, {'divs': (4, 5, 7), 's': 2}]
NOTE = 'Y reads as 3 (quotient 0), as the transcript and the handwritten solutions do; requiring a quotient of at least 1 gives 183.'


def solve(a=34, b=76, r=4, divs=(4, 5, 6, 9), s=3):
    import math
    X = math.gcd(a - r, b - r)
    assert X > r
    Y = s
    return 40 * X - Y


def check(a=34, b=76, r=4, divs=(4, 5, 6, 9), s=3):
    X = max(x for x in range(1, max(a, b) + 1) if a % x == r and b % x == r)
    Y = next(y for y in range(1, 10 ** 6) if all(y % d == s for d in divs))
    return 40 * X - Y
