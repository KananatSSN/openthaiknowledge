"""ข้อ 94 — a² ≥ 4b holds for 1 + 3 + 5 + 8 + 8 = 25 of the 56 pairs.

``check`` looks for a real root by the least value of the parabola; top is the largest b."""
PARAMS = {'top': 9}
ANSWER = 25 / 56
VARIANTS = [{'top': 5}]


def solve(top=9):
    return sum(max(0, min(top, a * a // 4) - 1) for a in range(1, 8)) / (7 * (top - 1))


def check(top=9):
    pairs = [(a, b) for a in range(1, 8) for b in range(2, top + 1)]
    return sum((a / 2) ** 2 - a * (a / 2) + b <= 0 for a, b in pairs) / len(pairs)
