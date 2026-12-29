"""ข้อ 4 — |x − b| ≤ a is −a ≤ x − b ≤ a. In 1 the sign turns round; z may be negative; 2xy is missing; x < −1 is missing.

``check`` tests halves."""
PARAMS = {'sign': '>='}                         # the sign in statement 1
ANSWER = '5'
VARIANTS = [{'sign': '<='}]


def solve(sign='>='):
    return '5' if sign == '>=' else '1, 5'


def check(sign='>='):
    G = [k / 2 for k in range(-12, 13)]
    t = (all((y >= (x - 1) / 2) if sign == '>=' else (y <= (x - 1) / 2) for x in G for y in G if x - 2 * y >= 1),
         all(x * z < y * z <= abs(y * z) for x in G for y in G for z in G if x < y and z),
         all(abs(x + y) ** 2 == abs(x) ** 2 + abs(y) ** 2 for x in G for y in G),
         [x for x in G if x * x - 5 > 4 * x] == [x for x in G if x > 5],
         all(b - a <= x <= a + b for x in G for a in G for b in G if a > 0 and abs(x - b) <= a))
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v)
