"""ข้อ 17 — the zeros of 2026 × … × 2569 are its fives: v₅(2569!) − v₅(2025!) = 639 − 505 = 134 (twos are plentiful).

The answer is the count of trailing zeros. ``solve`` uses Legendre's formula; ``check`` counts twos and fives factor by factor."""

PARAMS = {'lo': 2026, 'hi': 2569}
ANSWER = 134
VARIANTS = [{'lo': 1}, {'hi': 2100}, {'lo': 100, 'hi': 200}]


def solve(lo=2026, hi=2569):
    def v5(n):
        s, p = 0, 5
        while p <= n:
            s += n // p
            p *= 5
        return s

    return v5(hi) - v5(lo - 1)


def check(lo=2026, hi=2569):
    t = f = 0
    for n in range(lo, hi + 1):
        while n % 2 == 0:
            n //= 2
            t += 1
        while n % 5 == 0:
            n //= 5
            f += 1
    return min(t, f)
