"""ข้อ 27 — f = x³ − 12x + c is lowest near by at 2 and highest at −2; the two differ by 32.

``check`` adds the slope up from 2 to −2."""
PARAMS = {'k': 12, 'low': -17}
ANSWER = 15
VARIANTS = [{'low': -10}, {'k': 27, 'low': 0}]


def solve(k=12, low=-17):
    r = (k / 3) ** 0.5
    return low + 4 * r ** 3


def check(k=12, low=-17):
    r = next(i for i in range(1, 50) if 3 * i * i == k)
    # Simpson over [−r, r], exact for a quadratic slope
    return low - 2 * r / 6 * sum(w * (3 * x * x - k) for w, x in ((1, -r), (4, 0), (1, r)))
