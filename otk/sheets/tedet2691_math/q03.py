"""ข้อ 3 — 918 − 12 · 73.

``check`` takes 73 away again and again; n is the 918."""
PARAMS = {'n': 918}
ANSWER = 42
VARIANTS = [{'n': 958}]


def solve(n=918):
    return n % 73


def check(n=918):
    while n >= 73:
        n -= 73
    return n

