"""ข้อ 4 — |x² − 3x − 4| ≤ |x² − x − 2| is |x + 1||x − 4| ≤ |x + 1||x − 2|: x = −1, or |x − 4| ≤ |x − 2|, i.e. x ≥ 3. The set is
[3, ∞) ∪ {−1} (option 3).

The answer is (the start of the ray, the isolated point). ``solve`` factors; ``check`` scans a fine grid of exact values."""

PARAMS = {'a': 4, 'b': 2}
ANSWER = (3, -1)
VARIANTS = [{'a': 6}, {'a': 8, 'b': 0}, {'a': 3, 'b': 1}]


def solve(a=4, b=2):
    return ((a + b) / 2 if (a + b) % 2 else (a + b) // 2), -1


def check(a=4, b=2):
    from fractions import Fraction
    xs = [Fraction(k, 8) for k in range(-200, 201)]
    ok = [x for x in xs if abs((x + 1) * (x - a)) <= abs((x + 1) * (x - b))]
    iso = [x for x in ok if x + Fraction(1, 8) not in ok and x - Fraction(1, 8) not in ok]
    start = min(x for x in ok if x not in iso)
    v = start if start.denominator != 1 else int(start)
    return (float(v) if isinstance(v, Fraction) else v), int(iso[0])
