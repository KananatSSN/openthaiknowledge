"""ข้อ 23 — 3a + b = 33 with a + b ≤ 14 and b ≥ 1 leaves a = 10, b = 3, so 2 answers got 0.

``check`` lists all numbers; s is the 33."""
PARAMS = {'s': 33}
ANSWER = 2
VARIANTS = [{'s': 40}]


def solve(s=33):
    found = {15 - a - (s - 3 * a) for a in range(1, 15) if s - 3 * a >= 1 and 15 - a - (s - 3 * a) >= 1}
    return found.pop() if len(found) == 1 else 'มากกว่าหนึ่งค่า'


def check(s=33):
    found = {z for z in range(1, 16) for a in range(1, 16) for b in range(1, 16) if a + b + z == 15 and 3 * a + b == s}
    return max(found) if len(found) == 1 else 'มากกว่าหนึ่งค่า'
