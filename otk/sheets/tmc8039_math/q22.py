"""ข้อ 22 — Chanathip has 1.15 · 1.08 = 1.242 times Chanayut's money, so the share is 1/1.242 ≈ 80.5%.

``check`` uses an amount of money; first is the 15%."""
PARAMS = {'first': 15}
ANSWER = 80.515
TOL = 0.001
VARIANTS = [{'first': 25}]


def solve(first=15):
    return 100 / ((1 + first / 100) * 1.08)


def check(first=15):
    chanathip = 1000.0
    chanapat = chanathip * 100 / (100 + first)
    chanayut = chanapat * 100 / 108
    return chanayut / chanathip * 100

