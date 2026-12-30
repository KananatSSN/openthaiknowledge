"""ข้อ 30 — 23 coins at most and 11 at least.

``check`` works through the tens and fives; t is the 60 baht."""
PARAMS = {'t': 60}
ANSWER = 12
VARIANTS = [{'t': 70}]


def solve(t=60):
    # five-baht coins come in pairs as the rest is even
    rest = t - 10 - 10
    most = 1 + 2 + rest // 2
    n = [a + b + (t - 10 * a - 5 * b) // 2 for a in range(1, 9) for b in (2, 4) if t - 10 * a - 5 * b > 0]
    return most - min(n)


def check(t=60):
    n = {a + b + c for a in range(1, t) for b in range(1, t) for c in range(1, t) if 10 * a + 5 * b + 2 * c == t}
    return max(n) - min(n)
