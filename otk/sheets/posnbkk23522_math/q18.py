"""ข้อ 18 — 3x + 2y + z = 1320, x + y + z ≤ 580 (so 2x + y ≥ 740) and z ≥ 2y (4y ≤ 1320 − 3x): 740 − 2x ≤ (1320 − 3x)/4 needs x ≥ 328.

The answer is the least x. ``check`` tries x, y."""

PARAMS = {'budget': 39600, 'cap': 580}
ANSWER = 328
VARIANTS = [{'cap': 600}, {'budget': 36000}, {'cap': 500, 'budget': 36000}]


def solve(budget=39600, cap=580):
    m = budget // 30                     # 3x + 2y + z = m
    # y >= 2 m... : 2x + y >= m - cap and 4y <= m - 3x
    x = 0
    while True:
        ylo = max(0, m - cap - 2 * x)
        if 4 * ylo <= m - 3 * x:
            return x
        x += 1


def check(budget=39600, cap=580):
    for x in range(0, budget // 90 + 1):
        for y in range(0, budget // 60 + 1):
            z = (budget - 90 * x - 60 * y) // 30
            if z < 0 or 90 * x + 60 * y + 30 * z != budget:
                continue
            if x + y + z <= cap and z >= 2 * y:
                return x
    return None
