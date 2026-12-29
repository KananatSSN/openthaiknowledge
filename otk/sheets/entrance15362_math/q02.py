"""ข้อ 2 — f⁻¹(x) = √(x/a): √(64/a) = 2 gives a = 16, then divide 2 by ∛64.

``check`` finds a and both inverse values by trying numbers."""
PARAMS = {'t': 4, 'v': 2, 'w': 64}
ANSWER = 0.5
VARIANTS = [{'v': 4}, {'w': 729}]


def solve(t=4, v=2, w=64):
    a = t ** 3 / v ** 2
    return (w / a) ** 0.5 / round(w ** (1 / 3), 9)


def check(t=4, v=2, w=64):
    a = next(k / 4 for k in range(1, 4000) if k / 4 * v * v == t ** 3)
    top = next(k / 8 for k in range(1, 4000) if a * (k / 8) ** 2 == w)
    return top / next(k for k in range(1, 100) if k ** 3 == w)
