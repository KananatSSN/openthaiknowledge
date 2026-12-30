"""ข้อ 12 — x + y = 40 and x − y = 10.

``check`` tries weights and numbers of balls; w is the first weight."""
PARAMS = {'w': 430}
ANSWER = 25
VARIANTS = [{'w': 440}]


def solve(w=430):
    total, change = 800 // 20, (w - (800 - w) - 40) // 2
    return (total + change) // 2


def check(w=430):
    return next(x for x in range(1, 41) for y in range(1, x) for n in range(1, 21) if n * x + (20 - n) * y == w and n * y + (20 - n) * x == 800 - w and 2 * w - 800 - 2 * (x - y) == 40)

