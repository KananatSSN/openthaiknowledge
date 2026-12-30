"""ข้อ 1 — Angle BCD is 75°.

``check`` adds up the trapezium; c is angle DCG."""
PARAMS = {'c': 50}
ANSWER = 105
VARIANTS = [{'c': 40}]


def solve(c=50):
    return 180 - (180 - c - 55)


def check(c=50):
    # at C: BCD + c + 55 = 180; in ABCD: 90 + 90 + BCD + ADC = 360
    return next(d for d in range(1, 180) if 90 + 90 + (180 - c - 55) + d == 360)

