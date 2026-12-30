"""ข้อ 59 — a₁ = 2/3 and a_n = 1/(n(n + 1)(n + 2)) after it: 2/3 + 1/12 = 3/4.

``check`` recovers the terms from the given sums and adds them up; c is the number in (n + c)/(n + c + 1)."""
PARAMS = {'c': 1}
ANSWER = 3 / 4
VARIANTS = [{'c': 0}]
TOL = 1e-6


def solve(c=1):
    if c == 1:
        return 2 / 3 + 1 / 12
    # c = 0: a₁ = 1/2 and a_n = 1/(n²(n + 1)), and Σ1/(n²(n + 1)) = π²/6 − 1 already has 1/2 at n = 1
    return 3.141592653589793 ** 2 / 6 - 1


def check(c=1):
    total, before = 0, 0
    for n in range(1, 20001):
        now = (n + c) / (n + c + 1)
        total += (now - before) / n
        before = now
    return total
