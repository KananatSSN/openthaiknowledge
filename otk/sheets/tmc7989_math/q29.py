"""ข้อ 29 — Both numbers at least 4: 97² = 9409. Both 2 or 3: 4 more pairs. Together 9413.

``check`` adds the factorials; n is the 100."""
from math import factorial

PARAMS = {'n': 100}
ANSWER = 9413
VARIANTS = [{'n': 20}]


def solve(n=100):
    r = (1, 2, 6)
    return (n - 3) ** 2 + sum((a + b) % 4 == 0 for a in r for b in r)


def check(n=100):
    f = [factorial(k) for k in range(1, n + 1)]
    return sum((a + b) % 4 == 0 for a in f for b in f)

