"""ข้อ 8 — 26ⁿ ends in 76 for every n ≥ 2, so 26ⁿ + 24 fails only for n = 1, which none of 2, 3, 5, 7 divides.

``check`` computes the powers; base is the 26 and add the 24."""
PARAMS = {'base': 26, 'add': 24}
ANSWER = 1
VARIANTS = [{'base': 15, 'add': 75}, {'base': 10, 'add': 0}, {'base': 20, 'add': 0}, {'base': 50, 'add': 50}]


def solve(base=26, add=24):
    fails, x = [], 1
    for n in range(1, 200):
        x = x * base % 100
        if (x + add) % 100:
            fails.append(n)
    return fails[-1] if fails and fails[-1] < 100 else 'ไม่มี'


def check(base=26, add=24):
    fails = [n for n in range(1, 60) if (base ** n + add) % 100]
    return max(fails) if fails and max(fails) < 40 else 'ไม่มี'

