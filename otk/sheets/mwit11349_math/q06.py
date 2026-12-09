"""ข้อ 6 — 1500 + 3k = 2388 baht gives k = 296 km.

The answer is k. ``check`` steps up the kilometres.
"""

PARAMS = {"base": 1500, "rate": 3, "paid": 2388}
ANSWER = 296
VARIANTS = [{"paid": 1800}, {"rate": 4, "paid": 2500}, {"base": 0, "paid": 300}]


def solve(base=1500, rate=3, paid=2388):
    return (paid - base) // rate


def check(base=1500, rate=3, paid=2388):
    k = 0
    while base + rate * k < paid:
        k += 1
    return k if base + rate * k == paid else None
