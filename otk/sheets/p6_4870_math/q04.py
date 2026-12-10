"""ข้อ 4 — four rounds of a 3 × 123 = 369 m boundary need 1476 m of wire (option 4).

The answer is the wire for side s and r rounds. ``check`` adds round by round."""

PARAMS = {'s': 123, 'r': 4}
ANSWER = 1476
VARIANTS = [{'r': 3}, {'s': 50}, {'s': 75, 'r': 5}]


def solve(s=123, r=4):
    return 3 * s * r


def check(s=123, r=4):
    return sum(sum([s, s, s]) for _ in range(r))
