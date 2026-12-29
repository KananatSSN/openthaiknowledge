"""ข้อ 16 — The first nail has 3 colours and each next one 2: 3·2⁴ = 48.

``check`` adds one nail at a time."""

PARAMS = {'nails': 5, 'colours': 3}
ANSWER = 48
VARIANTS = [{'nails': 4}, {'colours': 4}, {'nails': 10, 'colours': 2}]


def solve(nails=5, colours=3):
    return colours * (colours - 1) ** (nails - 1)


def check(nails=5, colours=3):
    ends = [1] * colours                         # ways that end in each colour
    for _ in range(nails - 1):
        ends = [sum(ends) - e for e in ends]
    return sum(ends)
