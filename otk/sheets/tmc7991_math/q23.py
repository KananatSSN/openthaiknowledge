"""ข้อ 23 — The sign is that of x(x − 2)²(x − 4), which is negative for 0 < x < 4 except 2: 1 + 3 = 4.

``check`` tests natural numbers exactly; last is the 4."""
PARAMS = {'last': 4}
ANSWER = 4
VARIANTS = [{'last': 6}]


def solve(last=4):
    return sum(n for n in range(1, last) if n != 2)


def check(last=4):
    return sum(n for n in range(1, 60) if not (n - 2) * (5 ** n - 1) * (6 ** n - 36) * (n - last) >= 0)
