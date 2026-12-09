"""ข้อ 8 — the largest squares are the ห.ร.ม.: 5 cm for 25 × 35 (35 squares) and 14 cm for 28 × 42 (6 squares): 41.

The answer is the number of squares. ``check`` tries square sizes from the largest down."""

PARAMS = {'s1': (25, 35), 's2': (28, 42)}
ANSWER = 41
VARIANTS = [{'s1': (24, 36)}, {'s2': (30, 45)}, {'s1': (12, 18), 's2': (20, 50)}]


def solve(s1=(25, 35), s2=(28, 42)):
    import math
    return sum((a // math.gcd(a, b)) * (b // math.gcd(a, b)) for a, b in (s1, s2))


def check(s1=(25, 35), s2=(28, 42)):
    n = 0
    for a, b in (s1, s2):
        k = next(k for k in range(min(a, b), 0, -1) if a % k == 0 and b % k == 0)
        n += (a * b) // (k * k)
    return n
