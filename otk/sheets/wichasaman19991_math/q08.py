"""ข้อ 8 — 240x − 8000 = 10000 gives x = 75; 20% more is 90 bottles and 240·90 − 8000 = 13,600 baht.

``check`` tries whole numbers of bottles."""

PARAMS = {'unit': 200, 'fixed': 8000, 'price': 440, 'profit': 10_000, 'up': 20}
ANSWER = 13_600
VARIANTS = [{'profit': 4000}, {'up': 40}, {'unit': 150, 'price': 350, 'profit': 2000, 'up': 10}]


def solve(unit=200, fixed=8000, price=440, profit=10_000, up=20):
    return (profit + fixed) * (100 + up) / 100 - fixed       # the margin scales with the bottles


def check(unit=200, fixed=8000, price=440, profit=10_000, up=20):
    x = next(x for x in range(1, 10_000) if price * x - (unit * x + fixed) == profit)
    y = x * (100 + up) // 100
    assert y * 100 == x * (100 + up)
    return price * y - (unit * y + fixed)
