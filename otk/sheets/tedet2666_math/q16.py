"""ข้อ 16 — Cows 48, pigs 24, sheep 53, chickens 89.

``check`` tries the number of sheep; c is the number of cows."""
PARAMS = {'c': 48}
ANSWER = 214
VARIANTS = [{'c': 50}]


def solve(c=48):
    pigs = c // 2
    sheep = pigs + 29
    return c + pigs + sheep + sheep + 36


def check(c=48):
    sheep = next(s for s in range(29, 200) if 2 * (s - 29) == c)
    return sum((sheep + 36, sheep, sheep - 29, c))

