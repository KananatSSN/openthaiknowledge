"""ข้อ 19 — 10x + 20y ≥ 340 and 15x + 45y ≥ 420, divided by 10 and 15. (With x, y ≥ 0 the first implies the second, so options 2 and 5 allow the same bags; option 2 has the two needs as stated.)

``check`` compares each inequality of an option with its need over pairs of bags."""
PARAMS = {'carb': 420}
ANSWER = 2
VARIANTS = [{'carb': 390}]                      # x + 3y ≥ 26
OPTIONS = ((1, 2, 30, 1, 3, 20), (1, 2, 34, 1, 3, 28), (2, 1, 34, 1, 3, 28), (2, 1, 30, 3, 1, 20), (1, 2, 34, 1, 3, 26))


def solve(carb=420):
    return OPTIONS.index((10 // 10, 20 // 10, 340 // 10, 15 // 15, 45 // 15, carb // 15)) + 1


def check(carb=420):
    pairs = [(x, y) for x in range(50) for y in range(50)]
    return sum(i for i, (a, b, c, d, e, f) in enumerate(OPTIONS, 1)
               if all((a * x + b * y >= c) == (10 * x + 20 * y >= 340) and (d * x + e * y >= f) == (15 * x + 45 * y >= carb) for x, y in pairs))
