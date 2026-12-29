"""ข้อ 30 — m³ ≡ 6 (mod 7) exactly when m ≡ 3, 5, 6, so three of every seven; 50 to 100 holds 7 full weeks and 99, 100.

``check`` cubes every number."""
PARAMS = {'lo': 50, 'hi': 100, 'r': 6}
ANSWER = 21
VARIANTS = [{'r': 1}, {'lo': 1, 'hi': 30}, {'r': 0}]


def solve(lo=50, hi=100, r=6):
    good = [k for k in range(7) if pow(k, 3, 7) == r]
    return sum((hi - k) // 7 - (lo - 1 - k) // 7 for k in good)


def check(lo=50, hi=100, r=6):
    return sum((m * m * m - r) % 7 == 0 for m in range(lo, hi + 1))
