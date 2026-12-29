"""ข้อ 6 — x = 3, and 8^(1/3) = 2. The others have x = −3, 26, 4 and 2.

``check`` puts x into the options."""
PARAMS = {'v': 243}
ANSWER = '1'
VARIANTS = [{'v': 729}, {'v': 81}]


def solve(v=243):
    x = -2
    while 3 ** (x + 2) < v:
        x += 1
    return ', '.join(str(i) for i, r in enumerate((3, -3, 26, 4, 2), 1) if r == x)


def check(v=243):
    x = next(x for x in range(20) if 3 ** (x + 2) == v)
    d = ((x + 5) ** (1 / 3) - 2, (x + 4) ** (1 / 3) - 1, (x + 1) ** (1 / 3) - 3, (2 * x + 1) ** 0.5 - 3, (5 * x + 6) ** 0.5 - 4)
    return ', '.join(str(i) for i, e in enumerate(d, 1) if abs(e) < 1e-9)
