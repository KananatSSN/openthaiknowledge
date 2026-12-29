"""ข้อ 17 — 2 + 2n = 40 gives n = 19; 1 ± 2n is odd and 2 − 2n is never positive.

The answer lists the options with a term equal to the target. ``check`` runs through the terms."""
PARAMS = {'target': 40}
ANSWER = '4'
VARIANTS = [{'target': 41}, {'target': -39}, {'target': -40}]
RULES = ((1, -2), (1, 2), (2, -2), (2, 2))


def solve(target=40):
    return ', '.join(str(i) for i, (a, d) in enumerate(RULES, 1)
                     if (target - a) % d == 0 and (target - a) // d >= 1) or 'ไม่มี'


def check(target=40):
    return ', '.join(str(i) for i, (a, d) in enumerate(RULES, 1)
                     if any(a + d * n == target for n in range(1, 200))) or 'ไม่มี'
