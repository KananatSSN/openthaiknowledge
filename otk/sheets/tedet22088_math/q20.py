"""ข้อ 20 — 6n is 276 or 282.

``check`` rounds every product; r is the rounded value."""
PARAMS = {'r': 280}
ANSWER = 93
VARIANTS = [{'r': 250}]


def solve(r=280):
    return sum(n for n in range(1, r) if r - 5 <= 6 * n < r + 5)


def check(r=280):
    return sum(n for n in range(1, r) if (6 * n + 5) // 10 == r // 10)

