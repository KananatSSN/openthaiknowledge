"""ข้อ 1 — a = 8q + 3 and 3a = 26q + 1 with the same quotient q: 24q + 9 = 26q + 1, q = 4, a = 35 (option 3).

The answer is a. ``solve`` solves the linear equation in q; ``check`` tries every a < 500.
"""

PARAMS = {"d1": 8, "r1": 3, "m": 3, "d2": 26, "r2": 1}
ANSWER = 35
VARIANTS = [{"d2": 25, "r2": 2}, {"r1": 1, "d2": 22, "r2": 5}, {"m": 2, "d2": 17, "r2": 3}]
NOTE = "The middle of the stem is not remembered; read with the recollector's added condition that the two quotients are equal."


def solve(d1=8, r1=3, m=3, d2=26, r2=1):
    num, den = m * r1 - r2, d2 - m * d1
    if den == 0 or num % den:
        return None
    return d1 * (num // den) + r1


def check(d1=8, r1=3, m=3, d2=26, r2=1):
    hits = [a for a in range(1, 500) if a % d1 == r1 and (m * a) % d2 == r2 and a // d1 == (m * a) // d2]
    return hits[0] if len(hits) == 1 else None
