"""ข้อ 21 — 1 has no solution; 2 has ±2, ±3; 3 has ±2; 4 has 0, ±5: three statements are true.

``check`` counts solutions on whole numbers and sign changes; c is the constant 6 in statement 2."""
PARAMS = {'c': 6}
ANSWER = 3
VARIANTS = [{'c': -6}]


def solve(c=6):
    return 3 if 0 < c < 25 / 4 else 2


def check(c=6):
    def count(p, q):
        v = [(k / 16) ** 2 + p * abs(k / 16) + q for k in range(-320, 321)]
        return sum(a == 0 for a in v) + sum(a * b < 0 for a, b in zip(v, v[1:]))
    return (count(1, 1) == 2) + (count(-5, c) == 4) + (count(-1, -2) == 2) + (count(-5, 0) == 3)
