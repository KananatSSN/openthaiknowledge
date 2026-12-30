"""ข้อ 5 — The layer has 6 × 6 cubes.

``check`` adds the odd numbers; n is the layer 5."""
PARAMS = {'n': 5}
ANSWER = 36
VARIANTS = [{'n': 3}]


def solve(n=5):
    return (11 - n) ** 2


def check(n=5):
    total, step = 0, 1
    for _ in range(10, n - 1, -1):
        total += step
        step += 2
    return total

