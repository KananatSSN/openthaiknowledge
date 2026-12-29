"""ข้อ 36 — f = {(10, 1), (8, 2), (6, 3), (4, 4), (2, 5)}: only 8 → 2 → 5 and 4 → 4 → 4 go on.

``check`` joins the pairs."""
PARAMS = {'s': 12}
ANSWER = '(4, 4), (8, 5)'
VARIANTS = [{'s': 9}, {'s': 14}]


def solve(s=12):
    # y = (s − x)/2 and z = (s − y)/2 whole and positive
    return ', '.join(f'({x}, {(s + x) // 4})' for x in range(1, s) if (s - x) % 2 == 0 and (s + x) % 4 == 0 and (s - x) // 2 > 0)


def check(s=12):
    f = {(x, y) for x in range(1, s) for y in range(1, s) if x + 2 * y == s}
    return ', '.join(f'({x}, {z})' for x, z in sorted((x, z) for x, y in f for w, z in f if w == y))
