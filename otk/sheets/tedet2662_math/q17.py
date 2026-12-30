"""ข้อ 17 — A = 6, B = 1 and C = 9.

``check`` tries all digits; s is the sum 1,462 and m the last digit pair 54 of 854."""
from itertools import permutations

PARAMS = {'s': 1462, 'm': 54}
ANSWER = 961
VARIANTS = [{'s': 1472, 'm': 54}]


def solve(s=1462, m=54):
    a = (s - 895 - 507) // 10
    b, c = next((b, c) for b in range(1, 10) for c in range(10) if 800 + m - 100 * b - 56 == 608 + 10 * c)
    x, y, z = sorted((a, b, c), reverse=True)
    return 100 * x + 10 * y + z


def check(s=1462, m=54):
    found = {max(int(f'{x}{y}{z}') for x, y, z in permutations((a, b, c))) for a in range(10) for b in range(10) for c in range(10) if int(f'5{a}7') + 895 == s and int(f'{b}56') + int(f'6{c}8') == 800 + m}
    return found.pop() if len(found) == 1 else None

