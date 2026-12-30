"""ข้อ 28 — 19 + 2 · (18 + 17 + … + 1).

``check`` draws the line; s is the side of the paper."""
PARAMS = {'s': 20}
ANSWER = 361
VARIANTS = [{'s': 12}]


def solve(s=20):
    return (s - 1) + 2 * sum(range(1, s - 1))


def check(s=20):
    x, y, a, b = 0, 1, 1, 0
    seen, length = {(0, 1)}, 0
    while True:
        for _ in range(2):
            p = (x + a, y + b)
            if 0 < p[0] < s and 0 < p[1] < s and p not in seen:
                break
            a, b = -b, a
        else:
            return length
        x, y = p
        seen.add(p)
        length += 1

