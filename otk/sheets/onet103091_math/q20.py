"""ข้อ 20 — 8/9 · 72 = 64 children, 5/8 of them girls: 40.

``check`` takes the parts away one after the other; n is the 72."""
PARAMS = {'n': 72}
ANSWER = 40
VARIANTS = [{'n': 144}]


def solve(n=72):
    return n * 8 // 9 * 5 // 8


def check(n=72):
    children = n - n // 9
    return children - 3 * (children // 8)

