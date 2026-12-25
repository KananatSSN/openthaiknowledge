"""ข้อ 24 — small s, middle m and large b: m = 55 − 3b and s = 2b − 30 ≥ 1, so b ≥ 16.

``cars`` and ``room`` are the 25 and 28,000. ``check`` tries all numbers."""
PARAMS = {'cars': 25, 'room': 28000}
ANSWER = 16
VARIANTS = [{'cars': 20}, {'room': 21000}, {'cars': 10, 'room': 8750}]


def solve(cars, room):
    units = room // 350                                   # s + 2m + 4b
    b = max(1, (units - 2 * cars) // 2 + 1)               # s = 2b + 2·cars − units ≥ 1
    return b if units - cars - 3 * b >= 1 else None


def check(cars, room):
    return min((b for b in range(1, cars) for m in range(1, cars - b) if 350 * (cars - b - m) + 700 * m + 1400 * b == room), default=None)
