"""ข้อ 34 — a = 3 and b = 2√3: only a and a² + b² = 21 are rational.

``check`` multiplies p + q√3 exactly."""
PARAMS = {'area': 12}
ANSWER = 2
VARIANTS = [{'area': 16}]                       # b = 4: all six are rational


def solve(area=12):
    b = area ** 0.5
    return 6 if b == int(b) else 2


def check(area=12):
    k = round((area / 3) ** 0.5)
    b = (0, k) if 3 * k * k == area else (round(area ** 0.5), 0)
    assert b[0] ** 2 + 3 * b[1] ** 2 == area
    a = (3, 0)
    numbers = [a, b, (3 * b[0], 3 * b[1]), (3 + b[0], b[1]), (3 - b[0], -b[1]), (9 + area, 0)]
    return sum(q == 0 for _, q in numbers)
