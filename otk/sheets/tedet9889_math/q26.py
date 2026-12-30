"""ข้อ 26 — With the gap k the rings have 20k + 100 tiles: k = 30, sides 40 and 32.

``check`` tries the gaps; n is the 700."""
PARAMS = {'n': 700}
ANSWER = 72
VARIANTS = [{'n': 500}]


def solve(n=700):
    k = (n - 100) // 20
    return (k + 10) + (k + 2)


def check(n=700):
    return next((k + 10) + (k + 2) for k in range(1, 200) if (k + 10) ** 2 - k * k == n)

