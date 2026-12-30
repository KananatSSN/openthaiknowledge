"""ข้อ 8 — Seven corners: 7 · 4/2.

``check`` counts the pairs of corners; s is the 900°."""
PARAMS = {'s': 900}
ANSWER = 14
VARIANTS = [{'s': 720}]


def solve(s=900):
    n = s // 180 + 2
    return n * (n - 3) // 2


def check(s=900):
    n = next(n for n in range(3, 99) if n * 180 - 360 == s)
    return sum(1 < j - i < n - 1 for i in range(n) for j in range(i, n))

