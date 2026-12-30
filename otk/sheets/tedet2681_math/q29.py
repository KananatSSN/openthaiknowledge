"""ข้อ 29 — 23 and 29 are not made of sixes and sevens.

``check`` marks what can be reached; s lists the points."""
PARAMS = {'s': (45, 27, 27, 23, 29)}
ANSWER = 2
VARIANTS = [{'s': (11, 27, 27, 23, 29)}]


def solve(s=(45, 27, 27, 23, 29)):
    return sum(not any((v - 7 * b) % 6 == 0 for b in range(v // 7 + 1)) for v in s)


def check(s=(45, 27, 27, 23, 29)):
    reach = {0}
    for v in range(1, max(s) + 1):
        if v - 6 in reach or v - 7 in reach:
            reach.add(v)
    return len([v for v in s if v not in reach])

