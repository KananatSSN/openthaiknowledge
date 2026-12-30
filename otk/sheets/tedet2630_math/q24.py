"""ข้อ 24 — A weighs 300 g, B 400 g and C 600 g.

``check`` builds the tower from the top; r is the reading 1,500 g of D."""
PARAMS = {'r': 1500}
ANSWER = 600
VARIANTS = [{'r': 1650}]


def solve(r=1500):
    return r - 900


def check(r=1500):
    fruit = 200
    a = next(v for v in range(3000) if fruit + v == 500)
    b = next(v for v in range(3000) if fruit + a + v == 900)
    return next(v for v in range(3000) if fruit + a + b + v == r)

