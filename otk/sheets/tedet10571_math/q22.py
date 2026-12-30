"""ข้อ 22 — A gate lets 100 tons a minute through; 21000/4000 = 5.25.

``check`` tries the numbers of gates; t is the 40 minutes."""
PARAMS = {'t': 40}
ANSWER = 6
VARIANTS = [{'t': 10}]


def solve(t=40):
    return -(-(5000 + 400 * t) // (100 * t))


def check(t=40):
    gate = next(g for g in range(1, 1000) if 3000 + 20 * 150 - 20 * 3 * g == 0)
    return next(n for n in range(1, 100) if 5000 + t * (400 - n * gate) <= 0)

