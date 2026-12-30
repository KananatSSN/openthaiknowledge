"""ข้อ 11 — A square border with 9 stones on a side.

``check`` places the stones; n is the figure 8."""
PARAMS = {'n': 8}
ANSWER = 32
VARIANTS = [{'n': 11}]


def solve(n=8):
    return 4 * n


def check(n=8):
    return sum(x in (0, n) or y in (0, n) for x in range(n + 1) for y in range(n + 1))

